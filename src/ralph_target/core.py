"""Trivial seed module so the package has something to import and test.

The Ralph loop will grow this file (and add siblings) as it resolves seed issues.
"""


def greet(name: str) -> str:
    """Return a friendly greeting for `name`."""
    return f"Hello, {name}!"


def add(a: int, b: int) -> int:
    """Return the sum of *a* and *b*."""
    return a + b


def reverse_string(s: str) -> str:
    """Return *s* with its characters in reverse order."""
    return s[::-1]
