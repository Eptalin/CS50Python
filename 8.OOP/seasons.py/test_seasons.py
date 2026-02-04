import pytest

from datetime import date
from validator_collection import errors

from seasons import convert


def test_valid():
    today = date(2025, 9, 20)
    assert (
        convert("2024-09-20", today)
        == "Five hundred twenty-five thousand, six hundred minutes"
    )
    assert (
        convert("1991-04-18", today)
        == "Eighteen million, one hundred six thousand, five hundred sixty minutes"
    )


def test_wrong_format():
    with pytest.raises(errors.CannotCoerceError):
        convert("April 18, 1991")
    with pytest.raises(errors.CannotCoerceError):
        convert("18 April 1991")


def test_empty():
    with pytest.raises(errors.EmptyValueError):
        convert("")
