from __future__ import annotations

from dataclasses import dataclass

import flet as ft

import widgets as widget
from layout import screen_metrics

CODE_TXT_VALUE = "Selecciona un botón para generar un evento."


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
        self.code_text = ft.Text(
            value=CODE_TXT_VALUE,
            color=ft.Colors.PINK_ACCENT,
            italic=True,
        )
        self.full_screen_button = ft.IconButton(
            hover_color=ft.Colors.PINK_ACCENT,
            icon=ft.Icons.FULLSCREEN,
            icon_color=ft.Colors.WHITE,
            on_click=self.toggle_full_screen,
        )
        self.component_widgets = widget.build_widgets(self.show_code)

    def show_code(self, code: str = "") -> None:
        self.code_text.value = code
        self.code_text.update()

    def clean_code(self, _event: ft.Event[ft.IconButton]) -> None:
        self.show_code(CODE_TXT_VALUE)

    async def close_app(self, _event: ft.Event[ft.IconButton]) -> None:
        await self.page.window.destroy()

    def toggle_full_screen(self, _event: ft.Event[ft.IconButton]) -> None:
        self.page.window.full_screen = not self.page.window.full_screen
        self.page.update()

    def on_window_event(self, event: ft.WindowEvent) -> None:
        match event.type:
            case ft.WindowEventType.ENTER_FULL_SCREEN:
                self._set_full_screen_icon(ft.Icons.FULLSCREEN_EXIT)
            case ft.WindowEventType.LEAVE_FULL_SCREEN:
                self._set_full_screen_icon(ft.Icons.FULLSCREEN)

    def _set_full_screen_icon(self, icon: str) -> None:
        self.full_screen_button.icon = icon
        self.full_screen_button.update()

    def _left_panel(self) -> ft.Control:
        return ft.Container(
            width=screen_metrics.panel,
            height=screen_metrics.panel,
            expand=True,
            margin=screen_metrics.margin,
            padding=screen_metrics.padding,
            bgcolor=ft.Colors.PINK_ACCENT,
            border_radius=screen_metrics.border_radius,
            content=ft.GridView(
                expand=True,
                runs_count=screen_metrics.grid_columns,
                child_aspect_ratio=1.0,
                spacing=screen_metrics.grid_spacing,
                run_spacing=screen_metrics.grid_spacing,
                controls=self.component_widgets,
            ),
            alignment=ft.Alignment.CENTER,
        )

    def _right_panel(self) -> ft.Control:
        return ft.Container(
            width=screen_metrics.panel,
            height=screen_metrics.panel,
            expand=True,
            margin=screen_metrics.margin,
            padding=screen_metrics.padding,
            bgcolor=ft.Colors.WHITE_10,
            border_radius=screen_metrics.border_radius,
            content=ft.Column(
                width=screen_metrics.panel,
                scroll=ft.ScrollMode.ALWAYS,
                controls=[self.code_text],
            ),
            alignment=ft.Alignment.TOP_LEFT,
        )

    def _bottom_bar(self) -> ft.Control:
        return ft.BottomAppBar(
            margin=screen_metrics.margin,
            border_radius=ft.BorderRadius.all(screen_metrics.border_radius),
            bgcolor=ft.Colors.PINK_ACCENT_100,
            content=ft.Row(
                controls=[
                    ft.Container(expand=True),
                    ft.IconButton(
                        hover_color=ft.Colors.PINK_ACCENT,
                        icon=ft.Icons.CLEAR_ROUNDED,
                        icon_color=ft.Colors.WHITE,
                        on_click=self.clean_code,
                    ),
                    self.full_screen_button,
                    ft.IconButton(
                        hover_color=ft.Colors.PINK_ACCENT,
                        icon=ft.Icons.EXIT_TO_APP,
                        icon_color=ft.Colors.WHITE,
                        on_click=self.close_app,
                        on_long_press=self.close_app,
                    ),
                ]
            ),
        )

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

    dashboard = Dashboard(page)
    WindowConfig.from_metrics().apply(page)
    page.window.on_event = dashboard.on_window_event
    page.add(*dashboard.build_layout())


if __name__ == "__main__":
    ft.run(main)
