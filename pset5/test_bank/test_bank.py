from bank import value


def test_hello():
    assert value("Hello") == 0
    assert value("hello there") == 0
    assert value("  HELLO  ") == 0


def test_h_prefix():
    assert value("Hey") == 20
    assert value("How are you?") == 20
    assert value("h") == 20


def test_other():
    assert value("What's up?") == 100
    assert value("Good morning") == 100
    assert value("") == 100
