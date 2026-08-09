from ralph_target import add, greet, reverse_string


def test_greet_returns_friendly_message() -> None:
    assert greet("Ralph") == "Hello, Ralph!"


def test_add_positive_numbers() -> None:
    assert add(2, 3) == 5


def test_add_negative_numbers() -> None:
    assert add(-1, -4) == -5


def test_add_zero() -> None:
    assert add(7, 0) == 7


def test_reverse_string_basic() -> None:
    assert reverse_string("hello") == "olleh"


def test_reverse_string_empty() -> None:
    assert reverse_string("") == ""


def test_reverse_string_palindrome() -> None:
    assert reverse_string("racecar") == "racecar"
