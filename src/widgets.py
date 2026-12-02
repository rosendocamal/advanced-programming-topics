from __future__ import annotations

import asyncio
import datetime
import inspect
import logging
import math
import os
import platform
import random
import subprocess
import time
from collections.abc import Callable
from concurrent.futures import Future
from dataclasses import dataclass
from functools import cache

import flet as ft

from layout import screen_metrics

METRICS = screen_metrics
COMPONENT_SIZE = METRICS.component_size
DEFAULT_ANIMATION_DURATION_MS = 600

SourceCallback = Callable[[str], None]
WidgetFactory = Callable[[SourceCallback], ft.Control]


@cache
def _source(func: Callable[..., object]) -> str:
    return inspect.getsource(func)


def opacity_animation(callback: SourceCallback) -> ft.Control:
    def animate_opacity(e: ft.Event[ft.Button]) -> None:
        container.opacity = 0 if container.opacity == 1 else 1
        container.bgcolor = (
            ft.Colors.WHITE_54 if random.randint(0, 1) else ft.Colors.BLACK_54
        )
        container.update()
        callback(_source(opacity_animation))

    container = ft.Container(
        width=COMPONENT_SIZE,
        height=COMPONENT_SIZE,
        bgcolor=ft.Colors.WHITE_54,
        border_radius=METRICS.px(10),
        animate_opacity=DEFAULT_ANIMATION_DURATION_MS,
        align=ft.Alignment.CENTER,
    )
    button = ft.Button(
        color=ft.Colors.WHITE,
        bgcolor=ft.Colors.PINK_ACCENT_400,
        content="¡Tocáme!",
        on_click=animate_opacity,
        align=ft.Alignment.CENTER,
    )
    return ft.SafeArea(content=ft.Column(controls=[container, button]))


def rotation_animation(callback: SourceCallback) -> ft.Control:
    def animate_rotation(e: ft.Event[ft.Button]) -> None:
        container.rotate.angle += math.pi / 2
        container.update()
        callback(_source(rotation_animation))

    container = ft.Container(
        width=COMPONENT_SIZE,
        height=COMPONENT_SIZE,
        bgcolor=ft.Colors.WHITE_54,
        border_radius=METRICS.px(5),
        rotate=ft.Rotate(angle=0, alignment=ft.Alignment.CENTER),
        animate_rotation=ft.Animation(
            duration=DEFAULT_ANIMATION_DURATION_MS,
            curve=ft.AnimationCurve.DECELERATE,
        ),
    )
    button = ft.Button(
        color=ft.Colors.WHITE,
        bgcolor=ft.Colors.PINK_ACCENT_400,
        content="¡Presióname!",
        on_click=animate_rotation,
    )
    return ft.SafeArea(
        content=ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[container, button],
        )
    )


def scale_animation(callback: SourceCallback) -> ft.Control:
    def animate_scale(e: ft.Event[ft.Button]) -> None:
        container.scale = 1 if container.scale == 0.5 else 0.5
        container.update()
        callback(_source(scale_animation))

    container = ft.Container(
        width=COMPONENT_SIZE,
        height=COMPONENT_SIZE,
        bgcolor=ft.Colors.WHITE_54,
        border_radius=METRICS.px(5),
        scale=1,
        animate_scale=ft.Animation(
            duration=DEFAULT_ANIMATION_DURATION_MS,
            curve=ft.AnimationCurve.BOUNCE_OUT,
        ),
    )
    button = ft.Button(
        bgcolor=ft.Colors.PINK_ACCENT_400,
        content="¡Hazme tuyo!",
        on_click=animate_scale,
    )
    return ft.SafeArea(
        content=ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[container, button],
        )
    )


def color_morph_animation(callback: SourceCallback) -> ft.Control:
    def animate_morph(e: ft.Event[ft.Button]) -> None:
        is_circle = container.border_radius == COMPONENT_SIZE / 2
        container.border_radius = (
            METRICS.px(10) if is_circle else COMPONENT_SIZE / 2
        )
        container.bgcolor = ft.Colors.WHITE_54 if is_circle else ft.Colors.AMBER_400
        container.update()
        callback(_source(color_morph_animation))

    container = ft.Container(
        width=COMPONENT_SIZE,
        height=COMPONENT_SIZE,
        bgcolor=ft.Colors.WHITE_54,
        border_radius=METRICS.px(10),
        animate=ft.Animation(
            duration=DEFAULT_ANIMATION_DURATION_MS,
            curve=ft.AnimationCurve.EASE_IN_OUT,
        ),
    )
    button = ft.Button(
        color=ft.Colors.WHITE,
        bgcolor=ft.Colors.PINK_ACCENT_400,
        content="¡Transfórmame!",
        on_click=animate_morph,
    )
    return ft.SafeArea(
        content=ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[container, button],
        )
    )


