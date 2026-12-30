# NOTE: DO NOT EDIT MANUALLY.
# Regenerate with: pnpm generate
from __future__ import annotations

from typing import Annotated as A, Literal as L

from mosaic_spec._gen.expression import SQLExpression
from mosaic_spec._gen.params import ParamRef
from mosaic_spec._gen.transform import Transform
from mosaic_spec._typing_compat import TypeAliasType

TransformField = TypeAliasType("TransformField", ParamRef | SQLExpression | Transform | str)
"""A field argument to a data transform."""
ArgLagLead = TypeAliasType(
    "ArgLagLead",
    TransformField
    | tuple[
        A[TransformField, L["expr"]],
        A[TransformField | float, L["offset"]],
        A[TransformField | bool | float | str | None, L["default_value"]],
    ],
)


__all__ = ("ArgLagLead", "TransformField")
