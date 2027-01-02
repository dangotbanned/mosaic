from __future__ import annotations

from typing import TYPE_CHECKING

from mosaic_spec import (
    AxisY,
    Cell,
    DataCSV,
    DataDefinition,
    DataFile,
    DataJSON,
    DataJSONObjects,
    DataParquet,
    DataSpatial,
    DataTable,
    Graticule,
    Voronoi,
    options,
)

if TYPE_CHECKING:
    from mosaic_spec import PlotMarkData, RectY, Sphere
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


def test_data() -> None:
    def good(**kwds: Unpack[options.Data]) -> tuple[DataDefinition, ...]:
        csv = DataCSV(type="csv", file="file.csv", **kwds)
        file = DataFile(file="file.csv", **kwds)
        json = DataJSON(type="json", file="file.json", **kwds)
        json_objects = DataJSONObjects(type="json", data=[], **kwds)
        parquet = DataParquet(type="parquet", file="file.parquet", **kwds)
        spatial = DataSpatial(type="spatial", file="file.gpkg", **kwds)
        table = DataTable(type="table", query="FROM unnest({'a': 84, 'b': 2})", **kwds)
        return (csv, file, json, json_objects, parquet, spatial, table)

    def bad(**kwds: Unpack[options.Data]) -> None:
        _csv: DataCSV = kwds  # ty: ignore[invalid-assignment] # pyrefly: ignore[bad-assignment]
        _file: DataFile = kwds  # ty: ignore[invalid-assignment] # pyrefly: ignore[bad-assignment]
        _json: DataJSON = kwds  # ty: ignore[invalid-assignment] # pyrefly: ignore[bad-assignment]
        _json_objects: DataJSONObjects = kwds  # ty: ignore[invalid-assignment] # pyrefly: ignore[bad-assignment]
        _parquet: DataParquet = kwds  # ty: ignore[invalid-assignment] # pyrefly: ignore[bad-assignment]
        _spatial: DataSpatial = kwds  # ty: ignore[invalid-assignment] # pyrefly: ignore[bad-assignment]
        _table: DataTable = kwds  # ty: ignore[invalid-assignment] # pyrefly: ignore[bad-assignment]

    good(select=("*",), where=[], replace=False, view=False, temp=False)
    good(**options.Data(select=["a", "b"]))
    good()

    bad(
        view=True,
        where=iter(["`Iterator[str]` is not assignable to `Sequence[str]`"]),  # ty: ignore[invalid-argument-type] # pyrefly: ignore[bad-argument-type]
    )
    bad(
        select=["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k"],
        file="not/allowed/to/pass/file/here.txt",  # ty: ignore[unknown-argument] # pyrefly: ignore[unexpected-keyword]
    )
