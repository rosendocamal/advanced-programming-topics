from __future__ import annotations

import asyncio
from dataclasses import dataclass

import flet as ft

import widgets as widget
from layout import (
    Palette,
    ScreenMetrics,
    get_palette,
    screen_metrics,
    set_palette,
)
from shimmer import AppShimmer

CODE_TXT_VALUE = "Selecciona un botón para generar un evento."
PALETTE_ANIMATION_MS = 400
CODE_FONT_FAMILY = "JetBrains Mono"
CODE_FONT_SIZE = 14
CODE_LINE_HEIGHT = 1.45
CODE_ANIMATION_MS = 520
CODE_ANIMATION_FRAME_MS = 32


def _fenced_python(code: str) -> str:
    fence = "```"
    while fence in code:
        fence += "`"
    return f"{fence}python\n{code.rstrip()}\n{fence}"


@dataclass(frozen=True, slots=True)
class WindowConfig:
    min_width: int
    min_height: int
    resizable: bool = True
    focused: bool = False
    prevent_close: bool = True
    full_screen: bool = False
    title_bar_hidden: bool = True
    frameless: bool = True
    maximized: bool = True

    @classmethod
    def from_metrics(cls) -> WindowConfig:
        return cls(
            min_width=screen_metrics.min_window_width,
            min_height=screen_metrics.min_window_height,
        )

    def apply(self, page: ft.Page) -> None:
        window = page.window
        window.resizable = self.resizable
        window.min_width = self.min_width
        window.min_height = self.min_height
        window.focused = self.focused
        window.prevent_close = self.prevent_close
        window.full_screen = self.full_screen
        window.title_bar_hidden = self.title_bar_hidden
        window.frameless = self.frameless
        window.maximized = self.maximized


