import pytest
import time

# @pytest.mark.slow is a MARKER/TAG used to categorize tests
# It does NOT control whether time.sleep() waits or not
# time.sleep(5) ALWAYS waits 5 seconds when the test runs
#
# Usage:
#   - pytest           -> runs all tests (including slow ones)
#   - pytest -m slow   -> runs ONLY tests marked as slow
#   - pytest -m "not slow" -> runs all tests EXCEPT slow ones
#
# The marker is for FILTERING/SELECTING tests, not controlling sleep behavior


# @pytest.mark.slow is commonly used for tests that involve:
#   - Database operations - DB queries, inserts, updates
#   - API calls - External HTTP requests
#   - File I/O - Reading/writing large files
#   - Network operations - Any network communication
#   - Heavy computations - Complex calculations that take time
@pytest.mark.slow
def test_circle_area():
    time.sleep(2)  # This ALWAYS waits 5 seconds when this test runs
    assert True


# @pytest.mark.skip() skips the test.
@pytest.mark.skip(reason="This feature is broken, skipping for now")
def test_skip():
    assert True


# @pytest.mark.xfail() We know that this fails the test and xfail() is used to mark a test as expected to fail.
# In test result we will not see it as a failure. It marks as 1 xfailed.
@pytest.mark.xfail(reason="We know this a testcase that fails")
def test_fail():
    res = 2 / 0


# @pytest.mark.parametrize will run the test multiple times with different values.
# We need to pass list of tuples as an argument to the function. Each tuple represents the arguments for the function.
# We need to match the parameter names. The x,y we used should match the x,y in the function.
@pytest.mark.parametrize("x, y", [(1, 2), (2, 1), (0, 3)])
def test_paramaters(x, y):
    assert x + y == 3
