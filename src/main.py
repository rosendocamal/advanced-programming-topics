import flet as ft
import threading
import widgets as widget
from layout import screen_metrics


class State:
    i = 0

s = State()
sem = threading.Semaphore()

SCREEN_800 = screen_metrics.panel
SCREEN_250 = screen_metrics.px(250)
BORDER_RADIUS_20 = screen_metrics.border_radius
MARGIN_15 = screen_metrics.margin
PADDING_30 = screen_metrics.padding

CODE_TXT_VALUE = "Selecciona un botón para generar un evento."


def main(page: ft.Page):
    page.title = "Tópicos Avanzados de Programación"
    page.vertical_alignment = ft.MainAxisAlignment.SPACE_BETWEEN
    page.horizontal_alignment = ft.CrossAxisAlignment.STRETCH
    page.theme_mode = ft.ThemeMode.DARK
    page.adaptive = False
    page.window.resizable = True
    page.window.min_width = screen_metrics.min_window_width
    page.window.min_height = screen_metrics.min_window_height
    page.window.focused = False
    page.window.prevent_close = True
    page.window.full_screen = False
    page.window.title_bar_hidden = True
    page.window.frameless = True
    page.window.maximized = True
    
    def show_code(code = str()):
        code_txt.value = code
        code_txt.update()

    def clean_code():
        code_txt.value = CODE_TXT_VALUE
        code_txt.update()

    async def close_app():
        await page.window.destroy()

    def full_screen_app():
        page.window.full_screen = True
        button_full_screen_app.icon = ft.Icons.FULLSCREEN_EXIT
        button_full_screen_app.on_click = full_screen_exit_app

    def full_screen_exit_app():
        page.window.full_screen = False
        button_full_screen_app.icon = ft.Icons.FULLSCREEN
        button_full_screen_app.on_click = full_screen_app

    def on_scroll(e: ft.OnScrollEvent):
        if e.pixels >= e.max_scroll_extent - 100 and sem.acquire(blocking=False):
            try:
                right_column.update()
            finally:
                sem.release()

    widgets = [
        widget.opacity_animation(show_code),
        widget.rotation_animation(show_code),
        widget.scale_animation(show_code),
        widget.color_morph_animation(show_code),
        widget.offset_slide_animation(show_code),
        widget.flip_switcher_animation(show_code),
        widget.sunflower_animation(show_code),
        widget.timer_animation(show_code),
        widget.rubik_cube_component(show_code),
        widget.heart_animation(show_code),
        widget.phone_animation(show_code),
        widget.ball_animation(show_code),
        widget.sound_box_component(show_code),
        widget.color_palette_component(show_code),
        widget.clock_component(show_code),
    ]
    
    page.add(
        ft.SafeArea(
            expand=True,
            content=ft.Row(
                expand=True,
                controls=[
                    ft.Container(
                        width=SCREEN_800,
                        height=SCREEN_800,
                        expand=True,
                        margin=MARGIN_15,
                        padding=PADDING_30,
                        bgcolor=ft.Colors.PINK_ACCENT,
                        border_radius=BORDER_RADIUS_20,
                        content=ft.GridView(
                                expand=True,
                                runs_count=3,
                                max_extent=SCREEN_250,
                                child_aspect_ratio=1.0,
                                spacing=3,
                                run_spacing=3,
                                controls=widgets
                        ),
                        alignment=ft.Alignment.CENTER,
                    ),
                    ft.Container(
                        width=SCREEN_800,
                        height=SCREEN_800,
                        expand=True,
                        margin=MARGIN_15,
                        padding=PADDING_30,
                        bgcolor=ft.Colors.WHITE_10,
                        border_radius=BORDER_RADIUS_20,
                        content=(right_column := ft.Column(
                                width=SCREEN_800,
                                scroll=ft.ScrollMode.ALWAYS,
                                scroll_interval=0,
                                on_scroll=on_scroll,
                                controls=[
                                    code_txt := ft.Text(
                                        value=CODE_TXT_VALUE,
                                        color=ft.Colors.PINK_ACCENT,
                                        italic=True,
                                    )
                                ],
                            )),
                        alignment=ft.Alignment.TOP_LEFT,
                    ),
                ]
            )
        ),
        ft.BottomAppBar(
            margin=MARGIN_15,
            border_radius=ft.BorderRadius.all(BORDER_RADIUS_20),
            bgcolor=ft.Colors.PINK_ACCENT_100,
            content=ft.Row(
                controls=[
                    ft.Container(
                        expand=True
                    ),
                    ft.IconButton(
                        hover_color=ft.Colors.PINK_ACCENT,
                        icon=ft.Icons.CLEAR_ROUNDED,
                        icon_color=ft.Colors.WHITE,
                        on_click=clean_code
                    ),
                    button_full_screen_app := ft.IconButton(
                        hover_color=ft.Colors.PINK_ACCENT,
                        icon=ft.Icons.FULLSCREEN, icon_color=ft.Colors.WHITE,
                        on_click=full_screen_app
                    ),
                    ft.IconButton(
                        hover_color=ft.Colors.PINK_ACCENT,
                        icon=ft.Icons.EXIT_TO_APP,
                        icon_color=ft.Colors.WHITE,
                        on_click=close_app,
                        on_long_press=close_app
                    ),
                ]
            ),
        )
    )


if __name__ == "__main__":
    ft.run(main)