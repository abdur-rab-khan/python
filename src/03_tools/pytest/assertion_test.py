# 👉 There's two way to assert in pytest:

#   1. Using the built-in assert statement:
#       🟡 Mostly use for simple assertions like checking equality, truthiness, or membership.
#       🟡 Example: assert <condition>, "Optional error message"

#   2. Using the pytest.raises() context manager for exception testing.
#       🟡 Mostly use for testing that, Is our code raising the expected exception and handling it properly.
#       🟡 Example:
#           with pytest.raises(ExpectedException, match="Optional error message"):
#                function_that_raises_exception()


# <===============================> ASSERTION EXAMPLE <===============================>


def test_assertion_example():
    # Using the built-in assert statement
    x = 5
    y = 10
    assert x + y == 15, "Sum should be 15"

    # Let's make it fail to see the error message
    assert x + y == 20, (
        "Sum should be 20"
    )  # This assertion will fail, and pytest will display the error message: "Sum should be 20"

    # Using pytest.raises() for exception testing
    import pytest

    def divide(a, b):
        return a / b

    with pytest.raises(ZeroDivisionError, match="division by zero"):
        divide(10, 0)
