import pytest
from calculator import Calculator

@pytest.fixture
def cal():
    # Each test has a new Calculator instance
    return Calculator()

@pytest.fixture(autouse=True)
def print_test_info():
    # Auto execute and print info before and after the test execution
    print("\n========Start to test========")
    yield
    print("========Test finished!========")
