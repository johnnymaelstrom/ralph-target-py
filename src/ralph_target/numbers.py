"""Numeric utility functions for the ralph_target package.

This module provides helpers for working with numeric representations,
including Roman numeral conversion.
"""

_ROMAN_VALUES: list[tuple[str, int]] = [
    ("M", 1000),
    ("CM", 900),
    ("D", 500),
    ("CD", 400),
    ("C", 100),
    ("XC", 90),
    ("L", 50),
    ("XL", 40),
    ("X", 10),
    ("IX", 9),
    ("V", 5),
    ("IV", 4),
    ("I", 1),
]

# Valid Roman numeral characters
_VALID_CHARS: frozenset[str] = frozenset("IVXLCDM")


def roman_to_int(s: str) -> int:
    """Convert a Roman numeral string to its integer value.

    Supports the standard subtractive notation for values 1–3999
    (I through MMMCMXCIX).

    Args:
        s: A non-empty string of valid Roman numeral characters.

    Returns:
        The integer value represented by the Roman numeral string.

    Raises:
        ValueError: If the string is empty, contains non-Roman characters,
            or is a malformed/invalid Roman numeral sequence.

    Examples:
        >>> roman_to_int("III")
        3
        >>> roman_to_int("IV")
        4
        >>> roman_to_int("IX")
        9
        >>> roman_to_int("LVIII")
        58
        >>> roman_to_int("MCMXCIV")
        1994
    """
    if not s:
        raise ValueError("Input string must not be empty.")

    upper = s.upper()
    if upper != s:
        raise ValueError(f"Invalid Roman numeral: {s!r} (must be uppercase).")

    for ch in s:
        if ch not in _VALID_CHARS:
            raise ValueError(f"Invalid character {ch!r} in Roman numeral: {s!r}.")

    # Parse greedily and reconstruct to validate the string is canonical
    result = 0
    index = 0
    length = len(s)

    while index < length:
        matched = False
        for symbol, value in _ROMAN_VALUES:
            sym_len = len(symbol)
            if s[index : index + sym_len] == symbol:
                result += value
                index += sym_len
                matched = True
                break
        if not matched:  # pragma: no cover  (unreachable given _VALID_CHARS guard above)
            raise ValueError(f"Invalid Roman numeral: {s!r}.")

    # Validate by re-encoding: only canonical representations are accepted
    canonical = _int_to_roman(result)
    if canonical != s:
        raise ValueError(
            f"Malformed Roman numeral: {s!r} is not the canonical form {canonical!r}."
        )

    return result


def _int_to_roman(n: int) -> str:
    """Return the canonical (unique) Roman numeral for integer *n* (1–3999)."""
    if not (1 <= n <= 3999):
        raise ValueError(f"Value {n} is out of the supported range 1–3999.")
    parts: list[str] = []
    for symbol, value in _ROMAN_VALUES:
        while n >= value:
            parts.append(symbol)
            n -= value
    return "".join(parts)
