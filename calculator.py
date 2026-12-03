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


def main() -> None:
    """Run a quick arithmetic demonstration when executed directly."""
    print("Calculator smoke check:")
    print(f"  2 + 4 = {add(2, 4)}")
    print(f"  8 - 4 = {subtract(8, 4)}")
    print(f"  3 * 4 = {multiply(3, 4)}")
    print(f"  8 / 4 = {divide(8, 4)}")


if __name__ == "__main__":
    main()
