# NOTE: DO NOT EDIT MANUALLY.
# Regenerate with: pnpm generate
from __future__ import annotations

from typing import TYPE_CHECKING, Annotated as A, Literal as L

from mosaic_spec._typing_compat import Required, TypeAliasType, TypedDict

if TYPE_CHECKING:
    from collections.abc import Sequence

    from mosaic_spec._gen._typing import ArgLagLead, TransformField
    from mosaic_spec._gen.params import ParamRef
    from mosaic_spec._gen.typing import BinInterval


class CpcSketch(TypedDict, closed=True):
    """A CPC sketch aggregate transform."""

    cpc_sketch: Required[
        TransformField
        | tuple[TransformField]
        | tuple[A[TransformField, L["expr"]], A[float, L["lg_k"]]]
    ]
    """Compute a Compressed Probabilistic Counting (CPC) sketch for approximate distinct counting. The optional second argument is the log2 sketch size parameter (default `11`). This transform requires the DuckDB `datasketches` extension."""


class CpcUnion(TypedDict, closed=True):
    """A CPC sketch union aggregate transform."""

    cpc_union: Required[
        TransformField
        | tuple[TransformField]
        | tuple[A[TransformField, L["sketch"]], A[float, L["lg_k"]]]
    ]
    """Merge CPC sketches into a single sketch. The optional second argument is the log2 sketch size parameter (default `11`). This transform requires the DuckDB `datasketches` extension."""


class HllSketch(TypedDict, closed=True):
    """An HLL sketch aggregate transform."""

    hll_sketch: Required[
        TransformField
        | tuple[TransformField]
        | tuple[A[TransformField, L["expr"]], A[float, L["lg_k"]]]
    ]
    """Compute a HyperLogLog (HLL) sketch for approximate distinct counting. The optional second argument is the log2 number of sketch buckets (default `12`). This transform requires the DuckDB `datasketches` extension."""


class HllUnion(TypedDict, closed=True):
    """An HLL sketch union aggregate transform."""

    hll_union: Required[
        TransformField
        | tuple[TransformField]
        | tuple[A[TransformField, L["sketch"]], A[float, L["lg_k"]]]
    ]
    """Merge HyperLogLog (HLL) sketches into a single sketch. The optional second argument is the log2 number of sketch buckets (default `12`). This transform requires the DuckDB `datasketches` extension."""


class KllSketch(TypedDict, closed=True):
    """A KLL sketch aggregate transform."""

    kll_sketch: Required[
        TransformField
        | tuple[TransformField]
        | tuple[A[TransformField, L["expr"]], A[float, L["k"]]]
    ]
    """Compute a KLL sketch for approximate quantile estimation, or merge input KLL sketches. The optional second argument is the sketch size parameter (default `200`). This transform requires the DuckDB `datasketches` extension."""


class _AggregateOptions(TypedDict, total=False):
    """Aggregate transform options."""

    distinct: bool
    """Whether to apply the aggregate over distinct values only.

    This is typically used to get the number of distinct elements:

    ```json { "count": "column_name", "distinct": true } ```

    Duplicate-insensitive aggregates (e.g., `'min'`, `'max'`) ignore this option.
    """


class Bin(TypedDict, total=False, closed=True):
    """A bin transform."""

    bin: Required[TransformField | tuple[TransformField]]
    """Bin a continuous variable into discrete intervals. The bin argument specifies a data column or expression to bin. Both numerical and temporal (date/time) values are supported."""
    interval: BinInterval
    """The interval bin unit to use, typically used to indicate a date/time unit for binning temporal values, such as `hour`, `day`, or `month`. If `date`, the extent of data values is used to automatically select an interval for temporal data. The value `number` enforces normal numerical binning, even over temporal data. If unspecified, defaults to `number` for numerical data and `date` for temporal data."""
    minstep: float
    """The minimum allowed bin step size (default `0`) when performing numerical binning. For example, a setting of `1` prevents step sizes less than 1. This option is ignored when **step** is specified."""
    nice: bool
    """A flag (default `true`) requesting "nice" human-friendly end points and step sizes when performing numerical binning. When **step** is specified, this option affects the binning end points (e.g., origin) only."""
    offset: float
    """Offset for computed bins (default `0`). For example, a value of `1` will result in using the next consecutive bin boundary."""
    step: float
    """The step size to use between bins. When binning numerical values (or interval type `number`), this setting specifies the numerical step size. For data/time intervals, this indicates the number of steps of that unit, such as hours, days, or years."""
    steps: float
    """The target number of binning steps to use. To accommodate human-friendly ("nice") bin boundaries, the actual number of bins may diverge from this exact value. This option is ignored when **step** is specified."""


