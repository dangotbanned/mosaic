from __future__ import annotations

import typing as t
from typing import Literal as L

type MLIRType = L[
    "ClosedDict",
    "EmptyTuple",
    "ExtReference",
    "ExtraDict",
    "Field",
    "HomogeneousTuple",
    "Literal",
    "Mapping",
    "NamedTuple",
    "OpenDict",
    "PyBool",
    "PyFloat",
    "PyInt",
    "PyNone",
    "PyStr",
    "Reference",
    "Sequence",
    "Union",
    "Unknown",
    "VariantHomogeneousTuple",
]
type UnwrapPolicy = L["longest", "shortest", "inner", "outer"]
type Depth = L[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
type IterOver = L["definitions", "children", "descendants"]
"""The kind of traversal to perform.

- *"definitions"*: Visit top-level definitions only.
- *"children"*: Visit the children of top-level definitions.
- *"descendants"*: Visit top-level definitions, then their children, recursively.
"""
type ActionKind = L["as-defs", "as-defs-field", "rename-fields", "new-tree"]

MLIR_TYPES: t.Final[frozenset[MLIRType]] = frozenset(t.get_args(MLIRType.__value__))
ACTION_KIND: t.Final[tuple[ActionKind, ...]] = t.get_args(ActionKind.__value__)
OPEN_DICT_BASE_PATTERN: t.Final = r"^([a-zA-Z_]+[a-zA-Z_0-9]*?)?\{name\}([a-zA-Z_0-9]*)?$"
"""Regex pattern for `OpenDict.format`."""
