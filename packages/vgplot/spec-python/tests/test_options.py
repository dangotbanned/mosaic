from __future__ import annotations

from typing import TYPE_CHECKING

from mosaic_spec import AxisY, Cell, Graticule, Voronoi

if TYPE_CHECKING:
    from mosaic_spec import PlotMarkData, RectY, Sphere, options
    from mosaic_spec._typing_compat import Unpack


def test_marks_normal() -> None:
    def good_1(data: PlotMarkData, **kwds: Unpack[options.RectY]) -> RectY:
        return {"mark": "rectY", "data": data, **kwds}

    def good_2(data: PlotMarkData, /, **kwds: Unpack[options.RectY]) -> RectY:
        return {"mark": "rectY", "data": data, **kwds}

    def good_3(kwds: options.RectY) -> RectY:
        return {"mark": "rectY", "data": [], **kwds}

    def good_4(data: PlotMarkData) -> RectY:
        return {"mark": "rectY", "data": data}

    def bad_1(**kwds: Unpack[options.RectY]) -> RectY:
        return {"mark": "rectY", **kwds}  # ty: ignore[invalid-explicit-return, missing-typed-dict-key]  # pyrefly: ignore[bad-typed-dict-key]

    def bad_2(**kwds: Unpack[options.RectY]) -> RectY:
        return bad_1(mark="rectY", **kwds)  # ty: ignore[unknown-argument] # pyrefly: ignore[unexpected-keyword]


def test_marks_runtime_aliases() -> None:
    """Covers [untyped global expressions][1].

    [1]: https://typing.python.org/en/latest/spec/aliases.html#typealias
    """

    def good_1(**kwds: Unpack[options.Mark]) -> Sphere:
        return {"mark": "sphere", **kwds}

    def good_2(**kwds: Unpack[options.Sphere]) -> Sphere:
        return {"mark": "sphere", **kwds}

    def good_3(**kwds: Unpack[options.Sphere]) -> Graticule:
        return Graticule(mark="graticule", **kwds)

    def good_4(a: options.CellX, b: options.CellY) -> Cell:
        return {"mark": "cell", "data": {"source": ""}, **a, **b}

    def good_5(
        a: options.VoronoiMesh, b: options.Hull, c: options.DelaunayMesh, d: options.DelaunayLink
    ) -> Voronoi:
        f = Voronoi(mark="voronoi", data=[])
        f.update(a)
        f.update(**b)
        f |= c  # pyrefly: ignore[unsupported-operation]
        return f | d  # pyrefly: ignore[unsupported-operation]

    def bad_1(kwds: options.AxisFx) -> AxisY:
        return AxisY(mark="axisY", **kwds)  # ty: ignore[unknown-typed-dict-constructor-key]  # pyrefly: ignore[unexpected-keyword]

    def bad_2() -> AxisY:
        return bad_1(
            {
                "inset": 1,
                "inset_bottom": 2,
                "x": {"sql": "select"},
                "inset_left": 3,  # ty: ignore[unknown-typed-dict-constructor-key]  # pyrefly: ignore[bad-typed-dict-key]
                "inset_right": 4,  # ty: ignore[unknown-typed-dict-constructor-key]  # pyrefly: ignore[bad-typed-dict-key]
            }  # ty: ignore[invalid-argument-type]
        )
