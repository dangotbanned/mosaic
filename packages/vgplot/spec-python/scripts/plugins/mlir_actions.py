from __future__ import annotations

import typing as t
from itertools import chain

from tools.common import ensure_type
from tools.ir import mlir
from tools.ir.mlir import Definition, nodes
from tools.ir.mlir.nodes import Union
from tools.models.base import Lit

if t.TYPE_CHECKING:
    from collections.abc import Iterator


@mlir.actions_plugin
def fix_color_scheme(action: mlir.Plugin, roots: mlir.RootsMut) -> Iterator[mlir.Root]:
    """Remove `Record<never, never>` artifact and add lowercase versions of colors."""
    for root in roots:
        if action.matcher.matches_root(root):
            name, defn = next(iter(action.matcher.matching_definitions(root)))
            inner = ensure_type(defn.inner, Union, name=name)
            lit = _steal_color_scheme_case(inner, root)
            lit_lower = (Lit(m.lower()) for m in lit.members if isinstance(m, str))
            lit_both = lit.__replace__(members=tuple(chain(lit.members, lit_lower)), doc=inner.doc)
            root.definitions[name] = Definition.from_mlir(lit_both)
        yield root


def _steal_color_scheme_case(inner: Union, root: mlir.Root) -> nodes.Literal:
    """Patch for unintended consequence of exposing `ColorSchemeCase`."""
    if len(inner.members) != 2:
        msg = f"Expected 'ColorScheme' to be a union with 2 members, got: {len(inner.members)}\n{inner.members}"
        raise TypeError(msg)
    ref = next(m for m in inner.members if isinstance(m, nodes.Reference))
    defn = root.pop(ref.ref)
    return ensure_type(defn.inner, nodes.Literal, name="ColorSchemeCase")
