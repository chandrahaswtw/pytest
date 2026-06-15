# PYTEST MODULE

`pytest` is an testing library. The entire documentation is [here](https://docs.pytest.org/).

## Installation

`python3 -m pip install pytest`

## Naming convention

### Test files

Pytest looks for files named:
```
test_*.py
*_test.py
```

### Test functions

Test functions should start with `test_`:

```
test_addition()
test_user_creation()
```

### Test classes

Test classes should start with `Test`:

```
class TestCalculator:

    def test_add(self):
        assert 1 + 1 == 2

    def test_subtract(self):
        assert 2 - 1 == 1
```

Important: The below is not discovered automatically. 

```
class CalculatorTests:   # Not discovered automatically
    pass
```

Also, test classes should not define an __init__() method.

## Run tests

### Run all tests

`pytest`

### Run tests with more detailed output

`pytest -v`

### Show print statements

`pytest -s`

Commonly executed command during development:

`pytest -v -s`

### Run a specific test file

`pytest tests/test_user.py`

### Run a specific test class

`pytest tests/test_user.py::TestUserAPI`

### Run a specific test function

In a test class:

`pytest tests/test_user.py::TestUserAPI::test_create_user`

In a normal file with full of test methods:

`pytest tests/test_calc.py::test_divide`