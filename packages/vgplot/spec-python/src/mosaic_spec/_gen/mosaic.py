# NOTE: DO NOT EDIT MANUALLY.
# Regenerate with: pnpm generate
from __future__ import annotations

from typing import TYPE_CHECKING, Any

from mosaic_spec._gen.inputs import Menu, Search, Slider, Table
from mosaic_spec._gen.layout import HConcat, HSpace, VConcat, VSpace
from mosaic_spec._gen.marks import PlotMark
from mosaic_spec._gen.plot import Plot, PlotAttributes
from mosaic_spec._gen.plot_legend import Legend
from mosaic_spec._typing_compat import TypeAliasType, TypedDict

if TYPE_CHECKING:
    from collections.abc import Sequence

    from mosaic_spec._gen.data import Data
    from mosaic_spec._gen.params import Params

SpecComponent = TypeAliasType(
    "SpecComponent",
    HConcat | HSpace | Legend | Menu | Plot | Search | Slider | Table | VConcat | VSpace,
)
"""A specification component such as a plot, input widget, or layout."""


class Config(TypedDict, total=False, extra_items=Any):
    """Configuration options."""

    extensions: Sequence[str] | str


class Meta(TypedDict, total=False, extra_items=Any):
    """Specification metadata."""

    credit: str
    """Credits or other acknowledgements."""
    description: str
    """A description of the specification content."""
    title: str
    """The specification title."""


Component = TypeAliasType("Component", PlotMark | SpecComponent)
"""A plot component such as a plot, mark, input widget, or layout."""


class SpecHead(TypedDict, total=False, closed=True):
    """Top-level specification properties."""

    config: Config
    """Configuration options."""
    data: Data
    """Dataset definitions."""
    meta: Meta
    """Specification metadata."""
    params: Params
    """Param and Selection definitions."""
    plot_defaults: PlotAttributes
    """A default set of attributes to apply to all plot components."""
    schema: str
    """A [JSON schema](http://json-schema.org/) URL for this specification, such as https://uwdata.github.io/mosaic/schema/latest.json. This property enables validation and autocomplete in editors with JSON schema support."""


__all__ = ("Component", "Config", "Meta", "SpecComponent", "SpecHead")
