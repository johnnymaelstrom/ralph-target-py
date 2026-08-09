from ralph_target import add, greet


def test_greet_returns_friendly_message() -> None:
    assert greet("Ralph") == "Hello, Ralph!"


def test_add_two_positive_integers() -> None:
    assert add(2, 3) == 5


def test_add_with_negative() -> None:
    assert add(-1, 1) == 0


def test_add_zeros() -> None:
    assert add(0, 0) == 0
