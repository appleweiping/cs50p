from plates import is_valid


def test_valid_plates():
    assert is_valid("CS50") is True
    assert is_valid("AB") is True
    assert is_valid("HELLO") is True
    assert is_valid("CS500") is True


def test_length():
    assert is_valid("H") is False
    assert is_valid("OUTATIME") is False


def test_start_with_two_letters():
    assert is_valid("50") is False
    assert is_valid("C5") is False


def test_number_placement():
    assert is_valid("CS50P") is False
    assert is_valid("CS05") is False


def test_no_punctuation():
    assert is_valid("PI3.14") is False
    assert is_valid("CS 50") is False
