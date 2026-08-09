"""Trivial seed module so the package has something to import and test.

The Ralph loop will grow this file (and add siblings) as it resolves seed issues.
"""


def greet(name: str) -> str:
    """Return a friendly greeting for `name`."""
    return f"Hello, {name}!"


def add(a: int, b: int) -> int:
    """Return the sum of two integers."""
    return a + b
