import pytest

from ralph_target import add, greet, reverse_words


def test_greet_returns_friendly_message() -> None:
    assert greet("Ralph") == "Hello, Ralph!"


# ---------------------------------------------------------------------------
# add
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (1, 2, 3),
        (0, 0, 0),
        (-5, 5, 0),
        (1.5, 2.5, 4.0),
    ],
)
def test_add(a: int | float, b: int | float, expected: int | float) -> None:
    assert add(a, b) == expected


# ---------------------------------------------------------------------------
# reverse_words
# ---------------------------------------------------------------------------


def test_reverse_words_simple() -> None:
    assert reverse_words("hello world") == "world hello"


def test_reverse_words_single_word() -> None:
    assert reverse_words("ralph") == "ralph"


def test_reverse_words_empty_string() -> None:
    assert reverse_words("") == ""


def test_reverse_words_multiple() -> None:
    assert reverse_words("one two three four") == "four three two one"