def offset_slide_animation(callback: SourceCallback) -> ft.Control:
    def animate_offset(e: ft.Event[ft.Button]) -> None:
        container.offset = (
            ft.Offset(0, 0)
            if container.offset == ft.Offset(0.25, -0.15)
            else ft.Offset(0.25, -0.15)
        )
        container.update()
        callback(_source(offset_slide_animation))

    container = ft.Container(
        width=COMPONENT_SIZE,
        height=COMPONENT_SIZE,
        bgcolor=ft.Colors.CYAN_300,
        border_radius=METRICS.px(15),
        offset=ft.Offset(0, 0),
        animate_offset=ft.Animation(
            duration=DEFAULT_ANIMATION_DURATION_MS,
            curve=ft.AnimationCurve.ELASTIC_OUT,
        ),
    )
    button = ft.Button(
        color=ft.Colors.WHITE,
        bgcolor=ft.Colors.PINK_ACCENT_400,
        content="¡Deslízame!",
        on_click=animate_offset,
    )
    return ft.SafeArea(
        content=ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[container, button],
        )
    )


def flip_switcher_animation(callback: SourceCallback) -> ft.Control:
    icon_a = ft.Container(
        width=COMPONENT_SIZE,
        height=COMPONENT_SIZE,
        bgcolor=ft.Colors.WHITE_54,
        border_radius=METRICS.px(15),
        alignment=ft.Alignment.CENTER,
        content=ft.Icon(
            ft.Icons.ROCKET_LAUNCH,
            size=METRICS.px(60),
            color=ft.Colors.PINK_ACCENT,
        ),
    )
    icon_b = ft.Container(
        width=COMPONENT_SIZE,
        height=COMPONENT_SIZE,
        bgcolor=ft.Colors.DEEP_PURPLE_400,
        border_radius=METRICS.px(75),
        alignment=ft.Alignment.CENTER,
        content=ft.Icon(
            ft.Icons.AUTO_AWESOME,
            size=METRICS.px(60),
            color=ft.Colors.AMBER_300,
        ),
    )
    switcher = ft.AnimatedSwitcher(
        content=icon_a,
        transition=ft.AnimatedSwitcherTransition.SCALE,
        duration=DEFAULT_ANIMATION_DURATION_MS,
        reverse_duration=DEFAULT_ANIMATION_DURATION_MS,
        switch_in_curve=ft.AnimationCurve.BOUNCE_OUT,
    )

    def animate_switch(e: ft.Event[ft.Button]) -> None:
        switcher.content = icon_b if switcher.content == icon_a else icon_a
        switcher.update()
        callback(_source(flip_switcher_animation))

    button = ft.Button(
        color=ft.Colors.WHITE,
        bgcolor=ft.Colors.PINK_ACCENT_400,
        content="¡Cámbiamelo!",
        on_click=animate_switch,
    )
    return ft.SafeArea(
        content=ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[switcher, button],
        )
    )


@dataclass(frozen=True, slots=True)
class Seed:
    x: float
    y: float
    inner: bool = False


