"""Basic arithmetic calculator module for CI/CD testing with pytest."""

Number = int | float


def add(a: Number, b: Number) -> Number:
    """Return the sum of two numbers."""
    return a + b


def subtract(a: Number, b: Number) -> Number:
    """Return the difference between two numbers (a - b)."""
    return a - b


def multiply(a: Number, b: Number) -> Number:
    """Return the product of two numbers."""
    return a * b


def divide(a: Number, b: Number) -> float:
    """Return the quotient of two numbers (a / b).

    Raises:
        ZeroDivisionError: If the divisor ``b`` is zero.
    """
    # Guard explicitly against zero division to surface a deterministic error message.
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b
