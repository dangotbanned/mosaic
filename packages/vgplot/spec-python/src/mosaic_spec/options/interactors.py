from __future__ import annotations

from mosaic_spec._gen import interactors as _interactors
from mosaic_spec._gen.interactors import BrushStyles as BrushStyles  # ruff: ignore[useless-import-alias]


class Interval1D(_interactors._Interval1DOptions, closed=True): ...


class Interval2D(_interactors._Interval2DOptions, closed=True): ...


class PanZoom(_interactors._PanZoomOptions, closed=True): ...


class Nearest(_interactors._NearestOptions, closed=True): ...


class Region(_interactors._RegionOptions, closed=True): ...


class Toggle(_interactors._ToggleOptions, closed=True): ...


Pan = PanZoom
