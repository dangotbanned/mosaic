from __future__ import annotations

import functools
import typing as t

from tools import ds
from tools.dispatch import just_dispatch
from tools.ident import py_identifier, py_identifier_snake
from tools.ir.mlir import MLIR, Definition as mlir_Definition, nodes as mlir
from tools.ir.pyir import definition as d, expr, qualifier as q, special, value
from tools.ir.pyir.base import ExtRef, Ref
from tools.ir.pyir.field import Field

if t.TYPE_CHECKING:
    from collections.abc import Iterator, Mapping

    from tools.common import PyIdentifier, PyIdentifierSnake
    from tools.ir import pyir
    from tools.ir.pyir.base import Expr
    from tools.models.base import DefName


_MLIR_TO_EXPR_NO_ATTR: t.Final[Mapping[type[MLIR], expr.DynExpr | expr.Any | expr.PyNone]] = {
    mlir.PyBool: expr.BOOL,
    mlir.PyInt: expr.INT,
    mlir.PyFloat: expr.FLOAT,
    mlir.Unknown: expr.ANY,
    mlir.PyStr: expr.STR,
    mlir.Any: expr.ANY,
    mlir.EmptyTuple: expr.EMPTY_TUPLE,
    mlir.PyNone: expr.PyNone(),
}
_PY_LITERAL: t.Final[Mapping[mlir.LiteralMember, expr.LiteralMember]] = {
    mlir.PyNone(): expr.PyNone(),
    mlir.PyFalse(): value.PyFalse(),
    mlir.PyTrue(): value.PyTrue(),
}


def patch_type_alias_type[R: dict[type[t.Any], t.Any]](reg: R, /) -> R:
    reg.pop(mlir.PyStr)
    return reg


def patch_named_tuple[R: dict[type[t.Any], t.Any]](reg: R, /) -> R:
    reg.pop(mlir.NamedTuple)
    return reg


def from_def(obj: mlir_Definition[MLIR], name: DefName) -> pyir.Definition:
    """Convert an `mlir.Definition` into a `pyir.Definition`."""
    return _from_def(obj.inner, py_identifier(name))


@just_dispatch
def into_expr(obj: MLIR) -> Expr:
    """Try to convert an `mlir.MLIR` into a `pyir.Expr`."""
    if e := _MLIR_TO_EXPR_NO_ATTR.get(obj.__class__):
        return e
    msg = f"{type(obj).__name__} could not be converted into a `pyir.Expr`, got:\n{obj!r}"
    raise NotImplementedError(msg)


# NOTE: SAFETY: Cache size bounds
# - Worst case: bound by the number of definitions in all modules (228)
# - Reality   : `CacheInfo(hits=1584, misses=181, maxsize=None, currsize=181)`
@into_expr.register(mlir.Reference)
@functools.cache
def _ref(obj: mlir.Reference) -> Ref:
    return Ref(ref=py_identifier(obj.ref))


# NOTE: SAFETY: Cache size bounds
# - Worst case: bound by the number of definitions in all modules (228)
# - Reality   : `CacheInfo(hits=3789, misses=44, maxsize=None, currsize=44)`
@into_expr.register(mlir.ExtReference)
@functools.cache
def _ext_ref(obj: mlir.ExtReference) -> ExtRef:
    return ExtRef(ext=py_identifier_snake(obj.ext), ref=py_identifier(obj.ref))


if t.TYPE_CHECKING:
    # NOTE: Less painful than figuring out overloads for `into_expr`
    def _from_ref(obj: mlir.Reference | mlir.ExtReference) -> Ref | ExtRef: ...
else:
    _from_ref = into_expr


@into_expr.register(mlir.Literal)
def _(obj: mlir.Literal) -> expr.Literal:
    members = tuple(
        member if isinstance(member, str) else _PY_LITERAL[member] for member in obj.members
    )
    return expr.Literal(members=members)


@into_expr.register(mlir.Mapping)
def _(obj: mlir.Mapping) -> expr.Mapping:
    return expr.Mapping(expr=into_expr(obj.type))


@into_expr.register(mlir.Sequence)
def _(obj: mlir.Sequence) -> expr.Sequence:
    return expr.Sequence(expr=into_expr(obj.type))


