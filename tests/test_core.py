from ralph_target import add, greet


def test_greet_returns_friendly_message() -> None:
    assert greet("Ralph") == "Hello, Ralph!"


def test_add_two_positive_integers() -> None:
    assert add(2, 3) == 5


def test_add_negative_integers() -> None:
    assert add(-1, -1) == -2


def test_add_zero_identity() -> None:
    assert add(0, 42) == 42
