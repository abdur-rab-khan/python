"""
PYTEST PARAMETRIZATION — plain-words notes

Run one test function many times with different arguments.
Each argument set becomes its own test case in the report.
Quick contents: why parametrize, tuple arguments with ids, single value arguments
"""

import pytest

# ══════════════ 1. WHY PARAMETRIZE? ══════════════

# 👉 Parametrization runs the same test function with different sets of arguments.
# ❌ Why not a loop inside the test?
# Pytest counts a loop as one test.
# One failed iteration fails the whole test.
# You cannot tell which iterations passed or failed.
# 👉 Parametrize makes each argument set a separate test case.
# A failure points to the exact input that broke it.


# ══════════════ 2. TUPLE ARGUMENTS WITH IDS ══════════════


# @pytest.mark.parametrize takes 3 arguments:
# 1. parameter names as a string → "a, b, expected"
# 2. a list of tuples → one tuple per test case
# 3. ids (optional) → names shown in the test report
# 👉 ids give each case a meaningful name.
# ❌ No ids → pytest uses the tuple index as the name.
@pytest.mark.parametrize(
    "a, b, expected",
    [(1, 2, 3), (4, 5, 9), (10, 20, 30), (0, 0, 0), (-1, 1, 0), (100, 200, 300)],
    ids=[
        "positive numbers",
        "more positive numbers",
        "larger positive numbers",
        "zeroes",
        "negative and positive",
        "large positive numbers",
    ],
)
def test_addition(a, b, expected):
    assert a + b == expected, f"Expected {expected}, but got {a + b}"


# ══════════════ 3. SINGLE VALUE PARAMETER ══════════════


# 👉 A flat list works for one parameter.
# 👉 Each test receives one value from the list.
@pytest.mark.parametrize(
    "value",
    [1, 2, 3, 4, 5],
    ids=["one", "two", "three", "four", "five"],
)
def test_is_positive(value):
    assert value > 0, f"Expected {value} to be positive"
