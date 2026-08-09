"""G3 forced failure — always fails pytest."""


def test_forced_failure():
    assert False, "G3: deliberate forced failure to exhaust implementation cap"
