from ralph_target import farewell, greet


def test_greet_returns_friendly_message() -> None:
    assert greet("Ralph") == "Hello, Ralph!"


def test_farewell_returns_goodbye_message() -> None:
    assert farewell("Ralph") == "Goodbye, Ralph!"