def sunflower_animation(callback: SourceCallback) -> ft.Control:
    logging.basicConfig(level=logging.INFO)
    logging.getLogger("flet_components").setLevel(logging.INFO)

    max_seeds = 250
    dialog_width = METRICS.px(760)
    dialog_height = METRICS.px(620)
    rng = random.Random()

    def compute_seeds(count: int) -> list[Seed]:
        seeds: list[Seed] = []
        tau = math.tau
        phi = (math.sqrt(5) + 1) / 2

        for i in range(count):
            theta = i * tau / phi
            radius = math.sqrt(i) / 40
            seeds.append(
                Seed(
                    x=radius * math.cos(theta),
                    y=-radius * math.sin(theta),
                    inner=True,
                )
            )

        for i in range(count, max_seeds):
            angle = tau * i / (max_seeds - 1)
            seeds.append(
                Seed(
                    x=math.cos(angle) * 0.9,
                    y=math.sin(angle) * 0.9,
                )
            )

        return seeds

    def make_seed_controls(
        seeds: list[Seed], animated: bool = True
    ) -> list[ft.Control]:
        return [
            ft.Container(
                width=METRICS.px(5),
                height=METRICS.px(5),
                bgcolor=ft.Colors.ORANGE if seed.inner else ft.Colors.GREY_700,
                align=ft.Alignment(seed.x, seed.y),
                animate_align=(
                    ft.Animation(round(rng.random() * 500) + 250)
                    if animated
                    else None
                ),
                border_radius=METRICS.px(2.5),
            )
            for seed in seeds
        ]

    def open_sunflower(event: ft.Event[ft.Button]) -> None:
        page = event.control.page
        initial_count = max_seeds // 2
        seed_stack = ft.Stack(
            controls=make_seed_controls(compute_seeds(initial_count)),
            aspect_ratio=1.0,
        )
        seed_count_text = ft.Text(
            f"Showing {initial_count} seeds",
            text_align=ft.TextAlign.CENTER,
        )

        def update_seed_count(e: ft.Event[ft.Slider]) -> None:
            count = round(e.control.value)
            seed_stack.controls = make_seed_controls(compute_seeds(count))
            seed_count_text.value = (
                f"Showing {count} seed{'s' if count != 1 else ''}"
            )
            seed_stack.update()
            seed_count_text.update()

        def close_sunflower(e: ft.Event[ft.IconButton]) -> None:
            page.pop_dialog()
            callback(_source(sunflower_animation))

        close_button = ft.IconButton(
            icon=ft.Icons.CLOSE,
            tooltip="Cerrar girasol",
            on_click=close_sunflower,
        )
        slider = ft.Slider(
            min=1,
            max=max_seeds,
            value=initial_count,
            width=METRICS.px(300),
            on_change=update_seed_count,
        )
        page.show_dialog(
            ft.AlertDialog(
                modal=True,
                alignment=ft.Alignment.CENTER,
                content_padding=0,
                content=ft.Container(
                    width=dialog_width,
                    height=dialog_height,
                    padding=METRICS.px(20),
                    content=ft.Column(
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        expand=True,
                        controls=[
                            ft.Row(
                                controls=[
                                    ft.Text(
                                        value="Sunflower",
                                        size=METRICS.font(20),
                                        expand=True,
                                    ),
                                    close_button,
                                ],
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            ),
                            ft.Container(
                                content=seed_stack,
                                alignment=ft.Alignment.CENTER,
                                expand=True,
                            ),
                            ft.Row(
                                controls=[seed_count_text],
                                alignment=ft.MainAxisAlignment.CENTER,
                            ),
                            ft.Row(
                                controls=[slider],
                                alignment=ft.MainAxisAlignment.CENTER,
                            ),
                        ],
                    ),
                ),
            ),
        )
        callback(_source(sunflower_animation))

    flower_preview = ft.Stack(
        width=COMPONENT_SIZE,
        height=COMPONENT_SIZE,
        controls=make_seed_controls(
            compute_seeds(max_seeds // 2),
            animated=True,
        ),
    )
    button = ft.Button(
        color=ft.Colors.WHITE,
        bgcolor=ft.Colors.PINK_ACCENT_400,
        content="¡Florece!",
        on_click=open_sunflower,
        align=ft.Alignment.CENTER,
    )
    return ft.SafeArea(
        content=ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[flower_preview, button],
        )
    )


@dataclass
class _TimerState:
    elapsed: int = 0
    started_at: float = 0.0
    running: bool = False
    closed: bool = False
    task: Future[None] | None = None


