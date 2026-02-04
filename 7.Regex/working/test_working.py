import pytest

from working import convert


def test_format():
    with pytest.raises(ValueError):
        convert("9AM - 5PM")  # No space between time and AM/PM
    with pytest.raises(ValueError):
        convert("9 AM - 5 PM")  # '-' instead of 'to'
    with pytest.raises(ValueError):
        convert("09:00 AM to 12:00 PM")  # leading zero on hour1
    with pytest.raises(ValueError):
        convert("9:00 AM to 02:00 PM")  # leading zero on hour2

def test_range():
    with pytest.raises(ValueError):
        convert("13:00 PM to 17:00 PM")  # Hour outside of range
    with pytest.raises(ValueError):
        convert("9:60 AM to 5:60 PM")  # Minute outside of range


def test_convert():
    assert convert("9 AM to 5 PM") == "09:00 to 17:00"
    assert convert("9:00 AM to 5:00 PM") == "09:00 to 17:00"
    assert convert("10 AM to 8:50 PM") == "10:00 to 20:50"
    assert convert("10:30 PM to 8 AM") == "22:30 to 08:00"
    assert convert("12 AM to 12 PM") == "00:00 to 12:00"
    assert convert("12:00 AM to 12:00 PM") == "00:00 to 12:00"