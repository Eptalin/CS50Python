import pytest

from convert import convert


# Simply check the output is exactly as asserted
def test_int_convert():
    assert convert(1) == 149597870700
    assert convert(50) == 7479893535000


# Check that the type of error we expect to be raised is raised
def test_error():
    with pytest.raises(TypeError):
        convert("1")


# Test with some allowances for minor errors (eg: Floating point imprecision)
def test_float_convert():
    # abs is optional, but allows for a variance of +/-0.1
    # Without it, pytest decides the acceptable variance
    assert convert(0.001) == pytest.approx(149597870.691, abs=1e-2)