def timer_animation(callback: SourceCallback) -> ft.Control:
    dialog_width = METRICS.px(760)
    dialog_height = METRICS.px(620)

    def open_timer(event: ft.Event[ft.Button]) -> None:
        page = event.control.page
        state = _TimerState()

        def format_hhmmss(seconds: int) -> str:
            hours, remainder = divmod(seconds, 3600)
            minutes, seconds = divmod(remainder, 60)
            return f"{hours:02}:{minutes:02}:{seconds:02}"

        def elapsed_seconds() -> int:
            if state.running:
                return state.elapsed + int(time.monotonic() - state.started_at)
            return state.elapsed

        timer_text = ft.Text(
            "00:00:00",
            size=METRICS.font(30),
            weight=ft.FontWeight.BOLD,
        )
        start_button = ft.FilledButton(
            content="Iniciar",
            icon=ft.Icons.PLAY_ARROW,
        )
        stop_button = ft.TextButton(
            content="Detener",
            icon=ft.Icons.STOP,
            disabled=True,
        )

        def refresh() -> None:
            timer_text.value = format_hhmmss(elapsed_seconds())
            start_button.content = "Pausar" if state.running else "Iniciar"
            start_button.icon = (
                ft.Icons.PAUSE if state.running else ft.Icons.PLAY_ARROW
            )
            stop_button.disabled = not state.running and state.elapsed == 0
            timer_text.update()
            start_button.update()
            stop_button.update()

        async def tick() -> None:
            while not state.closed:
                if state.running:
                    timer_text.value = format_hhmmss(elapsed_seconds())
                    timer_text.update()
                await asyncio.sleep(1)

        def toggle_timer(_event: ft.Event[ft.FilledButton]) -> None:
            if state.running:
                state.elapsed = elapsed_seconds()
                state.running = False
            else:
                state.started_at = time.monotonic()
                state.running = True
                task = state.task
                if task is None or task.done():
                    state.task = page.run_task(tick)
            refresh()

        def stop_timer(_event: ft.Event[ft.TextButton]) -> None:
            state.running = False
            state.elapsed = 0
            refresh()

        start_button.on_click = toggle_timer
        stop_button.on_click = stop_timer

        def close_timer(_event: ft.Event[ft.IconButton]) -> None:
            state.closed = True
            task = state.task
            if task is not None:
                task.cancel()
            page.pop_dialog()
            callback(_source(timer_animation))

        close_button = ft.IconButton(
            icon=ft.Icons.CLOSE,
            tooltip="Cerrar temporizador",
            on_click=close_timer,
        )

        page.show_dialog(
            ft.AlertDialog(
                modal=True,
                alignment=ft.Alignment.CENTER,
                content_padding=0,
                content=ft.Container(
                    width=dialog_width,
                    height=dialog_height,
                    padding=METRICS.px(20),
                    content=ft.Column(
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        expand=True,
                        controls=[
                            ft.Row(
                                controls=[
                                    ft.Text(
                                        "Timer",
                                        size=METRICS.font(20),
                                        expand=True,
                                    ),
                                    close_button,
                                ],
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            ),
                            ft.Container(
                                content=ft.Column(
                                    spacing=METRICS.px(20),
                                    horizontal_alignment=(
                                        ft.CrossAxisAlignment.CENTER
                                    ),
                                    alignment=ft.MainAxisAlignment.CENTER,
                                    controls=[
                                        timer_text,
                                        ft.Row(
                                            alignment=ft.MainAxisAlignment.CENTER,
                                            controls=[start_button, stop_button],
                                        ),
                                    ],
                                ),
                                alignment=ft.Alignment.CENTER,
                                expand=True,
                            ),
                        ],
                    ),
                ),
            ),
        )
        callback(_source(timer_animation))

    icon_timer = ft.Container(
        width=COMPONENT_SIZE,
        height=COMPONENT_SIZE,
        content=ft.Icon(
            ft.Icons.TIMER,
            size=METRICS.px(90),
            color=ft.Colors.WHITE_54,
        ),
        alignment=ft.Alignment.CENTER,
    )
    button = ft.Button(
        color=ft.Colors.WHITE,
        bgcolor=ft.Colors.PINK_ACCENT_400,
        content="¡Apúrate!",
        on_click=open_timer,
        align=ft.Alignment.CENTER,
    )
    return ft.SafeArea(
        content=ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[icon_timer, button],
        )
    )


