"""Tests for ralph_target.math_utils."""

import pytest

from ralph_target import add, divide, multiply, subtract


def test_add() -> None:
    assert add(1, 2) == 3.0
    assert add(-1, 1) == 0.0
    assert add(0.1, 0.2) == pytest.approx(0.3)


def test_subtract() -> None:
    assert subtract(5, 3) == 2.0
    assert subtract(0, 7) == -7.0


def test_multiply() -> None:
    assert multiply(3, 4) == 12.0
    assert multiply(-2, 5) == -10.0
    assert multiply(0, 999) == 0.0


def test_divide() -> None:
    assert divide(10, 2) == 5.0
    assert divide(7, 2) == pytest.approx(3.5)


def test_divide_by_zero() -> None:
    with pytest.raises(ZeroDivisionError, match="division by zero"):
        divide(1, 0)
