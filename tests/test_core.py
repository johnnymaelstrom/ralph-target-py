from ralph_target import add, farewell, greet


def test_greet_returns_friendly_message() -> None:
    assert greet("Ralph") == "Hello, Ralph!"


def test_farewell_returns_friendly_message() -> None:
    assert farewell("Ralph") == "Goodbye, Ralph!"


def test_add_returns_sum() -> None:
    assert add(1, 2) == 3
    assert add(-1, 1) == 0
    assert add(0, 0) == 0
