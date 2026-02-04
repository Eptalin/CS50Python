from twttr import shorten


def test_lowercase():
    assert shorten("twitter") == "twttr"
    assert shorten("superhero") == "sprhr"


def test_uppercase():
    assert shorten("TWITTER") == "TWTTR"
    assert shorten("SUPERHERO") == "SPRHR"


def test_numbers():
    assert shorten("twitt3r") == "twtt3r"
    assert shorten("SUP3RH3R0") == "SP3RH3R0"


def test_punctuation():
    assert shorten("tw!tter") == "tw!ttr"
    assert shorten("$uper#ero") == "$pr#r"


