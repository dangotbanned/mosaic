import collections.abc as cabc
from typing import Literal as L, final

from msgspec import field

from tools.config import scopes
from tools.config.typing import IterOver
from tools.ident import kebab_case
from tools.models.base import DefName, FrozenStruct, IdName


class _Base[Over: IterOver](
    FrozenStruct,
    frozen=True,
    kw_only=True,
    tag=kebab_case,
    tag_field="action",
    forbid_unknown_fields=True,
):
    """Combines a search space (`scope`) and what to do with it (`action`, ...)."""

    scope: scopes._BaseScopes[Over]


@final
class AsDefs(_Base[L["children"]], frozen=True, kw_only=True, forbid_unknown_fields=True):
    """Lift one or more anonymous types, within a union, into new definitions."""

    scope: scopes.Children = field(default_factory=scopes.Children)


@final
class AsDefsField(_Base[L["children"]], frozen=True, kw_only=True, forbid_unknown_fields=True):
    """Lift unrepresentable anonymous types from field(s) into definitions.

    Target fields can be selected via `scope.include.child.field_names`.
    """

    scope: scopes.Children = field(default_factory=scopes.Children)


@final
class NewTree(
    _Base[L["definitions", "descendants"]], frozen=True, kw_only=True, forbid_unknown_fields=True
):
    """Derive a new `Root` from another, taking ownership of related definitions.

    This action could be considered taking a cutting from a tree and "re-planting" it.

    ## Notes
    - differs by not requiring 1 `root_name: DefName`, since multiple definitions can match
    - creates a new `mlir.Root` per-action
    """

    scope: scopes.DefsDescendants = field(default_factory=scopes.DefsDescendants)
    id: IdName
    """The name of the new `Root`."""

    into_ext_ref: cabc.Mapping[DefName, IdName] = field(default_factory=dict)
    """If this operation would leave "dangling" references, resolve them using this mapping.

    This option should be reserved for *acknowledging* cyclic definitions.
    """


@final
class RenameFields(_Base[L["definitions"]], frozen=True, kw_only=True, forbid_unknown_fields=True):
    """Rename fields that match a name provided in `overrides`."""

    scope: scopes.Defs = field(default_factory=scopes.Defs)
    overrides: cabc.Mapping[str, str]
    """A mapping from old name to new name."""


type Action = AsDefs | AsDefsField | NewTree | RenameFields
