import pytest
from calculator import Calculator

@pytest.fixture
def cal():
    return Calculator()