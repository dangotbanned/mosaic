# ruff: file-ignore[missing-required-import,typing-only-first-party-import, typing-only-standard-library-import]
import collections.abc as cabc
from typing import TYPE_CHECKING, Annotated as A, Any, Final, Literal as L, Self, TypeIs, final

import msgspec

from tools.common import POUND_DEFS
from tools.ir.json_wrapper.inner import Schema
from tools.models import base
from tools.models.base import DefName, Lit
from tools.serde import convert_json

if TYPE_CHECKING:
    from collections.abc import Iterator


_EMPTY_SCHEMA = Schema()
type Scalar = L["boolean", "integer", "number", "string", "null"]
"""Primitive Json schema types, excluding `"array"` and `"object"`."""

_SCALAR_NAMES: Final = frozenset(("boolean", "integer", "number", "string", "null"))


type LitBool = bool
"""A schema-static literal boolean."""

type camelCase = A[str, L["camelCase"]]  # ruff: ignore[mixed-case-variable-in-global-scope, snake-case-type-alias]


class _Tagged(base.Struct, tag=True, tag_field="tag"): ...


# NOTE: Use `schema` last in the constructor and it will show last in the repr
class JsonWrapper(_Tagged, kw_only=True):
    schema: Schema

    @property
    def description(self) -> str:
        return self.schema.description

    @description.setter
    def description(self, value: str) -> None:
        self.schema.description = value

    @classmethod
    def from_schema(cls, schema: Schema) -> Self:
        """Wrap a json schema, making this layer a tagged union."""
        msg = f"{cls.from_schema.__qualname__}() is not yet implemented"
        raise NotImplementedError(msg)

    def iter_refs(self) -> Iterator[Reference]:
        """Yield all references owned by the current node.

        - If the node is a reference, it will yield itself.
        - References are not resolved.
        """
        yield from ()


@final
class Reference(JsonWrapper):
    """`$ref`."""

    ref: str

    @classmethod
    def from_schema(cls, schema: Schema) -> Reference:
        return Reference(ref=schema.ref, schema=schema)

    @classmethod
    def from_name(cls, name: str) -> Reference:
        ref = f"{POUND_DEFS}{name}"
        return Reference(ref=ref, schema=Schema(ref=ref))

    def iter_refs(self) -> Iterator[Reference]:
        yield self

    @property
    def def_name(self) -> DefName:
        """Return the name that this reference points to."""
        return self.ref.removeprefix(POUND_DEFS)


@final
class Const(JsonWrapper):
    """`Literal[<one>]`."""

    value: Lit | LitBool

    @classmethod
    def from_schema(cls, schema: Schema) -> Const:
        if not isinstance(schema.const, (str, bool)):
            raise _temporary_bad_static_error(schema.type, cls)
        return Const(value=schema.const, schema=schema)

    def iter_values(self) -> Iterator[Lit | LitBool]:
        yield self.value


@final
class Enum(JsonWrapper):
    """`Literal[...]`."""

    values: cabc.Sequence[Lit | LitBool | None]

    @classmethod
    def from_schema(cls, schema: Schema) -> Enum:
        return Enum(values=schema.enum, schema=schema)

    def iter_values(self) -> Iterator[Lit | LitBool | None]:
        yield from self.values


@final
class Primitive(JsonWrapper):
    """`"type": ~("array" | "object")`."""

    type: Scalar

    @classmethod
    def from_schema(cls, schema: Schema) -> Primitive:
        if not _is_scalar(schema.type):
            raise _temporary_bad_static_error(schema.type, cls)
        return Primitive(type=schema.type, schema=schema)


@final
class PrimitiveUnion(JsonWrapper):
    """`"type": ["null", "string", "number", "boolean"]`.

    Will be lowered into a union later.
    """

    types: cabc.Sequence[Scalar]

    @classmethod
    def from_schema(cls, schema: Schema) -> PrimitiveUnion:
        types = schema.type
        if isinstance(types, (str, type(None))):
            raise _temporary_bad_static_error(types, cls)
        if _is_scalar_subset(types):
            return PrimitiveUnion(types=types, schema=schema)
        msg = f"Unexpected primitive union type: {types!r}, in {schema!r}"
        raise TypeError(msg)


@final
class Unknown(JsonWrapper):
    """A schema that does not define validation constraints.

    ## Examples

    The elements in the array allow `Any`:
    ```py
    {"type": "array", "items": {}, "description": "An array of inline data values to visualize."}
    ```

    The object has `extra_items=Any`, in addition to the defined properties.
    ```py
    {
        "type": "object",
        "properties": {...},
        "additionalProperties": True,
        "description": "Configuration options.",
    }
    ```
    """

    schema: Schema = msgspec.field(default_factory=Schema)

    @classmethod
    def from_schema(cls, schema: Schema) -> Unknown:
        if schema == _EMPTY_SCHEMA:
            return Unknown()
        # quite a hassle to remove defaults, leaving just description
        raw = convert_json(schema, dict[str, Any])
        if raw.keys() == {"description"}:
            return Unknown(schema=schema)
        msg = f"Unexpected schema pattern found: {schema!r}\n{raw!r}"
        raise NotImplementedError(msg)


