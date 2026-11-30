from hypothesis import given
from hypothesis import strategies as st

from coursepy.math.collatz import (
    collatz_length,
    collatz_sequence,
    largest_in_collatz_sequence,
)

seeds = st.integers(min_value=1, max_value=10_000)


@given(seeds)
def test_sequence_ends_in_one(n: int) -> None:
    seq = collatz_sequence(n)
    assert seq[0] == n
    assert seq[-1] == 1


@given(seeds)
def test_length_matches_sequence(n: int) -> None:
    assert collatz_length(n) == len(collatz_sequence(n))


@given(seeds)
def test_largest_matches_sequence(n: int) -> None:
    assert largest_in_collatz_sequence(n) == max(collatz_sequence(n)[:-1], default=0)
