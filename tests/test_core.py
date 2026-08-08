from ralph_target import greet


def test_greet_returns_friendly_message() -> None:
    assert greet("Ralph") == "Hello, Ralph!"
