from um import count


def test_space():
    assert count("um") == 1
    assert count(" um") == 1
    assert count("um ") == 1


def test_symbol():
    assert count("um?") == 1
    assert count("Um, thanks for the album.") == 1


def test_substring():
    assert count("umpire") == 0
    assert count("volumptuous") == 0


def test_multiple():
    assert count("Oh um, thanks, um...") == 2


def test_case():
    assert count("UM, thanks, um...") == 2
