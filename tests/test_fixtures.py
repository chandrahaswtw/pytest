from src.calc import Circle
import pytest
import math


@pytest.fixture
def my_circle():
    return Circle(10)


# In fixtures we just use the my_circle directly as seen below:
# We need to pass the my_circle as an argument to the function.


def test_circle_area(my_circle):
    assert my_circle.area() == math.pi * 10**2
