from __future__ import annotations

import math
import tkinter
from dataclasses import dataclass

REFERENCE_WIDTH = 1920
REFERENCE_HEIGHT = 1080
WIDGET_COUNT = 15
GRID_CANDIDATE_COLUMNS = (3, 4, 5)
COMPONENT_RATIO = 0.74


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


def _compute_grid(panel: int, padding: int, spacing: int) -> GridLayout:
    inner = panel - 2 * padding
    best: GridLayout | None = None
    for columns in GRID_CANDIDATE_COLUMNS:
        rows = math.ceil(WIDGET_COUNT / columns)
        tile_width = (inner - (columns - 1) * spacing) / columns
        tile_height = (inner - (rows - 1) * spacing) / rows
        tile = min(tile_width, tile_height)
        candidate = GridLayout(columns=columns, rows=rows, tile=round(tile))
        if best is None or candidate.tile > best.tile:
            best = candidate
    return best if best is not None else GridLayout(1, WIDGET_COUNT, inner)


@dataclass(frozen=True, slots=True)
class ScreenMetrics:
    """Geometry derived from the screen size instead of hard-coded pixels."""

    width: int
    height: int

    @classmethod
    def from_screen(cls) -> ScreenMetrics:
        return cls(*_query_screen_size())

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
    def grid(self) -> GridLayout:
        return _compute_grid(self.panel, self.padding, self.grid_spacing)

    @property
    def grid_columns(self) -> int:
        return self.grid.columns

    @property
    def component_size(self) -> int:
        return round(self.grid.tile * COMPONENT_RATIO)

    @property
    def min_window_width(self) -> int:
        return self.px(900)

    @property
    def min_window_height(self) -> int:
        return self.px(600)


screen_metrics = ScreenMetrics.from_screen()
