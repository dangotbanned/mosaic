# NOTE: DO NOT EDIT MANUALLY.
# Regenerate with: pnpm generate
from __future__ import annotations

from typing import TYPE_CHECKING

from mosaic_spec._typing_compat import Required, TypedDict

if TYPE_CHECKING:
    from collections.abc import Sequence

    from mosaic_spec._gen.mosaic import Component


class HConcat(TypedDict, closed=True):
    """An hconcat component."""

    hconcat: Required[Sequence[Component]]
    """Horizontally concatenate components in a row layout."""


class HSpace(TypedDict, closed=True):
    """An hspace component."""

    hspace: Required[float | str]
    """Horizontal space to place between components. Number values indicate screen pixels. String values may use CSS units (em, pt, px, etc)."""


class VConcat(TypedDict, closed=True):
    """A vconcat component."""

    vconcat: Required[Sequence[Component]]
    """Vertically concatenate components in a column layout."""


class VSpace(TypedDict, closed=True):
    """A vspace component."""

    vspace: Required[float | str]
    """Vertical space to place between components. Number values indicate screen pixels. String values may use CSS units (em, pt, px, etc)."""


__all__ = ("HConcat", "HSpace", "VConcat", "VSpace")
