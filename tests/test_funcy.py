from hypothesis import given
from hypothesis import strategies as st

from coursepy.funcy.utils import lproc, proc


@given(st.integers(min_value=1, max_value=1000))
def test_lproc_ends_with_proc(n: int) -> None:
    def alive(k: int) -> bool:
        return k < 10_000

    def double(k: int) -> int:
        return 2 * k

    assert list(lproc(n, alive, double))[-1] == proc(n, alive, double)