# NOTE: `tuple[()]`, not `Sequence[Any]`
@final
class EmptySequence(JsonWrapper):
    """`{"maxItems": 0, "minItems": 0, "type": "array"}`."""

    @classmethod
    def from_schema(cls, schema: Schema) -> EmptySequence:
        return EmptySequence(schema=schema)


@final
class NamedSequence(JsonWrapper):
    """Like a `NamedTuple`, but will used `Annotated` on a regular tuple instead."""

    fields: dict[camelCase, JsonWrapper]

    @classmethod
    def from_schema(cls, schema: Schema) -> NamedSequence:
        items = schema.items
        if isinstance(items, (Schema, bool)):
            raise _temporary_bad_static_error(items, cls)
        return NamedSequence(fields={el.title: _from_schema(el) for el in items}, schema=schema)

    def iter_refs(self) -> Iterator[Reference]:
        for field_type in self.fields.values():
            yield from field_type.iter_refs()


@final
class Sequence(JsonWrapper):
    """`"type": "array"`."""

    items: JsonWrapper
    min: int = 0
    max: int | None = None

    @classmethod
    def from_schema(cls, schema: Schema) -> Sequence:
        items = schema.items
        if not isinstance(items, Schema):
            raise _temporary_bad_static_error(items, cls)
        return Sequence(
            items=_from_schema(items), min=schema.min_items, max=schema.max_items, schema=schema
        )

    def iter_refs(self) -> Iterator[Reference]:
        yield from self.items.iter_refs()


type Closed = L["closed"]
"""Until msgspec gets literal bool support"""


@final
class Object(JsonWrapper):
    """`"type": "object"` AKA a class."""

    fields: dict[camelCase, JsonWrapper]
    required: cabc.Sequence[camelCase]
    closed: Closed | None
    extra_items: JsonWrapper | None
    bases: tuple[Reference, ...]

    @classmethod
    def from_schema(cls, schema: Schema) -> Object:
        additional = schema.additional_properties
        closed = None
        extra_items = None
        if additional is False:
            closed = "closed"
        elif additional is not True:
            extra_items = _from_schema(convert_json(additional, Schema))
        else:
            extra_items = Unknown()
        return Object(
            fields={k: _from_schema(v) for k, v in schema.properties.items()},
            required=schema.required,
            closed=closed,
            extra_items=extra_items,
            bases=tuple(Reference.from_name(name) for name in schema.x_base_names),
            schema=schema,
        )

    def iter_refs(self) -> Iterator[Reference]:
        for field_type in self.fields.values():
            yield from field_type.iter_refs()
        if self.extra_items:
            yield from self.extra_items.iter_refs()
        yield from self.bases


@final
class Union(JsonWrapper):
    """`anyOf`."""

    members: cabc.Sequence[JsonWrapper]

    @classmethod
    def from_schema(cls, schema: Schema) -> Union:
        return Union(members=[_from_schema(m) for m in schema.any_of], schema=schema)

    def iter_refs(self) -> Iterator[Reference]:
        for member in self.members:
            yield from member.iter_refs()


def _from_schema(schema: Schema) -> JsonWrapper:
    if schema.ref:
        tp = Reference
    elif schema.any_of:
        tp = Union
    elif schema.enum:
        tp = Enum
    elif schema.const:
        tp = Const
    elif schema_type := schema.type:
        if schema_type == "object":
            tp = Object
        elif schema_type == "array":
            return _from_schema_array(schema)
        elif not isinstance(schema_type, str):
            tp = PrimitiveUnion
        else:
            tp = Primitive
    else:
        tp = Unknown
    return tp.from_schema(schema)


def _from_schema_array(schema: Schema) -> Sequence | NamedSequence | EmptySequence:
    items = schema.items
    if isinstance(items, bool):
        if schema.max_items != 0:
            msg = f"{items=}, in {schema!r}"
            raise TypeError(msg)
        tp = EmptySequence
    else:
        tp = Sequence if isinstance(items, Schema) else NamedSequence
    return tp.from_schema(schema)


def _temporary_bad_static_error(obj: Any, from_type: type[JsonWrapper]) -> TypeError:
    """Return a placeholder error for union narrowing performed in the wrong order.

    None of these should appear, but need to design things differently to avoid the check.
    """
    msg = f"Use `_from_schema` instead. Failed in {from_type.__name__!r}, got {obj!r}"
    return TypeError(msg)


def _is_scalar(obj: Any) -> TypeIs[Scalar]:
    return isinstance(obj, str) and obj in _SCALAR_NAMES


def _is_scalar_subset(obj: cabc.Sequence[Any]) -> TypeIs[cabc.Sequence[Scalar]]:
    return _SCALAR_NAMES.issuperset(obj)
