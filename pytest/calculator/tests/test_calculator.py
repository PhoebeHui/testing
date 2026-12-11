import math
import pytest

@pytest.mark.smoke
@pytest.mark.parametrize("a, b, expected", [
    (1, 2, 3),
    (-1, 1, 0),
    (0, 0, 0),
    (1, 99, 100),
    (0.1, 0.2, 0.3)
])
def test_add(cal, a, b, expected):
    res = cal.add(a, b)
    assert math.isclose(res, expected, rel_tol=1e-6)

@pytest.mark.parametrize("a, b , expected", [
    (5, 2, 3),
    (0, 5, -5),
    (-0.1, -0.2, 0.1)
])
def test_subtract(cal, a, b, expected):
    res = cal.subtract(a, b)
    assert math.isclose(res, expected, rel_tol=1e-6)

@pytest.mark.parametrize("a, b, expected", [
    (1, 2, 2),
    (-2, -2, 4),
    (0.3, 0.5, 0.15)
])
def test_multiply(cal, a, b, expected):
    res = cal.multiply(a, b)
    assert math.isclose(res, expected, rel_tol=1e-6)

@pytest.mark.parametrize("a, b, expected", [
    (6, 3, 2),
    (-2, 2, -1),
    (0.5, 2, 0.25)
])
def test_divide_normal(cal, a, b, expected):
    res = cal.divide(a, b)
    assert math.isclose(res, expected, rel_tol=1e-6)


def test_divide_zero(cal):
    with pytest.raises(ZeroDivisionError, match="The division cannot be zero"):
        cal.divide(2, 0)

def test_type_error(cal):
    with pytest.raises(TypeError, match="Inputs must be number"):
        cal.add("1", 2)