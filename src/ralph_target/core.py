"""Trivial seed module so the package has something to import and test.

The Ralph loop will grow this file (and add siblings) as it resolves seed issues.
"""


def greet(name: str) -> str:
    """Return a friendly greeting for `name`."""
    return f"Hello, {name}!"


def farewell(name: str) -> str:
    """Return a farewell message for `name`."""
    return f"Goodbye, {name}!"
