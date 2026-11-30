"""Higher-order helpers for expressing loops as state transitions."""

from collections import namedtuple
from collections.abc import Callable, Iterator, Mapping, Sequence
from typing import Any

def _show[S](x: S) -> S:
    """Print ``x`` and return it unchanged."""
    print(x)
    return x

def proc_seq[T, S](
    n: T,
    seq: Callable[[T], T],
    alive: Callable[[T], bool],
    update: Callable[[S, T], S],
    init: S,
    debug: bool = False,
) -> S:
    """Process a sequence of items, folding them into a store.

    Args:
        n: seed
        seq: function that produces the next item in the sequence
        alive: function that tests whether to continue processing
        update: function that updates the store with the current item
        init: initial store
        debug: print the store and item at each step

    >>> proc_seq(1, lambda n: n + 1, lambda n: n <= 4, lambda s, n: s + n, 0)
    10
    """
    store = init
    while alive(n):
        store = update(store, n)
        n = seq(n)
        if debug:
            print(store, n)
    return store

def proc[S](
    state: S,
    alive: Callable[[S], bool],
    update: Callable[[S], S],
    debug: bool = False,
    display: Callable[[S], S] = _show,
) -> S:
    """Process a succession of states.

    Args:
        state: initial state
        alive: one-place function that tests whether state is alive
        update: function that updates the state
        debug: show each new state via ``display``
        display: how to show a state; must return the state unchanged

    >>> proc(1, lambda n: n < 100, lambda n: n * 2)
    128
    """
    if debug:
        print("Starting process with:", state)
    while alive(state):
        state = display(update(state)) if debug else update(state)
    return state

def lproc[S](
    state: S, alive: Callable[[S], bool], update: Callable[[S], S]
) -> Iterator[S]:
    """A lazy version of ``proc`` that produces an iterator of states.

    The final (no longer alive) state is included.

    >>> list(lproc(1, lambda n: n < 10, lambda n: n * 2))
    [1, 2, 4, 8, 16]
    """
    while alive(state):
        yield state
        state = update(state)
    yield state

def make_state(fields: Mapping[str, Any]) -> Any:  # noqa: ANN401
    """Create a namedtuple state object from a dictionary.

    Args:
        fields: dictionary of state variables

    Returns:
        namedtuple with fields from the dictionary keys

    >>> state = make_state({"x": 1, "y": 2})
    >>> state.x
    1
    """
    return namedtuple("State", fields.keys())(**fields)  # pyright: ignore[reportUntypedNamedTuple]

def make_generator[S](seq: Callable[[S], S], init: S) -> Callable[[], S]:
    """Create a generator function from a sequence function.

    Each call returns the current item and advances to the next.

    Args:
        seq: function that produces the next item in the sequence
        init: initial state

    >>> g = make_generator(lambda n: n + 1, 0)
    >>> g(), g(), g()
    (0, 1, 2)
    """

    def f() -> S:
        nonlocal init
        init = seq(result := init)
        return result

    return f

def tap[T](
    x: T,
    view: Callable[[T], object] | None = None,
    condition: Callable[[T], bool] = lambda _: True,
) -> T:
    """Debugging utility: show a value if ``condition`` holds, then return it.

    Args:
        x: value to potentially show
        view: function to show the value (defaults to icecream's ``ic``,
            or ``print`` if icecream is not installed)
        condition: function that determines whether to show

    >>> tap(3, view=print)
    3
    3
    """
    if view is None:
        try:
            from icecream import ic  # pyright: ignore[reportMissingImports]  # noqa: PLC0415
        except ImportError:
            ic = print
        view = ic

    if condition(x):
        view(x)
    return x

def first[T](items: Sequence[T]) -> T:
    """Return the first item in a sequence.

    Args:
        items: sequence of items

    Returns:
        first item in the sequence

    >>> first([1, 2, 3])
    1
    """
    return items[0]

def rest[T](items: Sequencee[T]) -> Sequence[T]:
    """Return all but the first item in a sequence.

    Args:
        items: sequence of items

    Returns:
        all but the first item in the sequence

    >>> rest([1, 2, 3])
    [2, 3]
    """
    return items[1:]