class Centroid(TypedDict, closed=True):
    """A centroid transform."""

    centroid: Required[TransformField | tuple[TransformField]]
    """Compute the 2D centroid of geometry-typed data. This transform requires the DuckDB `spatial` extension."""


class CentroidX(TypedDict, closed=True):
    """A centroidX transform."""

    centroid_x: Required[TransformField | tuple[TransformField]]
    """Compute the centroid x-coordinate of geometry-typed data. This transform requires the DuckDB `spatial` extension."""


class CentroidY(TypedDict, closed=True):
    """A centroidY transform."""

    centroid_y: Required[TransformField | tuple[TransformField]]
    """Compute the centroid y-coordinate of geometry-typed data. This transform requires the DuckDB `spatial` extension."""


class Column(TypedDict, closed=True):
    """A column transform."""

    column: Required[ParamRef | str | tuple[ParamRef | str]]
    """Interpret a string or param-value as a column reference."""


class CpcEstimate(TypedDict, closed=True):
    """A cpcEstimate transform."""

    cpc_estimate: Required[TransformField | tuple[TransformField]]
    """Return the estimated distinct count of a Compressed Probabilistic Counting (CPC) sketch. This transform requires the DuckDB `datasketches` extension."""


class DateDay(TypedDict, closed=True):
    """A dateDay transform."""

    date_day: Required[TransformField | str | tuple[TransformField | str]]
    """Transform a Date value to a day of the month for cyclic comparison. Year and month values are collapsed to enable comparison over days only."""


class DateMonth(TypedDict, closed=True):
    """A dateMonth transform."""

    date_month: Required[TransformField | str | tuple[TransformField | str]]
    """Transform a Date value to a month boundary for cyclic comparison. Year values are collapsed to enable comparison over months only."""


class DateMonthDay(TypedDict, closed=True):
    """A dateMonthDay transform."""

    date_month_day: Required[TransformField | str | tuple[TransformField | str]]
    """Transform a Date value to a month and day boundary for cyclic comparison. Year values are collapsed to enable comparison over months and days only."""


class GeoJSON(TypedDict, closed=True):
    """A geojson transform."""

    geojson: Required[TransformField | tuple[TransformField]]
    """Compute a GeoJSON-formatted string from geometry-typed data. This transform requires the DuckDB `spatial` extension."""


class HllEstimate(TypedDict, closed=True):
    """An hllEstimate transform."""

    hll_estimate: Required[TransformField | tuple[TransformField]]
    """Return the estimated distinct count of a HyperLogLog (HLL) sketch. This transform requires the DuckDB `datasketches` extension."""


class KllQuantile(TypedDict, closed=True):
    """A kllQuantile transform."""

    kll_quantile: Required[
        tuple[
            A[TransformField, L["sketch"]],
            A[TransformField | float, L["rank"]],
            A[bool, L["inclusive"]],
        ]
        | tuple[A[TransformField, L["sketch"]], A[TransformField | float, L["rank"]]]
    ]
    """Return the estimated quantile value of a KLL sketch at the provided normalized rank between 0 and 1. The optional third argument is a flag for inclusive (default `true`) or exclusive rank semantics. This transform requires the DuckDB `datasketches` extension."""


Nullary = TypeAliasType("Nullary", tuple[()] | None)
"""A zero argument transform signature."""


class Days(TypedDict, closed=True):
    """A date/time interval in units of days."""

    days: Required[float]
    """A date/time interval in units of days."""


Exclude = TypeAliasType("Exclude", L["CURRENT ROW", "GROUP", "NO OTHERS", "TIES"])


class Hours(TypedDict, closed=True):
    """A date/time interval in units of hours."""

    hours: Required[float]
    """A date/time interval in units of hours."""


class Microseconds(TypedDict, closed=True):
    """A date/time interval in units of microseconds."""

    microseconds: Required[float]
    """A date/time interval in units of microseconds."""


