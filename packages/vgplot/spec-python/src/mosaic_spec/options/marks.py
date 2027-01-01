from __future__ import annotations

from mosaic_spec._gen import ParamRef, marks as _marks
from mosaic_spec._typing_compat import TypeAliasType


class Mark(_marks._MarkOptions, closed=True): ...


class Area(_marks._AreaOptions, closed=True): ...


class AreaX(_marks._AreaXOptions, closed=True): ...


class AreaY(_marks._AreaYOptions, closed=True): ...


class AxisX(_marks._AxisXOptions, closed=True): ...


class AxisY(_marks._AxisYOptions, closed=True): ...


class Arrow(_marks._ArrowOptions, closed=True): ...


class BarX(_marks._BarXOptions, closed=True): ...


class BarY(_marks._BarYOptions, closed=True): ...


class Cell(_marks._CellOptions, closed=True): ...


class Circle(_marks._DotBaseOptions, _marks._DotXX, _marks._DotYY, closed=True): ...


class Contour(_marks._ContourOptions, closed=True): ...


class DelaunayLink(_marks._DelaunayOptions, closed=True): ...


class DenseLine(_marks._DenseLineOptions, closed=True): ...


class Density(_marks._Density2DOptions, closed=True): ...


class DensityX1(_marks._Density1DOptions, _marks._DensityAreaXOptions, closed=True): ...


class DensityX2(_marks._Density1DOptions, _marks._DensityLineXOptions, closed=True): ...


class DensityX3(_marks._Density1DOptions, _marks._DensityDotXOptions, closed=True): ...


class DensityX4(_marks._Density1DOptions, _marks._DensityTextXOptions, closed=True): ...


class DensityY1(_marks._Density1DOptions, _marks._DensityAreaYOptions, closed=True): ...


class DensityY2(_marks._Density1DOptions, _marks._DensityLineYOptions, closed=True): ...


class DensityY3(_marks._Density1DOptions, _marks._DensityDotYOptions, closed=True): ...


class DensityY4(_marks._Density1DOptions, _marks._DensityTextYOptions, closed=True): ...


class Dot(_marks._DotOptions, closed=True): ...


class DotX(_marks._DotXOptions, closed=True): ...


class DotY(_marks._DotYOptions, closed=True): ...


class ErrorBarX(_marks._ErrorBarXOptions, closed=True): ...


class ErrorBarY(_marks._ErrorBarYOptions, closed=True): ...


class Frame(_marks._FrameOptions, closed=True): ...


class Geo(_marks._GeoOptions, closed=True): ...


class GridX(_marks._GridXOptions, closed=True): ...


class GridY(_marks._GridYOptions, closed=True): ...


class Hexagon(_marks._DotBaseOptions, _marks._DotXX, _marks._DotYY, closed=True): ...


class Hexbin(_marks._HexbinOptions, closed=True): ...


class Hexgrid(_marks._HexgridOptions, closed=True): ...


class Image(_marks._ImageOptions, closed=True): ...


class Link(_marks._LinkOptions, closed=True): ...


class Line(_marks._LineOptions, closed=True): ...


class LineX(_marks._LineXOptions, closed=True): ...


class LineY(_marks._LineYOptions, closed=True): ...


class Raster(_marks._RasterOptions, closed=True): ...


class RasterTile(_marks._RasterOptions, total=False, closed=True):
    origin: ParamRef | tuple[float, float]
    """The coordinates of the tile origin in the **x** and **y** data domains. Defaults to [0, 0]."""


class Rect(_marks._RectOptions, closed=True): ...


class RectX(_marks._RectXOptions, closed=True): ...


class RectY(_marks._RectYOptions, closed=True): ...


class RegressionY(_marks._RegressionYOptions, closed=True): ...


class RuleX(_marks._RuleXOptions, closed=True): ...


class RuleY(_marks._RuleYOptions, closed=True): ...


class Text(_marks._TextOptions, closed=True): ...


class TextX(_marks._TextXOptions, closed=True): ...


class TextY(_marks._TextYOptions, closed=True): ...


class TickX(_marks._TickXOptions, closed=True): ...


class TickY(_marks._TickYOptions, closed=True): ...


class Vector(_marks._VectorOptions, closed=True): ...


class WaffleX(_marks._BarXOptions, _marks._WaffleOptions, closed=True): ...


class WaffleY(_marks._BarYOptions, _marks._WaffleOptions, closed=True): ...


DensityX = TypeAliasType("DensityX", DensityX1 | DensityX2 | DensityX3 | DensityX4)
DensityY = TypeAliasType("DensityY", DensityY1 | DensityY2 | DensityY3 | DensityY4)


# NOTE: Aliases for identical options to something else
Sphere = Graticule = Mark
CellX = CellY = Cell
VoronoiMesh = Voronoi = Hull = DelaunayMesh = DelaunayLink
Heatmap = Raster
VectorX = VectorY = Spike = Vector
GridFx = GridX
GridFy = GridY
AxisFx = AxisX
AxisFy = AxisY
