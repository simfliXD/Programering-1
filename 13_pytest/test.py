import pytest

from miniräknaren import *


def test_addition():
    assert addition(1, 2, 3) == 6
    assert addition(-1, 0, 1.5) == 0.5
    assert addition(0, 0.2, 1.1) == 1.3

    with pytest.raises(TypeError):
        addition(1, "a", 3)
    with pytest.raises(TypeError):
        addition(["1"], 1, 2)


def test_multiplikation():
    assert multiplikation(2, 3, 4) == 24
    assert multiplikation(-2, 0.5, 3) == -3

    with pytest.raises(TypeError):
        multiplikation(None, 2, 3)


def test_potens():
    assert potens(2, 3) == 8
    assert potens(5, 0) == 1
    assert potens(2, -2) == 0.25
    assert potens(9, 0.5) == 3
    assert potens(0, 0.0) == 1

    with pytest.raises(ZeroDivisionError):
    	potens(0,-1)
    with pytest.raises(TypeError):
        potens(2, "3")
    with pytest.raises(TypeError):
        potens(None, 2)


def test_division():
    assert division(8, 2) == 4
    assert division(-7, 2) == -3.5
    assert division(0, 5) == 0
    assert division(1.0, 5) == 0.2

    with pytest.raises(ZeroDivisionError):
        division(1, 0)
    with pytest.raises(ZeroDivisionError):
        division(1, 0.0)
    with pytest.raises(TypeError):
        division("8", 2)
    with pytest.raises(TypeError):
        division(8, None)