class Milliseconds(TypedDict, closed=True):
    """A date/time interval in units of milliseconds."""

    milliseconds: Required[float]
    """A date/time interval in units of milliseconds."""


class Minutes(TypedDict, closed=True):
    """A date/time interval in units of minutes."""

    minutes: Required[float]
    """A date/time interval in units of minutes."""


class Months(TypedDict, closed=True):
    """A date/time interval in units of months."""

    months: Required[float]
    """A date/time interval in units of months."""


class Seconds(TypedDict, closed=True):
    """A date/time interval in units of seconds."""

    seconds: Required[float]
    """A date/time interval in units of seconds."""


class Years(TypedDict, closed=True):
    """A date/time interval in units of years."""

    years: Required[float]
    """A date/time interval in units of years."""


ColumnTransform = TypeAliasType(
    "ColumnTransform",
    Bin
    | Centroid
    | CentroidX
    | CentroidY
    | Column
    | CpcEstimate
    | DateDay
    | DateMonth
    | DateMonthDay
    | GeoJSON
    | HllEstimate
    | KllQuantile,
)
"""A data transform that maps one column value to another."""
FrameExclude = TypeAliasType(
    "FrameExclude", Exclude | L["current row", "group", "no others", "ties"]
)
"""How `exclude` should treat the current row.

- `'CURRENT ROW'` - exclude just the current row
- `'GROUP'` - exclude the current row and all its peers (those that are tied according to the   `orderby` criteria)
- `'TIES'` - exclude all peer rows, but _not_ the current row (this makes a hole on either side)
- `'NO OTHERS'` - don't exclude anything (the default)"""
IntervalTransform = TypeAliasType(
    "IntervalTransform",
    Days | Hours | Microseconds | Milliseconds | Minutes | Months | Seconds | Years,
)
"""Date/time interval."""
FrameValue = TypeAliasType("FrameValue", IntervalTransform | float | None)


class _WindowOptions(TypedDict, total=False):
    """Window transform options."""

    exclude: FrameExclude
    """Modify the framing by excluding rows around the current row.

    This is useful when you want to compute some aggregate value of nearby rows to see how the current row compares to it.
    """
    groups: ParamRef | tuple[FrameValue, FrameValue]
    """A "groups" window frame grows to include peer groups (a set of rows that are tied according to the `orderby` criteria).

    The frame expression should evaluate to a two-element array indicating the number of preceding or following peer groups.

    A zero value (`0`) indicates the current row's peer group.

    A `null` indicates either unbounded preceding row (for the first array entry) or unbounded following rows (for the second array entry).
    """
    order_by: Sequence[TransformField] | TransformField
    """Column(s) or expression(s) to order rows within each partition.

    `orderby` corresponds to the _window ordering_:

    ```json { "avg": "Close", "orderby": "Date" } ```

    ```sql SELECT avg("Close") OVER (ORDER BY "Date") FROM tbl; ```

    If unspecified, the results of the following are not well-defined:

    - [General-purpose window functions][1] (e.g. `'row_number'`, `'rank'`, `'first_value'`)
    - Order-sensitive aggregates (`'first'`, `'last'`)
    - The order of [framing][2] (`rows`, `range`, `groups` and `exclude`)

    [1]: https://duckdb.org/docs/2.0/sql/functions/window_functions#general-purpose-window-functions

    [2]: https://duckdb.org/docs/2.0/sql/functions/window_functions#framing
    """
    partition_by: Sequence[TransformField] | TransformField
    """Column(s) or expression(s) to group by.

    If unspecified, the entire relation is treated as a single partition.
    """
    range: ParamRef | tuple[FrameValue, FrameValue]
    """A "range" window grows to include peer rows (those that are tied according to the `orderby` criteria).

    The frame expression should evaluate to a two-element array indicating the number of preceding or following rows.

    A zero value (`0`) indicates the current row.

    A `null` indicates either unbounded preceding row (for the first array entry) or unbounded following rows (for the second array entry).
    """
    rows: ParamRef | tuple[FrameValue, FrameValue]
    """A "rows" window frame is insensitive to peer rows (those that are tied according to the `orderby` criteria).

    The frame expression should evaluate to a two-element array indicating the number of preceding or following rows.

    A zero value (`0`) indicates the current row.

    A `null` indicates either unbounded preceding row (for the first array entry) or unbounded following rows (for the second array entry).
    """