class Dashboard:
    def __init__(self, page: ft.Page) -> None:
        self.page = page
        self.metrics = screen_metrics
        self.palette: Palette = get_palette()
        self.page.bgcolor = self.palette.page_bg
        self.shimmer = AppShimmer(page)
        self._code_animation_generation = 0
        self._closing = False
        self.code_text = ft.Text(
            value=CODE_TXT_VALUE,
            color=self.palette.accent,
            italic=True,
            size=self.metrics.font(CODE_FONT_SIZE),
        )
        self.code_viewer = ft.Markdown(
            value="",
            extension_set=ft.MarkdownExtensionSet.GITHUB_FLAVORED,
            code_theme=self._code_theme(),
            code_style_sheet=self._code_style_sheet(),
        )
        self.code_shader = ft.ShaderMask(
            shader=self._identity_gradient(),
            blend_mode=ft.BlendMode.MODULATE,
            content=self.code_viewer,
            visible=False,
        )
        self.full_screen_button = ft.IconButton(
            hover_color=self.palette.accent,
            icon=ft.Icons.FULLSCREEN,
            icon_color=ft.Colors.WHITE,
            on_click=self.toggle_full_screen,
        )
        self.component_widgets = widget.build_widgets(
            self.show_code,
            self.apply_palette,
        )
        self.grid: ft.GridView | None = None
        self.left_panel: ft.Container | None = None
        self.right_panel: ft.Container | None = None
        self.bottom_bar: ft.BottomAppBar | None = None
        self.bottom_bar_buttons: list[ft.IconButton] = []
        self._refresh_generation = 0

    def start(self) -> None:
        self.shimmer.start_startup(self.metrics)

    def _code_text_style(self) -> ft.TextStyle:
        code = self.palette.code
        return ft.TextStyle(
            color=code.foreground,
            bgcolor=code.background,
            font_family=CODE_FONT_FAMILY,
            font_family_fallback=["monospace"],
            size=self.metrics.font(CODE_FONT_SIZE),
            height=CODE_LINE_HEIGHT,
        )

    def _code_theme(self) -> ft.MarkdownCustomCodeTheme:
        code = self.palette.code
        text = self._code_text_style()
        return ft.MarkdownCustomCodeTheme(
            root=text,
            code=text,
            keyword=ft.TextStyle(
                color=code.keyword,
                weight=ft.FontWeight.W_600,
            ),
            function=ft.TextStyle(color=code.function),
            class_name=ft.TextStyle(
                color=code.function,
                weight=ft.FontWeight.W_600,
            ),
            string=ft.TextStyle(color=code.string),
            comment=ft.TextStyle(color=code.comment, italic=True),
            number=ft.TextStyle(color=code.number),
            literal=ft.TextStyle(color=code.number),
            built_in=ft.TextStyle(color=code.builtin),
            builtin_name=ft.TextStyle(color=code.builtin),
            operator=ft.TextStyle(color=code.operator),
            params=ft.TextStyle(color=code.foreground),
            meta=ft.TextStyle(color=code.meta),
            title=ft.TextStyle(color=code.function),
            name=ft.TextStyle(color=code.foreground),
            variable=ft.TextStyle(color=code.foreground),
        )

    def _code_style_sheet(self) -> ft.MarkdownStyleSheet:
        return ft.MarkdownStyleSheet(
            code_text_style=self._code_text_style(),
            codeblock_decoration=ft.BoxDecoration(
                bgcolor=self.palette.code.background,
                border_radius=ft.BorderRadius.all(self.metrics.px(8)),
            ),
            codeblock_padding=ft.Padding.all(self.metrics.px(12)),
            codeblock_alignment=ft.MainAxisAlignment.START,
        )

    def _identity_gradient(self) -> ft.LinearGradient:
        return ft.LinearGradient(
            begin=ft.Alignment(-1, -1),
            end=ft.Alignment(1, 1),
            colors=[ft.Colors.WHITE, ft.Colors.WHITE],
        )

    def _sweep_gradient(self, progress: float) -> ft.LinearGradient:
        position = -1.6 + 3.2 * progress
        return ft.LinearGradient(
            begin=ft.Alignment(position - 0.6, position - 0.6),
            end=ft.Alignment(position + 0.6, position + 0.6),
            colors=[
                ft.Colors.WHITE,
                ft.Colors.PINK_ACCENT,
                ft.Colors.PINK_200,
                ft.Colors.PINK_100,
                ft.Colors.CYAN_200,
                ft.Colors.PINK_ACCENT,
                ft.Colors.WHITE,
            ],
            stops=[0.0, 0.16, 0.33, 0.5, 0.66, 0.83, 1.0],
        )

    def _sync_code_typography(self) -> None:
        self.code_text.size = self.metrics.font(CODE_FONT_SIZE)
        self.code_viewer.code_theme = self._code_theme()
        self.code_viewer.code_style_sheet = self._code_style_sheet()

    def show_code(self, code: str = CODE_TXT_VALUE) -> None:
        self._code_animation_generation += 1
        generation = self._code_animation_generation
        if code == CODE_TXT_VALUE:
            self.code_shader.visible = False
            self.code_text.visible = True
            self.code_text.update()
            self.code_shader.update()
            return

        self.code_text.visible = False
        self.code_viewer.value = _fenced_python(code)
        self.code_shader.shader = self._identity_gradient()
        self.code_shader.visible = True
        self.code_viewer.update()
        self.code_text.update()
        self.code_shader.update()
        self.page.run_task(self._animate_code_colors, generation)

    async def _animate_code_colors(self, generation: int) -> None:
        await asyncio.sleep(CODE_ANIMATION_FRAME_MS / 1000)
        if generation != self._code_animation_generation:
            return
        frames = max(1, CODE_ANIMATION_MS // CODE_ANIMATION_FRAME_MS)
        for frame in range(frames + 1):
            if generation != self._code_animation_generation:
                return
            progress = frame / frames
            eased = 1 - (1 - progress) ** 3
            self.code_shader.shader = self._sweep_gradient(eased)
            self.code_shader.update()
            await asyncio.sleep(CODE_ANIMATION_FRAME_MS / 1000)
        if generation == self._code_animation_generation:
            self.code_shader.shader = self._identity_gradient()
            self.code_shader.update()

    def clean_code(self, _event: ft.Event[ft.IconButton]) -> None:
        self.show_code(CODE_TXT_VALUE)

    async def close_app(self, _event: ft.Event[ft.IconButton]) -> None:
        if self._closing:
            return
        self._closing = True
        try:
            await self.shimmer.show_close(self.metrics, self.palette)
        finally:
            await self.page.window.destroy()

    def toggle_full_screen(self, _event: ft.Event[ft.IconButton]) -> None:
        self.page.window.full_screen = not self.page.window.full_screen
        self.page.update()

    def apply_palette(self, key: str) -> None:
        palette = set_palette(key)
        self.palette = palette
        self.page.bgcolor = palette.page_bg
        self._code_animation_generation += 1
        self.code_shader.shader = self._identity_gradient()
        self.code_text.color = palette.accent
        self._sync_code_typography()
        self.full_screen_button.hover_color = palette.accent
        for button in self.bottom_bar_buttons:
            button.hover_color = palette.accent
        if self.left_panel is not None:
            self.left_panel.bgcolor = palette.left_panel
        if self.right_panel is not None:
            self.right_panel.bgcolor = palette.right_panel
        if self.bottom_bar is not None:
            self.bottom_bar.bgcolor = palette.bottom_bar
        self.component_widgets = widget.build_widgets(
            self.show_code,
            self.apply_palette,
        )
        if self.grid is not None:
            self.grid.controls = self.component_widgets
        self.page.update()

    def on_window_event(self, event: ft.WindowEvent) -> None:
        match event.type:
            case ft.WindowEventType.ENTER_FULL_SCREEN:
                self._set_full_screen_icon(ft.Icons.FULLSCREEN_EXIT)
                self._schedule_layout_refresh()
            case ft.WindowEventType.LEAVE_FULL_SCREEN:
                self._set_full_screen_icon(ft.Icons.FULLSCREEN)
                self._schedule_layout_refresh()
            case (
                ft.WindowEventType.RESIZED
                | ft.WindowEventType.MAXIMIZE
                | ft.WindowEventType.RESTORE
            ):
                self._schedule_layout_refresh()

    def _set_full_screen_icon(self, icon: str) -> None:
        self.full_screen_button.icon = icon
        self.full_screen_button.update()

    def _schedule_layout_refresh(self) -> None:
        self._refresh_generation += 1
        generation = self._refresh_generation
        self.page.run_task(self._refresh_layout, generation)

    async def _refresh_layout(self, generation: int) -> None:
        await asyncio.sleep(0.15)
        if generation != self._refresh_generation:
            return
        width = int(self.page.window.width or self.metrics.width)
        height = int(self.page.window.height or self.metrics.height)
        metrics = ScreenMetrics.from_size(width, height)
        if metrics == self.metrics:
            return
        self.metrics = metrics
        widget.apply_metrics(metrics)
        self._code_animation_generation += 1
        self.code_shader.shader = self._identity_gradient()
        self._sync_code_typography()
        self.component_widgets = widget.build_widgets(
            self.show_code,
            self.apply_palette,
        )
        self.page.clean()
        self.page.add(*self.build_layout())
        self.page.update()

    def _left_panel(self) -> ft.Control:
        self.grid = ft.GridView(
            expand=True,
            runs_count=self.metrics.grid_columns,
            child_aspect_ratio=self.metrics.grid_aspect_ratio,
            spacing=self.metrics.grid_spacing,
            run_spacing=self.metrics.grid_spacing,
            controls=self.component_widgets,
        )
        self.left_panel = ft.Container(
            expand=True,
            margin=self.metrics.margin,
            padding=self.metrics.padding,
            bgcolor=self.palette.left_panel,
            border_radius=self.metrics.border_radius,
            content=self.grid,
            alignment=ft.Alignment.CENTER,
            animate=ft.Animation(
                duration=PALETTE_ANIMATION_MS,
                curve=ft.AnimationCurve.EASE_IN_OUT,
            ),
        )
        return self.left_panel

    def _right_panel(self) -> ft.Control:
        self.right_panel = ft.Container(
            expand=True,
            margin=self.metrics.margin,
            padding=self.metrics.padding,
            bgcolor=self.palette.right_panel,
            border_radius=self.metrics.border_radius,
            content=ft.Column(
                expand=True,
                spacing=0,
                scroll=ft.ScrollMode.ALWAYS,
                controls=[self.code_text, self.code_shader],
            ),
            alignment=ft.Alignment.TOP_LEFT,
            animate=ft.Animation(
                duration=PALETTE_ANIMATION_MS,
                curve=ft.AnimationCurve.EASE_IN_OUT,
            ),
        )
        return self.right_panel

    def _bottom_bar(self) -> ft.Control:
        clear_button = ft.IconButton(
            hover_color=self.palette.accent,
            icon=ft.Icons.CLEAR_ROUNDED,
            icon_color=ft.Colors.WHITE,
            on_click=self.clean_code,
        )
        exit_button = ft.IconButton(
            hover_color=self.palette.accent,
            icon=ft.Icons.EXIT_TO_APP,
            icon_color=ft.Colors.WHITE,
            on_click=self.close_app,
            on_long_press=self.close_app,
        )
        self.bottom_bar_buttons = [
            clear_button,
            self.full_screen_button,
            exit_button,
        ]
        self.bottom_bar = ft.BottomAppBar(
            height=self.metrics.bottom_bar_height,
            margin=self.metrics.margin,
            padding=ft.Padding.symmetric(
                horizontal=self.metrics.px(16),
                vertical=self.metrics.px(12),
            ),
            border_radius=ft.BorderRadius.all(self.metrics.border_radius),
            bgcolor=self.palette.bottom_bar,
            content=ft.Row(
                spacing=self.metrics.px(10),
                controls=[
                    ft.Container(expand=True),
                    clear_button,
                    self.full_screen_button,
                    exit_button,
                ]
            ),
        )
        return self.bottom_bar

    def build_layout(self) -> list[ft.Control]:
        return [
            ft.SafeArea(
                expand=True,
                content=ft.Row(
                    expand=True,
                    controls=[self._left_panel(), self._right_panel()],
                ),
            ),
            self._bottom_bar(),
        ]


def main(page: ft.Page) -> None:
    page.title = "Tópicos Avanzados de Programación"
    page.vertical_alignment = ft.MainAxisAlignment.SPACE_BETWEEN
    page.horizontal_alignment = ft.CrossAxisAlignment.STRETCH
    page.theme_mode = ft.ThemeMode.DARK
    page.adaptive = False
    page.fonts = {
        CODE_FONT_FAMILY: "fonts/JetBrainsMono-Regular.ttf",
    }

    dashboard = Dashboard(page)
    WindowConfig.from_metrics().apply(page)
    page.window.on_event = dashboard.on_window_event
    dashboard.start()
    page.add(*dashboard.build_layout())


if __name__ == "__main__":
    ft.run(main)
