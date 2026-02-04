from plates import is_valid


def test_length():
    assert is_valid("") == False
    assert is_valid("A") == False
    assert is_valid("AA") == True
    assert is_valid("AAA") == True
    assert is_valid("AAAA") == True
    assert is_valid("AAAAA") == True
    assert is_valid("AAAAAA") == True
    assert is_valid("AAAAAAA") == False


def test_alphanumeric():
    assert is_valid("ABC") == True
    assert is_valid("ABC123") == True
    assert is_valid("ABC!23") == False
    assert is_valid("ABC 123") == False


def test_pattern():
    assert is_valid("AB1") == True
    assert is_valid("A1") == False
    assert is_valid("123ABC") == False
    assert is_valid("ABC012") == False
    assert is_valid("AB12CD") == False
