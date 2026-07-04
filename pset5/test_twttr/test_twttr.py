from twttr import shorten


def test_lowercase_vowels():
    assert shorten("hello") == "hll"
    assert shorten("aeiou") == ""


def test_uppercase_vowels():
    assert shorten("HELLO") == "HLL"
    assert shorten("Twitter") == "Twttr"


def test_no_vowels():
    assert shorten("xyz") == "xyz"
    assert shorten("CS50") == "CS50"


def test_punctuation_and_numbers():
    assert shorten("What's your name?") == "Wht's yr nm?"
    assert shorten("123") == "123"