class Argmax(_AggregateOptions, _WindowOptions, closed=True):
    """An argmax aggregate transform."""

    argmax: Required[tuple[TransformField, TransformField]]
    """Find a value of the first column that maximizes the second column."""


class Argmin(_AggregateOptions, _WindowOptions, closed=True):
    """An argmin aggregate transform."""

    argmin: Required[tuple[TransformField, TransformField]]
    """Find a value of the first column that minimizes the second column."""


class Avg(_AggregateOptions, _WindowOptions, closed=True):
    """An avg (average, or mean) aggregate transform."""

    avg: Required[TransformField | tuple[TransformField]]
    """Compute the average (mean) value of the given column."""


class Count(_AggregateOptions, _WindowOptions, closed=True):
    """A count aggregate transform."""

    count: Required[Nullary | TransformField | tuple[TransformField]]
    """Compute the count of records in an aggregation group."""


class CumeDist(_WindowOptions, closed=True):
    """A cume_dist window transform."""

    cume_dist: Required[Nullary]
    """Compute the cumulative distribution value over an ordered window partition. Equals the number of partition rows preceding or peer with the current row, divided by the total number of partition rows."""


class DenseRank(_WindowOptions, closed=True):
    """A dense_rank window transform."""

    dense_rank: Required[Nullary]
    """Compute the dense row rank (no gaps) over an ordered window partition. Sorting ties do not result in gaps in the rank numbers ([1, 1, 2, ...])."""


class First(_AggregateOptions, _WindowOptions, closed=True):
    """A first aggregate transform."""

    first: Required[TransformField | tuple[TransformField]]
    """Return the first column value found in an aggregation group."""


class FirstValue(_WindowOptions, closed=True):
    """A first_value window transform."""

    first_value: Required[TransformField | tuple[TransformField]]
    """Get the first value of the given column in the current window frame."""


class Lag(_WindowOptions, closed=True):
    """A lag window transform."""

    lag: Required[ArgLagLead]
    """Compute lagging values in a column. Returns the value at the row that is `offset` (second argument, default `1`) rows before the current row within the window frame. If there is no such row, instead return `default` (third argument, default `null`). Both offset and default are evaluated with respect to the current row."""


class Last(_AggregateOptions, _WindowOptions, closed=True):
    """A last aggregate transform."""

    last: Required[TransformField | tuple[TransformField]]
    """Return the last column value found in an aggregation group."""


class LastValue(_WindowOptions, closed=True):
    """A last_value window transform."""

    last_value: Required[TransformField | tuple[TransformField]]
    """Get the last value of the given column in the current window frame."""


class Lead(_WindowOptions, closed=True):
    """A lead window transform."""

    lead: Required[ArgLagLead]
    """Compute leading values in a column. Returns the value at the row that is `offset` (second argument, default `1`) rows after the current row within the window frame. If there is no such row, instead return `default` (third argument, default `null`). Both offset and default are evaluated with respect to the current row."""


class Max(_AggregateOptions, _WindowOptions, closed=True):
    """A max aggregate transform."""

    max: Required[TransformField | tuple[TransformField]]
    """Compute the maximum value of the given column."""


class Median(_AggregateOptions, _WindowOptions, closed=True):
    """A median aggregate transform."""

    median: Required[TransformField | tuple[TransformField]]
    """Compute the median value of the given column."""


class Min(_AggregateOptions, _WindowOptions, closed=True):
    """A min aggregate transform."""

    min: Required[TransformField | tuple[TransformField]]
    """Compute the minimum value of the given column."""


class Mode(_AggregateOptions, _WindowOptions, closed=True):
    """A mode aggregate transform."""

    mode: Required[TransformField | tuple[TransformField]]
    """Compute the mode value of the given column."""


class NTile(_WindowOptions, closed=True):
    """An ntile window transform."""

    ntile: Required[TransformField | tuple[TransformField]]
    """Compute an n-tile integer ranging from 1 to the provided argument (num_buckets), dividing the partition as equally as possible."""


class NthValue(_WindowOptions, closed=True):
    """An nth_value window transform."""

    nth_value: Required[tuple[A[TransformField, L["expr"]], A[TransformField | float, L["nth"]]]]
    """Get the nth value of the given column in the current window frame, counting from one. The second argument is the offset for the nth row."""


