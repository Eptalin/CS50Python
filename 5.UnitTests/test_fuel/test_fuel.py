import pytest

from fuel import convert, gauge


# 　　　　　　　　　　　　　すうち
# 有効な入力に対して、正しい数値を返すことを確認
def test_valid_convert():
    assert convert("50/100") == 50
    assert convert("2/10") == 20
    assert convert("30/30") == 100
    assert convert("0/10") == 0


# 数字以外を含む入力は ValueError を発生させることを確認
def test_non_numeric():
    with pytest.raises(ValueError):
        convert("1/a")
    with pytest.raises(ValueError):
        convert("a/1")
    with pytest.raises(ValueError):
        convert("abc")
    with pytest.raises(ValueError):
        convert("1 2")
    with pytest.raises(ValueError):
        convert("1-2")


# ふのあたい　ぶんすう
# 負の値を含む分数は ValueError を発生させることを確認
def test_negative():
    with pytest.raises(ValueError):
        convert("-1/1")
    with pytest.raises(ValueError):
        convert("1/-1")
    with pytest.raises(ValueError):
        convert("5/1")


# 0 で割る場合は ZeroDivisionError を発生させることを確認
def test_zero():
    with pytest.raises(ZeroDivisionError):
        convert("1/0")
    with pytest.raises(ZeroDivisionError):
        convert("99/0")


# gauge を正しくラベルを返すことを確認
def test_gauge():
    assert gauge(0) == "E"
    assert gauge(1) == "E"
    assert gauge(2) == "2%"
    assert gauge(15) == "15%"
    assert gauge(64) == "64%"
    assert gauge(98) == "98%"
    assert gauge(99) == "F"
    assert gauge(100) == "F"
