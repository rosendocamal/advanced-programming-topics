from __future__ import annotations

import math
import tkinter
from dataclasses import dataclass

import flet as ft

REFERENCE_WIDTH = 1920
REFERENCE_HEIGHT = 1080
WIDGET_COUNT = 15
GRID_CANDIDATE_COLUMNS = (3, 4, 5)
BOTTOM_BAR_HEIGHT = 80
WINDOW_FRAME_ALLOWANCE = 32
CARD_BUTTON_SLOT = 56
MIN_COMPONENT_SIZE = 48


def _query_screen_size() -> tuple[int, int]:
    root = tkinter.Tk()
    root.withdraw()
    try:
        return root.winfo_screenwidth(), root.winfo_screenheight()
    finally:
        root.destroy()


@dataclass(frozen=True, slots=True)
class GridLayout:
    columns: int
    rows: int
    tile: int
    cell_width: float
    cell_height: float
    aspect_ratio: float


def _compute_grid(
    content_width: int,
    content_height: int,
    spacing: int,
) -> GridLayout:
    best: GridLayout | None = None
    for columns in GRID_CANDIDATE_COLUMNS:
        rows = math.ceil(WIDGET_COUNT / columns)
        cell_width = (content_width - (columns - 1) * spacing) / columns
        cell_height = (content_height - (rows - 1) * spacing) / rows
        tile = max(1, math.floor(min(cell_width, cell_height)))
        aspect_ratio = (
            cell_width / cell_height if cell_height < cell_width else 1.0
        )
        candidate = GridLayout(
            columns=columns,
            rows=rows,
            tile=tile,
            cell_width=cell_width,
            cell_height=cell_height,
            aspect_ratio=aspect_ratio,
        )
        if best is None or candidate.tile > best.tile:
            best = candidate
    return best if best is not None else GridLayout(1, WIDGET_COUNT, 1, 1, 1, 1)


@dataclass(frozen=True, slots=True)
class CodePalette:
    background: str
    foreground: str
    keyword: str
    function: str
    string: str
    comment: str
    number: str
    builtin: str
    operator: str
    meta: str


@dataclass(frozen=True, slots=True)
class Palette:
    key: str
    label: str
    page_bg: str
    left_panel: str
    right_panel: str
    bottom_bar: str
    accent: str
    button: str
    palette_card: str
    palette_row: str
    sound_card: str
    code: CodePalette


PALETTES: dict[str, Palette] = {
    "default": Palette(
        key="default",
        label="Rosa",
        page_bg=ft.Colors.SURFACE,
        left_panel=ft.Colors.PINK_ACCENT,
        right_panel=ft.Colors.WHITE_10,
        bottom_bar=ft.Colors.PINK_ACCENT_100,
        accent=ft.Colors.PINK_ACCENT,
        button=ft.Colors.PINK_ACCENT_400,
        palette_card=ft.Colors.PURPLE_700,
        palette_row=ft.Colors.PURPLE_900,
        sound_card=ft.Colors.PINK_900,
        code=CodePalette(
            background=ft.Colors.TRANSPARENT,
            foreground=ft.Colors.WHITE,
            keyword=ft.Colors.PINK_200,
            function=ft.Colors.PINK_100,
            string=ft.Colors.GREEN_300,
            comment=ft.Colors.WHITE_38,
            number=ft.Colors.AMBER_200,
            builtin=ft.Colors.CYAN_200,
            operator=ft.Colors.WHITE_70,
            meta=ft.Colors.PURPLE_200,
        ),
    ),
    "color1": Palette(
        key="color1",
        label="Color 1",
        page_bg=ft.Colors.BLUE_900,
        left_panel=ft.Colors.BLUE_GREY_800,
        right_panel=ft.Colors.BLUE_GREY_900,
        bottom_bar=ft.Colors.BLUE_100,
        accent=ft.Colors.BLUE_400,
        button=ft.Colors.BLUE_400,
        palette_card=ft.Colors.BLUE_GREY_800,
        palette_row=ft.Colors.BLUE_GREY_900,
        sound_card=ft.Colors.BLUE_GREY_900,
        code=CodePalette(
            background=ft.Colors.TRANSPARENT,
            foreground=ft.Colors.WHITE,
            keyword=ft.Colors.BLUE_200,
            function=ft.Colors.LIGHT_BLUE_200,
            string=ft.Colors.GREEN_300,
            comment=ft.Colors.WHITE_38,
            number=ft.Colors.AMBER_200,
            builtin=ft.Colors.CYAN_200,
            operator=ft.Colors.BLUE_GREY_200,
            meta=ft.Colors.PURPLE_200,
        ),
    ),
    "color2": Palette(
        key="color2",
        label="Color 2",
        page_bg=ft.Colors.INDIGO_900,
        left_panel=ft.Colors.DEEP_PURPLE_800,
        right_panel=ft.Colors.INDIGO_800,
        bottom_bar=ft.Colors.DEEP_PURPLE_100,
        accent=ft.Colors.CYAN_400,
        button=ft.Colors.DEEP_PURPLE_400,
        palette_card=ft.Colors.DEEP_PURPLE_800,
        palette_row=ft.Colors.INDIGO_900,
        sound_card=ft.Colors.INDIGO_900,
        code=CodePalette(
            background=ft.Colors.TRANSPARENT,
            foreground=ft.Colors.WHITE,
            keyword=ft.Colors.CYAN_200,
            function=ft.Colors.LIGHT_BLUE_200,
            string=ft.Colors.LIGHT_GREEN_200,
            comment=ft.Colors.WHITE_38,
            number=ft.Colors.AMBER_200,
            builtin=ft.Colors.TEAL_200,
            operator=ft.Colors.BLUE_GREY_200,
            meta=ft.Colors.PURPLE_200,
        ),
    ),
    "color3": Palette(
        key="color3",
        label="Color 3",
        page_bg=ft.Colors.DEEP_ORANGE_900,
        left_panel=ft.Colors.BROWN_800,
        right_panel=ft.Colors.BROWN_900,
        bottom_bar=ft.Colors.ORANGE_100,
        accent=ft.Colors.ORANGE_400,
        button=ft.Colors.BROWN_500,
        palette_card=ft.Colors.BROWN_800,
        palette_row=ft.Colors.DEEP_ORANGE_900,
        sound_card=ft.Colors.DEEP_ORANGE_900,
        code=CodePalette(
            background=ft.Colors.TRANSPARENT,
            foreground=ft.Colors.WHITE,
            keyword=ft.Colors.ORANGE_200,
            function=ft.Colors.AMBER_200,
            string=ft.Colors.LIGHT_GREEN_200,
            comment=ft.Colors.WHITE_38,
            number=ft.Colors.YELLOW_200,
            builtin=ft.Colors.TEAL_200,
            operator=ft.Colors.WHITE_70,
            meta=ft.Colors.PINK_200,
        ),
    ),
}

