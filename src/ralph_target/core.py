"""Core utilities for the ralph-target package.

The Ralph loop grows this file (and adds siblings) as it resolves seed issues.
"""


def greet(name: str) -> str:
    """Return a friendly greeting for `name`."""
    return f"Hello, {name}!"


def add(a: int | float, b: int | float) -> int | float:
    """Return the sum of `a` and `b`."""
    return a + b


def reverse_words(sentence: str) -> str:
    """Return `sentence` with its whitespace-delimited words in reverse order."""
    words = sentence.split()
    return " ".join(reversed(words))
