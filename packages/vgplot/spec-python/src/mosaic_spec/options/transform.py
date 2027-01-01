from __future__ import annotations

from mosaic_spec._gen import transform as _transform


class Window(_transform._WindowOptions, closed=True): ...


class Aggregate(_transform._WindowOptions, _transform._AggregateOptions, closed=True): ...
