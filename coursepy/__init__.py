"""coursepy: helper utilities for a functional-style Python course.

Every function in this package is type-checked at runtime by beartype,
so calling one with the wrong kind of argument fails loudly and early.
"""

from beartype.claw import beartype_this_package

beartype_this_package()
