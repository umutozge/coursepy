import pytest
from beartype.roar import BeartypeCallHintParamViolation

from coursepy.math.collatz import collatz
from coursepy.math.peano import succ
from coursepy.typing import Nat, Pos, is_bearable


def test_refinement_types() -> None:
    assert is_bearable(0, Nat)
    assert not is_bearable(-1, Nat)
    assert not is_bearable(0, Pos)


def test_package_is_beartyped() -> None:
    with pytest.raises(BeartypeCallHintParamViolation):
        collatz("3")  # pyright: ignore[reportArgumentType]


def test_recursive_alias_is_checked() -> None:
    with pytest.raises(BeartypeCallHintParamViolation):
        succ((1,))  # pyright: ignore[reportArgumentType]
