import pytest

from bank import value


def test_lowercase():
    assert value("hello") == 0
    assert value("hey") == 20
    assert value("hey mate") == 20
    assert value("greetings") == 100


def test_uppercase():
    assert value("HELLO") == 0
    assert value("HEY") == 20
    assert value("HEY MATE") == 20
    assert value("GREETINGS") == 100


def test_punctuation():
    assert value("hello, john") == 0
    assert value("HELLO, JOHN") == 0


def test_numbers():
    assert value("welcome to cs50 bank") == 100
    assert value("WELCOME TO CS50 BANK") == 100


def test_not_string():
    with pytest.raises(Exception):
        value(1.0)