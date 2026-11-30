"""Probability helpers on JAX arrays.

JAX arrays are immutable and JAX functions are pure, so randomness is
explicit: you pass a ``key`` around instead of mutating a global generator.

>>> import jax
>>> key = jax.random.key(0)
>>> key, subkey = jax.random.split(key)  # never reuse a key
"""

import jax
import jax.numpy as jnp
from jaxtyping import Array, ArrayLike, Float

key = jax.random.key(0)
"""A default PRNG key (replaces the old ``numpy`` ``rng``). Split it before use."""


def softmax(
    x: ArrayLike, axis: int | None = None, stabilize: bool = True
) -> Float[Array, "..."]:
    """Compute the softmax of each element along an axis of x.

    Args:
        x: array-like input
        axis: the axis to compute the softmax along; None for the whole input
        stabilize: if True, subtract the max first for numerical stability

    Returns:
        An array with the same shape as x, summing to 1 along ``axis``.

    >>> softmax(jnp.array([0.0, 0.0])).tolist()
    [0.5, 0.5]
    """
    x = jnp.asarray(x, dtype=float)
    shift = jnp.max(x, axis=axis, keepdims=True) if stabilize else 0.0
    e = jnp.exp(x - shift)
    return e / jnp.sum(e, axis=axis, keepdims=True)


softmax_jit = jax.jit(softmax, static_argnames=("axis", "stabilize"))
"""A compiled version of :func:`softmax`."""