def rubik_cube_component(callback: SourceCallback) -> ft.Control:
    palette = [
        ft.Colors.RED_500,
        ft.Colors.GREEN_500,
        ft.Colors.BLUE_500,
        ft.Colors.YELLOW_400,
        ft.Colors.ORANGE_500,
        ft.Colors.WHITE,
    ]

    mini_grid = ft.GridView(
        runs_count=3,
        width=COMPONENT_SIZE,
        height=COMPONENT_SIZE,
        spacing=METRICS.px(3),
        run_spacing=METRICS.px(3),
        controls=[
            ft.Container(
                bgcolor=random.choice(palette),
                border_radius=METRICS.px(4),
                animate=ft.Animation(
                    duration=400,
                    curve=ft.AnimationCurve.EASE_IN_OUT,
                ),
            )
            for _ in range(9)
        ],
    )

    def shuffle_preview(e: ft.Event[ft.GestureDetector]) -> None:
        for cell in mini_grid.controls:
            cell.bgcolor = random.choice(palette)
        mini_grid.update()
        callback(_source(rubik_cube_component))

    def enter_rubik_ui(e: ft.Event[ft.Button]) -> None:
        callback(_source(rubik_cube_component))
        from rubik_view import open_rubik_interface

        open_rubik_interface(e.page)

    return ft.SafeArea(
        content=ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.GestureDetector(
                    on_tap=shuffle_preview,
                    on_pan_update=shuffle_preview,
                    content=mini_grid,
                ),
                ft.Button(
                    color=ft.Colors.WHITE,
                    bgcolor=ft.Colors.PINK_ACCENT_400,
                    content="Resolver Cubo",
                    on_click=enter_rubik_ui,
                ),
            ],
        )
    )


def heart_animation(callback: SourceCallback) -> ft.Control:
    def animate_heart(e: ft.Event[ft.Button]) -> None:
        is_broken = container.border_radius == METRICS.px(75)
        container.border_radius = METRICS.px(10) if is_broken else METRICS.px(75)
        container.bgcolor = ft.Colors.RED_300 if is_broken else ft.Colors.RED_600
        container.update()
        callback(_source(heart_animation))

    container = ft.Container(
        width=COMPONENT_SIZE,
        height=COMPONENT_SIZE,
        bgcolor=ft.Colors.RED_600,
        border_radius=METRICS.px(75),
        animate=ft.Animation(
            duration=DEFAULT_ANIMATION_DURATION_MS,
            curve=ft.AnimationCurve.BOUNCE_OUT,
        ),
        alignment=ft.Alignment.CENTER,
        content=ft.Icon(
            ft.Icons.FAVORITE,
            size=METRICS.px(60),
            color=ft.Colors.WHITE,
        ),
    )
    button = ft.Button(
        color=ft.Colors.WHITE,
        bgcolor=ft.Colors.PINK_ACCENT_400,
        content="¡Rómpeme!",
        on_click=animate_heart,
    )
    return ft.SafeArea(
        content=ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[container, button],
        )
    )


def phone_animation(callback: SourceCallback) -> ft.Control:
    def animate_phone(e: ft.Event[ft.Button]) -> None:
        container.scale = 1.3 if container.scale == 1.0 else 1.0
        container.update()
        callback(_source(phone_animation))

    container = ft.Container(
        width=COMPONENT_SIZE,
        height=COMPONENT_SIZE,
        bgcolor=ft.Colors.TEAL_400,
        border_radius=METRICS.px(30),
        scale=1.0,
        animate_scale=ft.Animation(
            duration=DEFAULT_ANIMATION_DURATION_MS,
            curve=ft.AnimationCurve.EASE_IN_OUT,
        ),
        alignment=ft.Alignment.CENTER,
        content=ft.Icon(
            ft.Icons.PHONE,
            size=METRICS.px(60),
            color=ft.Colors.WHITE,
        ),
    )
    button = ft.Button(
        color=ft.Colors.WHITE,
        bgcolor=ft.Colors.PINK_ACCENT_400,
        content="¡Llámame!",
        on_click=animate_phone,
    )
    return ft.SafeArea(
        content=ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[container, button],
        )
    )


