from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from mosaic_spec import PlotMarkData, RectY, options
    from mosaic_spec._typing_compat import Unpack


def test_marks() -> None:
    def good_1(data: PlotMarkData, **kwds: Unpack[options.RectY]) -> RectY:
        return {"mark": "rectY", "data": data, **kwds}

    def good_2(data: PlotMarkData, /, **kwds: Unpack[options.RectY]) -> RectY:
        return {"mark": "rectY", "data": data, **kwds}

    def good_3(kwds: options.RectY) -> RectY:
        return {"mark": "rectY", "data": [], **kwds}

    def good_4(data: PlotMarkData) -> RectY:
        return {"mark": "rectY", "data": data}

    def bad_1(**kwds: Unpack[options.RectY]) -> RectY:
        return {"mark": "rectY", **kwds}  # ty: ignore[invalid-explicit-return, missing-typed-dict-key]

    def bad_2(**kwds: Unpack[options.RectY]) -> RectY:
        return bad_1(mark="rectY", **kwds)  # ty: ignore[unknown-argument]
