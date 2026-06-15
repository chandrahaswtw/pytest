import math
from src.calc import Circle


class Test_Geometry:

    # It executes exactly once before any test methods inside that specific class begin running.
    @classmethod
    def setup_class(cls):
        print("Setup Class")

    # It executes exactly once after all test methods executed inside that specific class.
    @classmethod
    def teardown_class(cls):
        print("Teardown Class")

    # Executes before every test.
    def setup_method(self):
        print("setup_method() was executed")
        self.circle = Circle(2)

    #   Executes after every test.
    def teardown_method(self):
        print("Teardown Method")

    def test_perimeter(self):
        assert self.circle.perimeter() == 2 * math.pi * self.circle.radius