@into_expr.register(mlir.HomogeneousTuple)
def _(obj: mlir.HomogeneousTuple) -> expr.HomogeneousTuple:
    return expr.HomogeneousTuple(expr=into_expr(obj.type), length=obj.length)


@into_expr.register(mlir.VariantHomogeneousTuple)
def _(obj: mlir.VariantHomogeneousTuple) -> expr.Union:
    elements = into_expr(obj.type)
    return expr.Union(
        members=tuple(expr.HomogeneousTuple(expr=elements, length=length) for length in obj.lengths)
    )


@into_expr.register(mlir.Union)
def _(obj: mlir.Union) -> expr.Union:
    return expr.Union(members=tuple(into_expr(member) for member in obj.members))


@into_expr.register(mlir.NamedTuple)
def _named_tuple_expr(obj: mlir.NamedTuple) -> expr.NamedTuple:
    fields = tuple(expr.Annotated.field(name, into_expr(tp)) for name, tp in obj.fields)
    return expr.NamedTuple(fields=fields)


@just_dispatch
def _from_def(obj: MLIR, name: PyIdentifier) -> pyir.Definition:
    msg = f"{name!r}: {type(obj).__name__} could not be converted into a PyIR definition, got:\n{obj!r}"
    raise NotImplementedError(msg)


@_from_def.register(*into_expr.registry)
def _expr_alias(obj: mlir.MLIR, name: PyIdentifier) -> d.TypeAlias[Expr]:
    return d.TypeAlias(name=name, expr=into_expr(obj), doc=obj.doc)


@_from_def.register(mlir.NamedTuple)
def _(obj: mlir.NamedTuple, name: PyIdentifier) -> d.NamedTuple:
    fields = tuple(
        Field(name=py_identifier_snake(name), expr=into_expr(tp)) for name, tp in obj.fields
    )
    return d.NamedTuple(name=name, fields=fields, doc=obj.doc)


@_from_def.register(mlir.PyStr)
def _(obj: mlir.PyStr, name: PyIdentifier) -> d.NewTypeStr:
    return d.NewTypeStr(name=name, doc=obj.doc)


@_from_def.register(
    mlir.PyFalse,
    mlir.PyTrue,
    mlir.EmptyTuple,
    mlir.PyNone,
    mlir.Reference,
    mlir.ExtReference,
    mlir.Field,
)
def _(obj: mlir.MLIR, name: PyIdentifier) -> t.Never:
    msg = f"{name!r}: {type(obj).__name__} is not supported as a PyIR definition, got:\n{obj!r}"
    raise NotImplementedError(msg)


def _td_fields(
    obj: mlir.OpenDict | mlir.ClosedDict | mlir.ExtraDict,
) -> Iterator[tuple[PyIdentifierSnake, Field]]:
    for name, f in obj.iter_fields_items():
        snake = py_identifier_snake(name)
        expr = q.Required(expr=into_expr(f.type)) if f.required else into_expr(f.type)
        yield (snake, Field(name=snake, expr=expr, doc=f.doc))


def _td_bases(
    obj: mlir.OpenDict | mlir.ClosedDict | mlir.ExtraDict,
) -> Iterator[Ref | ExtRef | special.TypedDict]:
    if bases := obj.bases:
        for base in bases:
            yield _from_ref(base)
    else:
        yield special.TYPED_DICT


@_from_def.register(mlir.OpenDict, mlir.ClosedDict)
def _(obj: mlir.OpenDict | mlir.ClosedDict, name: PyIdentifier) -> d.OpenDict | d.ClosedDict:
    tp_pyir = d.ClosedDict if obj.__class__ is mlir.ClosedDict else d.OpenDict
    return tp_pyir(
        name=name,
        fields=ds.frozenmap(_td_fields(obj)),
        # TODO @dangotbanned: review if this concept is still needed
        # The hierarchy is not being synthesized, it is provided directly.
        bases=tuple(_td_bases(obj)),  # ty: ignore[invalid-argument-type]
        doc=obj.doc,
    )


@_from_def.register(mlir.ExtraDict)
def _(obj: mlir.ExtraDict, name: PyIdentifier) -> d.ExtraDict:
    return d.ExtraDict(
        name=name,
        fields=ds.frozenmap(_td_fields(obj)),
        extra_items=into_expr(obj.extra_items),
        bases=tuple(_td_bases(obj)),  # ty: ignore[invalid-argument-type]
        doc=obj.doc,
    )
