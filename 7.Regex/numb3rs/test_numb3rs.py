import pytest

from numb3rs import validate


# There must be exactly 4 octets
def test_octets():
    assert validate("1.2.3") == False
    assert validate("1.2.3.4") == True
    assert validate("1.2.3.4.5") == False


# Octets can be 0-255 / 1-3 digits
def test_range():
    assert validate("0.0.0.0") == True
    assert validate("10.10.10.10") == True
    assert validate("127.0.0.1") == True
    assert validate("255.255.255.255") == True
    assert validate("512.512.512.512") == False
    assert validate("1.2.3.1000") == False


# Octets shouldn't have leading zeroes
def test_leading_zero():
    assert validate("01.1.1.1") == False
    assert validate("1.01.1.1") == False
    assert validate("1.1.01.1") == False
    assert validate("1.1.1.01") == False
    assert validate("192.168.001.1") == False

    # Octets should only contain numbers
def test_numbers():
    assert validate("cat") == False
    assert validate("a.1.1.1") == False
    assert validate("1.a.1.1") == False
    assert validate("1.1.a.1") == False
    assert validate("1.1.1.a") == False
    assert validate("#.#.#.#") == False
    assert validate(" . . . ") == False


# Octets should be divided by periods
def test_dividers():
    assert validate("1,1,1,1") == False
    assert validate("1 1 1 1") == False
    assert validate("1.1,1.1") == False
