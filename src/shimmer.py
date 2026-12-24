from __future__ import annotations

import asyncio
from dataclasses import dataclass

import flet as ft

from layout import PALETTES, WIDGET_COUNT, Palette, ScreenMetrics

STARTUP_TOTAL_SECONDS = 2.0
STARTUP_SETTLE_SECONDS = 1.0
SHIMMER_PERIOD_MS = 1000
SHIMMER_SETTLE_MS = 1000
CLOSE_TOTAL_SECONDS = 2.0
CLOSE_FRAME_SECONDS = 0.05
CLOSE_FADE_MS = 2000


@dataclass(slots=True)
class _Overlay:
    control: ft.Container
    shimmer_layer: ft.Container
    fade_layer: ft.Container | None = None


class AppShimmer:
    def __init__(self, page: ft.Page) -> None:
        self.page = page
        self._overlay: ft.Container | None = None
        self._closing = False

    def start_startup(self, metrics: ScreenMetrics) -> None:
        if self._overlay is not None or self._closing:
            return
        overlay = self._build_overlay(
            metrics,
            PALETTES["default"],
            closing=False,
        )
        self._overlay = overlay.control
        self.page.overlay.append(overlay.control)
        self.page.update()
        self.page.run_task(self._finish_startup, overlay)

    async def _finish_startup(self, overlay: _Overlay) -> None:
        await asyncio.sleep(STARTUP_TOTAL_SECONDS - STARTUP_SETTLE_SECONDS)
        if self._closing or self._overlay is not overlay.control:
            return
        overlay.shimmer_layer.opacity = 0
        overlay.shimmer_layer.update()
        await asyncio.sleep(STARTUP_SETTLE_SECONDS)
        if self._overlay is overlay.control:
            self._remove_overlay(overlay.control)

    async def show_close(self, metrics: ScreenMetrics, palette: Palette) -> None:
        if self._closing:
            return
        self._closing = True
        self._discard_overlay()
        overlay = self._build_overlay(metrics, palette, closing=True)
        self._overlay = overlay.control
        self.page.overlay.append(overlay.control)
        self.page.update()
        if self._overlay is not overlay.control:
            return
        await asyncio.sleep(CLOSE_FRAME_SECONDS)
        if self._overlay is not overlay.control:
            return
        fade_layer = overlay.fade_layer
        if fade_layer is not None:
            fade_layer.opacity = 1
            fade_layer.update()
        await asyncio.sleep(CLOSE_TOTAL_SECONDS)
        self._remove_overlay(overlay.control)

    def _discard_overlay(self) -> None:
        overlay = self._overlay
        if overlay is None:
            return
        self._overlay = None
        if overlay in self.page.overlay:
            self.page.overlay.remove(overlay)

    def _remove_overlay(self, overlay: ft.Container) -> None:
        if overlay in self.page.overlay:
            self.page.overlay.remove(overlay)
        if self._overlay is overlay:
            self._overlay = None
        self.page.update()

    def _build_overlay(
        self,
        metrics: ScreenMetrics,
        palette: Palette,
        *,
        closing: bool,
    ) -> _Overlay:
        active_palette = palette if closing else PALETTES["default"]
        gradient = (
            self._closing_gradient(active_palette)
            if closing
            else self._startup_gradient(active_palette)
        )
        layers: list[ft.Control] = []
        if not closing:
            layers.append(
                ft.Container(
                    left=0,
                    top=0,
                    right=0,
                    bottom=0,
                    content=self._main_surfaces(metrics, active_palette),
                )
            )
        shimmer_layer = ft.Container(
            left=0,
            top=0,
            right=0,
            bottom=0,
            opacity=1,
            animate_opacity=(
                ft.Animation(
                    duration=SHIMMER_SETTLE_MS,
                    curve=ft.AnimationCurve.EASE_IN_OUT,
                )
                if not closing
                else None
            ),
            content=ft.Shimmer(
                gradient=gradient,
                direction=ft.ShimmerDirection.LTR,
                period=SHIMMER_PERIOD_MS,
                content=self._skeleton(metrics, active_palette),
            ),
        )
        layers.append(shimmer_layer)
        fade_layer: ft.Container | None = None
        if closing:
            fade_layer = ft.Container(
                left=0,
                top=0,
                right=0,
                bottom=0,
                bgcolor=ft.Colors.BLACK,
                opacity=0,
                animate_opacity=ft.Animation(
                    duration=CLOSE_FADE_MS,
                    curve=ft.AnimationCurve.EASE_IN,
                ),
            )
            layers.append(fade_layer)
        control = ft.Container(
            left=0,
            top=0,
            right=0,
            bottom=0,
            bgcolor=active_palette.page_bg,
            content=ft.Stack(expand=True, controls=layers),
        )
        return _Overlay(
            control=control,
            shimmer_layer=shimmer_layer,
            fade_layer=fade_layer,
        )

    def _root_layout(self, controls: list[ft.Control]) -> ft.Control:
        return ft.Container(
            expand=True,
            padding=self.page.padding,
            content=ft.Column(
                expand=True,
                spacing=self.page.spacing,
                alignment=self.page.vertical_alignment,
                horizontal_alignment=self.page.horizontal_alignment,
                controls=controls,
            ),
        )

    def _main_surfaces(
        self,
        metrics: ScreenMetrics,
        palette: Palette,
    ) -> ft.Control:
        return self._root_layout(
            [
                ft.SafeArea(
                    expand=True,
                    content=ft.Row(
                        expand=True,
                        controls=[
                            ft.Container(
                                expand=True,
                                margin=metrics.margin,
                                bgcolor=palette.left_panel,
                                border_radius=ft.BorderRadius.all(
                                    metrics.border_radius
                                ),
                            ),
                            ft.Container(
                                expand=True,
                                margin=metrics.margin,
                                bgcolor=palette.right_panel,
                                border_radius=ft.BorderRadius.all(
                                    metrics.border_radius
                                ),
                            ),
                        ],
                    ),
                ),
                ft.BottomAppBar(
                    height=metrics.bottom_bar_height,
                    margin=metrics.margin,
                    padding=ft.Padding.symmetric(
                        horizontal=metrics.px(16),
                        vertical=metrics.px(12),
                    ),
                    bgcolor=palette.bottom_bar,
                    border_radius=ft.BorderRadius.all(metrics.border_radius),
                ),
            ]
        )

    def _skeleton(
        self,
        metrics: ScreenMetrics,
        palette: Palette,
    ) -> ft.Control:
        tile_controls = [
            ft.Container(
                bgcolor=palette.palette_row,
                border_radius=ft.BorderRadius.all(metrics.px(10)),
            )
            for _ in range(WIDGET_COUNT)
        ]
        left_panel = ft.Container(
            expand=True,
            margin=metrics.margin,
            padding=metrics.padding,
            bgcolor=palette.left_panel,
            border_radius=ft.BorderRadius.all(metrics.border_radius),
            alignment=ft.Alignment.CENTER,
            content=ft.GridView(
                expand=True,
                runs_count=metrics.grid_columns,
                child_aspect_ratio=metrics.grid_aspect_ratio,
                spacing=metrics.grid_spacing,
                run_spacing=metrics.grid_spacing,
                controls=tile_controls,
            ),
        )
        right_panel = ft.Container(
            expand=True,
            margin=metrics.margin,
            padding=metrics.padding,
            bgcolor=palette.right_panel,
            border_radius=ft.BorderRadius.all(metrics.border_radius),
            alignment=ft.Alignment.TOP_LEFT,
            content=ft.Column(
                expand=True,
                spacing=metrics.px(12),
                horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
                controls=[
                    ft.Container(
                        height=metrics.px(20),
                        bgcolor=palette.palette_row,
                        border_radius=ft.BorderRadius.all(metrics.px(6)),
                    )
                    for _ in range(8)
                ],
            ),
        )
        bottom_bar = ft.BottomAppBar(
            height=metrics.bottom_bar_height,
            margin=metrics.margin,
            padding=ft.Padding.symmetric(
                horizontal=metrics.px(16),
                vertical=metrics.px(12),
            ),
            bgcolor=palette.bottom_bar,
            border_radius=ft.BorderRadius.all(metrics.border_radius),
            content=ft.Row(
                alignment=ft.MainAxisAlignment.END,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=metrics.px(10),
                controls=[
                    ft.Container(
                        width=metrics.px(48),
                        height=metrics.px(48),
                        bgcolor=palette.palette_row,
                        border_radius=ft.BorderRadius.all(metrics.px(24)),
                    )
                    for _ in range(3)
                ],
            ),
        )
        return self._root_layout(
            [
                ft.SafeArea(
                    expand=True,
                    content=ft.Row(
                        expand=True,
                        controls=[left_panel, right_panel],
                    ),
                ),
                bottom_bar,
            ]
        )

    def _startup_gradient(self, palette: Palette) -> ft.LinearGradient:
        return ft.LinearGradient(
            begin=ft.Alignment(-1, 0),
            end=ft.Alignment(1, 0),
            colors=[
                palette.left_panel,
                ft.Colors.PINK_ACCENT_700,
                ft.Colors.PINK_ACCENT,
                ft.Colors.PINK_ACCENT_200,
                palette.accent,
            ],
            stops=[0.0, 0.3, 0.5, 0.7, 1.0],
        )

    def _closing_gradient(self, palette: Palette) -> ft.LinearGradient:
        if palette.key == "default":
            colors = [
                palette.bottom_bar,
                palette.left_panel,
                palette.bottom_bar,
            ]
            stops = [0.0, 0.5, 1.0]
        else:
            colors = [
                palette.left_panel,
                palette.accent,
                palette.palette_card,
                palette.accent,
                palette.left_panel,
            ]
            stops = [0.0, 0.25, 0.5, 0.75, 1.0]
        return ft.LinearGradient(
            begin=ft.Alignment(-1, 0),
            end=ft.Alignment(1, 0),
            colors=colors,
            stops=stops,
        )
