"""One-stop import for modern typing in this course (Python >= 3.12).

Everything here is re-exported from ``typing_extensions`` (so the newest
features work even on 3.12), ``collections.abc``, and ``beartype``. Usage::

    from coursepy.typing import Fn, Pred, Nat, TypeIs, override, beartype

Python 3.12 syntax you should prefer over the old ``TypeVar`` style::

    type Pair[A] = tuple[A, A]  # generic type alias (PEP 695)


    def first[A, B](p: tuple[A, B]) -> A:  # generic function (PEP 695)
        return p[0]

Functional aliases defined here:

    >>> inc: Endo[int] = lambda n: n + 1
    >>> is_even: Pred[int] = lambda n: n % 2 == 0
    >>> is_even(inc(1))
    True

Refinement types checked at runtime by beartype:

    >>> is_bearable(3, Nat), is_bearable(-3, Nat)
    (True, False)
"""

from collections.abc import (
    AsyncIterator,
    Awaitable,
    Callable,
    Collection,
    Container,
    Generator,
    Hashable,
    Iterable,
    Iterator,
    Mapping,
    MutableMapping,
    MutableSequence,
    MutableSet,
    Sequence,
    Set,
    Sized,
)
from typing import (
    Annotated,
    Any,
    ClassVar,
    Concatenate,
    Final,
    Generic,
    Literal,
    LiteralString,
    NamedTuple,
    Never,
    NewType,
    NotRequired,
    Protocol,
    Required,
    Self,
    TypeAliasType,
    TypeGuard,
    Unpack,
    assert_never,
    assert_type,
    cast,
    dataclass_transform,
    final,
    get_args,
    get_origin,
    overload,
    override,
    reveal_type,
)

from beartype import beartype
from beartype.door import die_if_unbearable, is_bearable, is_subhint
from beartype.vale import Is
from typing_extensions import (
    NoDefault,
    ParamSpec,
    ReadOnly,
    TypedDict,
    TypeIs,
    TypeVar,
    TypeVarTuple,
    deprecated,
    get_type_hints,
    runtime_checkable,
)

# --------------------------------------------------------------------------
# Functional type aliases (PEP 695 syntax)
# --------------------------------------------------------------------------

type Fn[A, B] = Callable[[A], B]
"""A one-argument function from ``A`` to ``B``."""

type Endo[A] = Callable[[A], A]
"""An endofunction: ``A -> A``."""

type Pred[A] = Callable[[A], bool]
"""A predicate on ``A``."""

type BinOp[A] = Callable[[A, A], A]
"""A binary operation on ``A`` (e.g. ``+`` on ``int``)."""

type Thunk[A] = Callable[[], A]
"""A delayed computation producing an ``A``."""

type Option[A] = A | None
"""Either an ``A`` or nothing."""

# --------------------------------------------------------------------------
# Refinement types (beartype validators)
# --------------------------------------------------------------------------


def _is_nat(n: int) -> bool:
    return n >= 0


def _is_pos(n: int) -> bool:
    return n > 0


type Nat = Annotated[int, Is[_is_nat]]
"""Natural numbers: ints that are >= 0 (checked at runtime by beartype)."""

type Pos = Annotated[int, Is[_is_pos]]
"""Positive ints: > 0 (checked at runtime by beartype)."""

__all__ = [
    "Annotated",
    "Any",
    "AsyncIterator",
    "Awaitable",
    "BinOp",
    "Callable",
    "ClassVar",
    "Collection",
    "Concatenate",
    "Container",
    "Endo",
    "Final",
    "Fn",
    "Generator",
    "Generic",
    "Hashable",
    "Is",
    "Iterable",
    "Iterator",
    "Literal",
    "LiteralString",
    "Mapping",
    "MutableMapping",
    "MutableSequence",
    "MutableSet",
    "NamedTuple",
    "Nat",
    "Never",
    "NewType",
    "NoDefault",
    "NotRequired",
    "Option",
    "ParamSpec",
    "Pos",
    "Pred",
    "Protocol",
    "ReadOnly",
    "Required",
    "Self",
    "Sequence",
    "Set",
    "Sized",
    "Thunk",
    "TypeAliasType",
    "TypeGuard",
    "TypeIs",
    "TypeVar",
    "TypeVarTuple",
    "TypedDict",
    "Unpack",
    "assert_never",
    "assert_type",
    "beartype",
    "cast",
    "dataclass_transform",
    "deprecated",
    "die_if_unbearable",
    "final",
    "get_args",
    "get_origin",
    "get_type_hints",
    "is_bearable",
    "is_subhint",
    "overload",
    "override",
    "reveal_type",
    "runtime_checkable",
]