active_palette = PALETTES["default"]


def get_palette() -> Palette:
    return active_palette


def set_palette(key: str) -> Palette:
    global active_palette
    active_palette = PALETTES.get(key, PALETTES["default"])
    return active_palette


@dataclass(frozen=True, slots=True)
class ScreenMetrics:
    """Geometry derived from the screen size instead of hard-coded pixels."""

    width: int
    height: int

    @classmethod
    def from_screen(cls) -> ScreenMetrics:
        return cls(*_query_screen_size())

    @classmethod
    def from_size(cls, width: int, height: int) -> ScreenMetrics:
        return cls(max(1, width), max(1, height))

    @property
    def scale(self) -> float:
        return self.width / REFERENCE_WIDTH

    def px(self, base: float) -> int:
        return max(1, round(base * self.scale))

    def font(self, base: int) -> int:
        return max(base, self.px(base))

    @property
    def panel(self) -> int:
        return self.px(800)

    @property
    def margin(self) -> int:
        return self.px(15)

    @property
    def padding(self) -> int:
        return self.px(30)

    @property
    def border_radius(self) -> int:
        return self.px(20)

    @property
    def grid_spacing(self) -> int:
        return self.px(3)

    @property
    def bottom_bar_height(self) -> int:
        return self.px(BOTTOM_BAR_HEIGHT)

    @property
    def window_frame_allowance(self) -> int:
        return self.px(WINDOW_FRAME_ALLOWANCE)

    @property
    def card_button_slot(self) -> int:
        return self.px(CARD_BUTTON_SLOT)

    @property
    def content_width(self) -> int:
        return max(
            1,
            self.width // 2 - 2 * self.margin - 2 * self.padding,
        )

    @property
    def content_height(self) -> int:
        available = (
            self.height
            - self.window_frame_allowance
            - self.bottom_bar_height
            - 2 * self.margin
            - 2 * self.padding
        )
        return max(1, available)

    @property
    def grid(self) -> GridLayout:
        return _compute_grid(
            self.content_width,
            self.content_height,
            self.grid_spacing,
        )

    @property
    def grid_columns(self) -> int:
        return self.grid.columns

    @property
    def grid_aspect_ratio(self) -> float:
        return self.grid.aspect_ratio

    @property
    def component_size(self) -> int:
        return max(
            self.px(MIN_COMPONENT_SIZE),
            self.grid.tile - self.card_button_slot,
        )

    @property
    def min_window_width(self) -> int:
        return self.px(900)

    @property
    def min_window_height(self) -> int:
        return self.px(600)


screen_metrics = ScreenMetrics.from_screen()
