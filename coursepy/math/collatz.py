"""The Collatz function and sequences built from it."""

from collections.abc import Callable

from coursepy.funcy.utils import proc_seq


def collatz(n: int) -> int:
    """The Collatz function.

    >>> collatz(0)
    0
    >>> collatz(3)
    10
    >>> collatz(8)
    4
    >>> collatz(-8)
    -4
    """
    if n % 2 == 0:
        return n // 2  # // instead of / for an integer result
    return 3 * n + 1


def collatz_sequence(n: int) -> list[int]:
    """Return the Collatz sequence seeded by n as a list.

    >>> collatz_sequence(1)
    [1]
    >>> collatz_sequence(8)
    [8, 4, 2, 1]
    """
    body = proc_seq(
        n, collatz, lambda x: x > 1, lambda state, x: [*state, x], list[int]()
    )
    return [*body, 1]


def collatz_length(n: int) -> int:
    """The length of the Collatz sequence seeded by n (n and 1 are included).

    >>> collatz_length(8)
    4
    >>> collatz_length(3)
    8
    """
    return proc_seq(n, collatz, lambda x: x > 1, lambda state, _: state + 1, 1)


def largest_in_collatz_sequence(n: int) -> int:
    """Return the largest integer in the Collatz sequence seeded by n.

    >>> largest_in_collatz_sequence(11)
    52
    >>> largest_in_collatz_sequence(27)
    9232
    """

    def alive(n: int) -> bool:
        return n > 1

    return proc_seq(n, collatz, alive, max, 0)


def collatz_generator(n: int) -> Callable[[], int]:
    """Return a generator function for the Collatz sequence seeded by n.

    >>> g = collatz_generator(3)
    >>> [g() for _ in range(4)]
    [10, 5, 16, 8]
    """

    def f() -> int:
        nonlocal n
        n = collatz(n) if n > 1 else 1
        return n

    return f
