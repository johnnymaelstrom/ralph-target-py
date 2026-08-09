"""Tests for ralph_target.collections.chunk."""

import pytest

from ralph_target import chunk


def test_even_split() -> None:
    """Sequence length is a multiple of size."""
    assert chunk([1, 2, 3, 4], 2) == [[1, 2], [3, 4]]


def test_uneven_split() -> None:
    """Final chunk is shorter when length is not a multiple of size."""
    assert chunk([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]


def test_empty_input() -> None:
    """Empty sequence returns empty list."""
    assert chunk([], 3) == []


def test_size_one() -> None:
    """size=1 wraps every element in its own list."""
    assert chunk([10, 20, 30], 1) == [[10], [20], [30]]


def test_size_zero_raises() -> None:
    """size=0 raises ValueError."""
    with pytest.raises(ValueError, match="positive"):
        chunk([1, 2, 3], 0)


def test_size_negative_raises() -> None:
    """Negative size raises ValueError."""
    with pytest.raises(ValueError, match="positive"):
        chunk([1, 2, 3], -1)
