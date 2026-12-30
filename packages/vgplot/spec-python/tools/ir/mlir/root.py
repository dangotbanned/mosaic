from __future__ import annotations

from itertools import chain
from typing import TYPE_CHECKING, final

from tools.common import ensure_type
from tools.ir.mlir import convert
from tools.ir.mlir.definition import Definition
from tools.ir.mlir.nodes import MLIR, ClosedDict, ExtReference, is_dict
from tools.models import base

if TYPE_CHECKING:
    from tools import config as cfg
    from tools.ir import json_wrapper as jw
    from tools.models.base import DefName


@final
class Root(base.RootId[Definition[MLIR]], kw_only=True):
    @classmethod
    def from_json_wrapper(cls, source: jw.Root, config: cfg.ToMLIR, /) -> Root:
        source.ref_unwrap(config.ref_unwrap, config.ref_unwrap_default)
        definitions = {
            name: Definition.from_mlir(convert.from_json(schema, name))
            for name, schema in source.def_items()
        }
        return Root(id=source.id, definitions=open_bases(definitions))

    def replace(self, name: DefName, node: MLIR, /) -> None:
        """Replace an existing definition with an updated version.

        *Unconditionally* recomputes reference information based on the new version.
        """
        self.definitions[name] = Definition.from_mlir(node)


def open_bases(definitions: dict[DefName, Definition[MLIR]]) -> dict[DefName, Definition[MLIR]]:
    bases_refs = chain.from_iterable(
        refs
        for defn in definitions.values()
        if defn.refs and is_dict(defn.inner) and (refs := defn.inner.bases)
    )
    for ref in frozenset(bases_refs):
        if isinstance(ref, ExtReference):
            msg = f"TODO @dangotbanned: this implementation is too simplified to work with external references, got:\n{ref!r}"
            raise NotImplementedError(msg)
        name = ref.ref
        definitions[name] = Definition.from_mlir(
            ensure_type(definitions[name].inner, ClosedDict, name=name).to_open()
        )
    return definitions
