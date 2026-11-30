"""Peano natural numbers: zero is ``None``, the successor of p is ``(p,)``.

>>> to_int(peano_mult(from_int(2), from_int(3)))
6
"""

from coursepy.typing import TypeIs

type Peano = tuple[Peano] | None
"""A Peano numeral is either zero (``None``) or the successor of a numeral."""


def zero() -> Peano:
    """Return the Peano numeral zero."""
    return None


def zerop(p: object) -> TypeIs[None]:
    """Test whether ``p`` is zero.

    The ``TypeIs`` return type tells the type checker that, after
    ``zerop(p)`` is false, ``p`` must be a tuple.
    """
    return p is zero()


def peanop(p: object) -> TypeIs[Peano]:
    """Test whether ``p`` is a well-formed Peano numeral.

    >>> peanop(((None,),)), peanop((1,))
    (True, False)
    """
    return zerop(p) or (
        isinstance(p, tuple)
        and len(p) == 1  # pyright: ignore[reportUnknownArgumentType]
        and peanop(p[0])  # pyright: ignore[reportUnknownArgumentType]
    )


def succ(p: Peano) -> Peano:
    """Return the successor of ``p``."""
    assert peanop(p)
    return (p,)  # the comma is critical here, that's the way to make a 1-tuple


def to_int(p: Peano) -> int:
    """Convert a Peano numeral to an ``int``."""
    assert peanop(p)
    return 0 if zerop(p) else 1 + to_int(p[0])


def from_int(n: int) -> Peano:
    """Convert a non-negative ``int`` to a Peano numeral."""
    assert isinstance(n, int) and n >= 0
    return zero() if n == 0 else succ(from_int(n - 1))


def peano_add(p: Peano, q: Peano) -> Peano:
    """Add two Peano numerals."""
    assert peanop(p) and peanop(q)
    return p if zerop(q) else succ(peano_add(p, q[0]))


def peano_mult(p: Peano, q: Peano) -> Peano:
    """Multiply two Peano numerals."""
    assert peanop(p) and peanop(q)
    return zero() if zerop(q) else peano_add(peano_mult(p, q[0]), p)


def peano_eq(p: Peano, q: Peano) -> bool:
    """Test two Peano numerals for equality."""
    assert peanop(p) and peanop(q)
    return (
        True
        if zerop(peano_add(p, q))
        else (False if zerop(p) or zerop(q) else peano_eq(p[0], q[0]))
    )
