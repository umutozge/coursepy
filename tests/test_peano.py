from hypothesis import given
from hypothesis import strategies as st

from coursepy.math.peano import (
    from_int,
    peano_add,
    peano_eq,
    peano_mult,
    peanop,
    to_int,
)

nats = st.integers(min_value=0, max_value=12)


@given(nats)
def test_round_trip(n: int) -> None:
    assert to_int(from_int(n)) == n


@given(nats, nats)
def test_add_is_homomorphic(m: int, n: int) -> None:
    assert to_int(peano_add(from_int(m), from_int(n))) == m + n


@given(nats, nats)
def test_mult_is_homomorphic(m: int, n: int) -> None:
    assert to_int(peano_mult(from_int(m), from_int(n))) == m * n


@given(nats, nats)
def test_eq_agrees_with_int_eq(m: int, n: int) -> None:
    assert peano_eq(from_int(m), from_int(n)) == (m == n)


def test_peanop_rejects_junk() -> None:
    assert not peanop((1,))
    assert not peanop(((None,), None))