def ball_animation(callback: SourceCallback) -> ft.Control:
    async def animate_ball(e: ft.Event[ft.Button]) -> None:
        for _ in range(3):
            container.border_radius = 0
            container.bgcolor = ft.Colors.PURPLE_ACCENT
            container.content = ft.Icon(
                ft.Icons.CHANGE_HISTORY,
                size=METRICS.px(60),
                color=ft.Colors.WHITE,
            )
            container.offset = ft.Offset(0, -0.5)
            container.update()
            await asyncio.sleep(0.15)

            container.offset = ft.Offset(0, 0)
            container.update()
            await asyncio.sleep(0.15)

            container.border_radius = COMPONENT_SIZE / 2
            container.bgcolor = ft.Colors.ORANGE_ACCENT
            container.content = ft.Icon(
                ft.Icons.SPORTS_BASKETBALL,
                size=METRICS.px(60),
                color=ft.Colors.WHITE,
            )
            container.offset = ft.Offset(0, -0.3)
            container.update()
            await asyncio.sleep(0.12)

            container.offset = ft.Offset(0, 0)
            container.update()
            await asyncio.sleep(0.12)

        callback(_source(ball_animation))

    container = ft.Container(
        width=COMPONENT_SIZE,
        height=COMPONENT_SIZE,
        bgcolor=ft.Colors.ORANGE_ACCENT,
        border_radius=COMPONENT_SIZE / 2,
        offset=ft.Offset(0, 0),
        animate_offset=ft.Animation(
            duration=120,
            curve=ft.AnimationCurve.EASE_OUT,
        ),
        alignment=ft.Alignment.CENTER,
        content=ft.Icon(
            icon=ft.Icons.SPORTS_BASKETBALL,
            size=METRICS.px(60),
            color=ft.Colors.WHITE,
        ),
    )
    button = ft.Button(
        color=ft.Colors.WHITE,
        bgcolor=ft.Colors.PINK_ACCENT_400,
        content="¡Bótame!",
        on_click=animate_ball,
    )
    return ft.SafeArea(
        content=ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[container, button],
        )
    )


def sound_box_component(callback: SourceCallback) -> ft.Control:
    def play_audio(e: ft.Event[ft.Container]) -> None:
        base_dir = os.path.dirname(os.path.abspath(__file__))
        audio_path = os.path.join(base_dir, "assets", "song.mp3")

        callback(_source(sound_box_component))

        try:
            if not os.path.exists(audio_path):
                print(f"Archivo de audio no encontrado: {audio_path}")
                return

            system_name = platform.system()
            if system_name == "Windows":
                os.startfile(audio_path)
            elif system_name == "Darwin":
                subprocess.run(["open", audio_path], check=True)
            else:
                subprocess.run(["xdg-open", audio_path], check=True)
        except (OSError, subprocess.SubprocessError) as ex:
            print(f"Error al reproducir audio: {ex}")

    return ft.Container(
        on_click=play_audio,
        bgcolor=ft.Colors.PINK_900,
        border_radius=METRICS.px(12),
        padding=METRICS.px(12),
        alignment=ft.Alignment.CENTER,
        content=ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Icon(
                    ft.Icons.MUSIC_NOTE,
                    color=ft.Colors.WHITE,
                    size=METRICS.px(40),
                ),
                ft.Text(
                    value="Caja de Sonidos",
                    color=ft.Colors.WHITE,
                    weight=ft.FontWeight.BOLD,
                ),
            ],
        ),
    )