class PercentRank(_WindowOptions, closed=True):
    """A percent_rank window transform."""

    percent_rank: Required[Nullary]
    """Compute the percentage rank over an ordered window partition."""


class Product(_AggregateOptions, _WindowOptions, closed=True):
    """A product aggregate transform."""

    product: Required[TransformField | tuple[TransformField]]
    """Compute the product of the given column."""


class Quantile(_AggregateOptions, _WindowOptions, closed=True):
    """A quantile aggregate transform."""

    quantile: Required[tuple[A[TransformField, L["expr"]], A[TransformField | float, L["p"]]]]
    """Compute the quantile value of the given column at the provided probability threshold. For example, 0.5 is the median."""


class Rank(_WindowOptions, closed=True):
    """A rank window transform."""

    rank: Required[Nullary]
    """Compute the row rank over an ordered window partition. Sorting ties result in gaps in the rank numbers ([1, 1, 3, ...])."""


class RowNumber(_WindowOptions, closed=True):
    """A row_number window transform."""

    row_number: Required[Nullary]
    """Compute the 1-based row number over an ordered window partition."""


class Stddev(_AggregateOptions, _WindowOptions, closed=True):
    """A sample standard deviation aggregate transform."""

    stddev: Required[TransformField | tuple[TransformField]]
    """Compute the sum of the given column."""


class StddevPop(_AggregateOptions, _WindowOptions, closed=True):
    """A population standard deviation aggregate transform."""

    stddev_pop: Required[TransformField | tuple[TransformField]]
    """Compute the sum of the given column."""


class Sum(_AggregateOptions, _WindowOptions, closed=True):
    """A sum aggregate transform."""

    sum: Required[TransformField | tuple[TransformField]]
    """Compute the sum of the given column."""


class VarPop(_AggregateOptions, _WindowOptions, closed=True):
    """A population variance aggregate transform."""

    var_pop: Required[TransformField | tuple[TransformField]]
    """Compute the population variance of the given column."""


class Variance(_AggregateOptions, _WindowOptions, closed=True):
    """A sample variance aggregate transform."""

    variance: Required[TransformField | tuple[TransformField]]
    """Compute the sample variance of the given column."""


WindowTransform = TypeAliasType(
    "WindowTransform",
    CumeDist
    | DenseRank
    | FirstValue
    | Lag
    | LastValue
    | Lead
    | NTile
    | NthValue
    | PercentRank
    | Rank
    | RowNumber,
)
"""A window transform that operates over a sorted domain."""
AggregateTransform = TypeAliasType(
    "AggregateTransform",
    Argmax
    | Argmin
    | Avg
    | Count
    | CpcSketch
    | CpcUnion
    | First
    | HllSketch
    | HllUnion
    | KllSketch
    | Last
    | Max
    | Median
    | Min
    | Mode
    | Product
    | Quantile
    | Stddev
    | StddevPop
    | Sum
    | VarPop
    | Variance,
)
"""An aggregate transform that combines multiple values."""
Transform = TypeAliasType("Transform", AggregateTransform | ColumnTransform | WindowTransform)
"""A data transform."""


__all__ = (
    "AggregateTransform",
    "Argmax",
    "Argmin",
    "Avg",
    "Bin",
    "Centroid",
    "CentroidX",
    "CentroidY",
    "Column",
    "ColumnTransform",
    "Count",
    "CpcEstimate",
    "CpcSketch",
    "CpcUnion",
    "CumeDist",
    "DateDay",
    "DateMonth",
    "DateMonthDay",
    "Days",
    "DenseRank",
    "Exclude",
    "First",
    "FirstValue",
    "FrameExclude",
    "FrameValue",
    "GeoJSON",
    "HllEstimate",
    "HllSketch",
    "HllUnion",
    "Hours",
    "IntervalTransform",
    "KllQuantile",
    "KllSketch",
    "Lag",
    "Last",
    "LastValue",
    "Lead",
    "Max",
    "Median",
    "Microseconds",
    "Milliseconds",
    "Min",
    "Minutes",
    "Mode",
    "Months",
    "NTile",
    "NthValue",
    "Nullary",
    "PercentRank",
    "Product",
    "Quantile",
    "Rank",
    "RowNumber",
    "Seconds",
    "Stddev",
    "StddevPop",
    "Sum",
    "Transform",
    "VarPop",
    "Variance",
    "WindowTransform",
    "Years",
)
