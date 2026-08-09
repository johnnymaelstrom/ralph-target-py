"""Utility functions for working with collections."""

from collections.abc import Sequence
from typing import TypeVar

T = TypeVar("T")


def chunk(seq: Sequence[T], size: int) -> list[list[T]]:
    """Split *seq* into consecutive lists of length *size*.

    The final chunk may be shorter if ``len(seq)`` is not a multiple of
    *size*.

    Args:
        seq: The input sequence to split.
        size: The maximum length of each chunk.  Must be a positive integer.

    Returns:
        A list of lists, each containing at most *size* elements from *seq*.
        Returns an empty list when *seq* is empty.

    Raises:
        ValueError: If *size* is less than or equal to zero.

    Examples:
        >>> chunk([1, 2, 3, 4, 5], 2)
        [[1, 2], [3, 4], [5]]
        >>> chunk([], 3)
        []
    """
    if size <= 0:
        raise ValueError(f"size must be a positive integer, got {size!r}")
    return [list(seq[i : i + size]) for i in range(0, len(seq), size)]
