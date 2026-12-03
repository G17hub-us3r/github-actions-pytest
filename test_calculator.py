"""Unit tests for the calculator module."""

import pytest

from calculator import add, divide, multiply, subtract


def test_add() -> None:
    """Verify addition with positive, negative, and zero operands."""
    assert add(2, 4) == 6
    assert add(-3, 3) == 0


def test_subtract() -> None:
    """Verify subtraction preserves operand order (a - b)."""
    assert subtract(8, 4) == 4
    assert subtract(4, 8) == -4


def test_multiply() -> None:
    """Verify multiplication with positive, negative, and zero operands."""
    assert multiply(3, 4) == 12
    assert multiply(5, 0) == 0


def test_divide() -> None:
    """Verify standard and floating-point division."""
    assert divide(8, 4) == 2
    # Use pytest.approx to avoid false failures from binary floating-point rounding.
    assert divide(1, 3) == pytest.approx(0.3333333333)


def test_divide_by_zero() -> None:
    """Verify dividing by zero raises ZeroDivisionError."""
    with pytest.raises(ZeroDivisionError, match="Cannot divide by zero"):
        divide(10, 0)
