import math
import pytest
import yaml
import allure

with open("testdata/cal_data.yaml", "r", encoding = "utf-8") as f:
    data = yaml.safe_load(f)

add_data = data["add"]
sub_data = data["sub"]
mul_data = data["mul"]
div_data = data["div"]

@allure.feature("Calculator")
@allure.feature("Add")
@pytest.mark.smoke
@pytest.mark.parametrize("a, b, expected", add_data)
def test_add(cal, a, b, expected):
    res = cal.add(a, b)
    assert math.isclose(res, expected, rel_tol=1e-6)

@allure.feature("Calculator")
@allure.story("Substract")
@pytest.mark.parametrize("a, b , expected", sub_data)
def test_subtract(cal, a, b, expected):
    res = cal.subtract(a, b)
    assert math.isclose(res, expected, rel_tol=1e-6)

@allure.feature("Calculator")
@allure.story("Multiply")
@pytest.mark.parametrize("a, b, expected", mul_data)
def test_multiply(cal, a, b, expected):
    res = cal.multiply(a, b)
    assert math.isclose(res, expected, rel_tol=1e-6)

@allure.feature("Calculator")
@allure.story("divide")
@pytest.mark.parametrize("a, b, expected", div_data)
def test_divide_normal(cal, a, b, expected):
    res = cal.divide(a, b)
    assert math.isclose(res, expected, rel_tol=1e-6)

@allure.feature("Calculator")
@allure.story("Exception in divide Cal ")
def test_divide_zero(cal):
    with pytest.raises(ZeroDivisionError, match="The division cannot be zero"):
        cal.divide(2, 0)

@allure.feature("Calculator")
@allure.story("Type checking")
def test_type_error(cal):
    with pytest.raises(TypeError, match="Inputs must be number"):
        cal.add("1", 2)
