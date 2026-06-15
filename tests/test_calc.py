from decimal import DivisionByZero
from src.calc import add, divide
import pytest


# assert is globally available and is to compare the results.
def test_add():
    res = add(2, 3)
    assert res == 5


def test_divide():
    res = divide(3, 2)
    assert res == 1.5


# Expect exceptions as below.
def test_divide_by_zero():

    with pytest.raises(ZeroDivisionError):
        divide(3, 0)
