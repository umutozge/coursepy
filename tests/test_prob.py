import jax
import jax.numpy as jnp
from hypothesis import given
from hypothesis import strategies as st

from coursepy.math.prob import softmax, softmax_jit

floats = st.floats(min_value=-50, max_value=50, allow_nan=False)


@given(st.lists(floats, min_size=1, max_size=20))
def test_softmax_sums_to_one(xs: list[float]) -> None:
    assert jnp.isclose(jnp.sum(softmax(jnp.array(xs))), 1.0, atol=1e-5)


def test_softmax_along_axis() -> None:
    x = jax.random.normal(jax.random.key(1), (3, 4))
    assert jnp.allclose(jnp.sum(softmax(x, axis=1), axis=1), 1.0, atol=1e-5)


def test_jit_agrees() -> None:
    x = jnp.arange(5.0)
    assert jnp.allclose(softmax(x), softmax_jit(x))


def test_stabilize_handles_large_inputs() -> None:
    assert not jnp.any(jnp.isnan(softmax(jnp.array([1000.0, 1000.0]))))