def color_palette_component(callback: SourceCallback) -> ft.Control:
    def gesture_detector(
        data: str,
        txt: str,
        color_a: str,
        color_b: str,
        color_c: str,
    ) -> ft.GestureDetector:
        return ft.GestureDetector(
            on_tap=change_theme,
            data=data,
            content=ft.Container(
                content=ft.Row(
                    controls=[
                        ft.Text(
                            value=txt,
                            size=METRICS.font(10),
                            color=ft.Colors.WHITE,
                            weight=ft.FontWeight.BOLD,
                        ),
                        ft.Row(
                            controls=[
                                ft.Container(
                                    width=METRICS.px(10),
                                    height=METRICS.px(10),
                                    bgcolor=color_a,
                                    border_radius=METRICS.px(2),
                                ),
                                ft.Container(
                                    width=METRICS.px(10),
                                    height=METRICS.px(10),
                                    bgcolor=color_b,
                                    border_radius=METRICS.px(2),
                                ),
                                ft.Container(
                                    width=METRICS.px(10),
                                    height=METRICS.px(10),
                                    bgcolor=color_c,
                                    border_radius=METRICS.px(2),
                                ),
                            ],
                            spacing=METRICS.px(2),
                        ),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
                bgcolor=ft.Colors.PURPLE_900,
                padding=METRICS.px(6),
                border_radius=METRICS.px(5),
                ink=True,
            ),
        )

    def change_theme(e: ft.TapEvent) -> None:
        palette_type = str(e.control.data)
        page = e.page

        if palette_type == "color1":
            card_container.bgcolor = ft.Colors.BLUE_GREY_800
            page.bgcolor = ft.Colors.BLUE_900
        elif palette_type == "color2":
            card_container.bgcolor = ft.Colors.DEEP_PURPLE_800
            page.bgcolor = ft.Colors.INDIGO_900
        elif palette_type == "color3":
            card_container.bgcolor = ft.Colors.BROWN_800
            page.bgcolor = ft.Colors.DEEP_ORANGE_900

        card_container.update()
        page.update()
        callback(_source(color_palette_component))

    card_container = ft.Container(
        content=ft.Column(
            controls=[
                ft.Row(
                    controls=[
                        ft.Icon(
                            icon=ft.Icons.PALETTE,
                            color=ft.Colors.WHITE,
                            size=METRICS.px(22),
                        ),
                        ft.Text(
                            value="Paleta Colores",
                            color=ft.Colors.WHITE,
                            weight=ft.FontWeight.BOLD,
                            size=METRICS.font(12),
                        ),
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=METRICS.px(5),
                ),
                gesture_detector(
                    "color1",
                    "Color 1",
                    ft.Colors.BLUE_400,
                    ft.Colors.ORANGE_400,
                    ft.Colors.RED_400,
                ),
                gesture_detector(
                    "color2",
                    "Color 2",
                    ft.Colors.BLUE_400,
                    ft.Colors.CYAN_400,
                    ft.Colors.PURPLE_400,
                ),
                gesture_detector(
                    "color3",
                    "Color 3",
                    ft.Colors.RED_400,
                    ft.Colors.ORANGE_400,
                    ft.Colors.AMBER_400,
                ),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=METRICS.px(4),
        ),
        bgcolor=ft.Colors.PURPLE_700,
        border_radius=ft.BorderRadius.all(METRICS.px(15)),
        padding=METRICS.px(8),
        on_click=None,
        ink=True,
    )
    return ft.SafeArea(card_container)


def clock_component(callback: SourceCallback) -> ft.Control:
    now = datetime.datetime.now()
    time_str = now.strftime("%H:%M")
    date_str = now.strftime("%d/%m/%Y")

    def show_clock_info(e: ft.Event[ft.Container]) -> None:
        callback(_source(clock_component))

    return ft.Container(
        content=ft.Column(
            controls=[
                ft.Icon(
                    icon=ft.Icons.ACCESS_TIME,
                    color=ft.Colors.WHITE,
                    size=METRICS.px(30),
                ),
                ft.Text(
                    value=time_str,
                    color=ft.Colors.WHITE,
                    weight=ft.FontWeight.BOLD,
                    size=METRICS.font(16),
                ),
                ft.Text(
                    value=date_str,
                    color=ft.Colors.WHITE_70,
                    size=METRICS.font(12),
                ),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        bgcolor=ft.Colors.INDIGO_700,
        border_radius=ft.BorderRadius.all(METRICS.px(15)),
        on_click=show_clock_info,
        ink=True,
    )


@dataclass(frozen=True, slots=True)
class ComponentSpec:
    key: str
    build: WidgetFactory


COMPONENTS: tuple[ComponentSpec, ...] = (
    ComponentSpec("opacity", opacity_animation),
    ComponentSpec("rotation", rotation_animation),
    ComponentSpec("scale", scale_animation),
    ComponentSpec("color_morph", color_morph_animation),
    ComponentSpec("offset_slide", offset_slide_animation),
    ComponentSpec("flip_switcher", flip_switcher_animation),
    ComponentSpec("sunflower", sunflower_animation),
    ComponentSpec("timer", timer_animation),
    ComponentSpec("rubik", rubik_cube_component),
    ComponentSpec("heart", heart_animation),
    ComponentSpec("phone", phone_animation),
    ComponentSpec("ball", ball_animation),
    ComponentSpec("sound_box", sound_box_component),
    ComponentSpec("color_palette", color_palette_component),
    ComponentSpec("clock", clock_component),
)


def build_widgets(callback: SourceCallback) -> list[ft.Control]:
    return [spec.build(callback) for spec in COMPONENTS]
