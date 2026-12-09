"""
EXCEPTIONS — plain-words notes

Exceptions are Python's way of saying "something went wrong".
try/except lets you catch them so the program does not crash.

Quick contents: try/except, specific errors, else/finally,
               custom exceptions, chaining, retry, best practices
"""

# ══════════════ 1. BASIC TRY / EXCEPT ══════════════

# 👉 raise  = throw an error.
# 👉 except = catch it.


def exception_fn():
    raise Exception("Failed to call the exception fn")


try:
    exception_fn()
except Exception as err:
    print("Got an error message:", err)
# → Got an error message: Failed to call the exception fn

# ══════════════ 2. CATCH SPECIFIC ERRORS ══════════════

# 👉 Catch the NARROWEST error you expect. Avoid bare "except:".


def divide(a, b):
    return a / b


try:
    divide(10, 0)
except ZeroDivisionError as err:
    print("Can't divide by zero:", err)  # → Can't divide by zero: division by zero

# 👉 Catch several types with a tuple.
try:
    int("abc")
except (ValueError, TypeError) as err:
    print("Bad input:", err)
# → Bad input: invalid literal for int() with base 10: 'abc'

# 👉 Or handle each type separately.
try:
    {"a": 1}["b"]
except KeyError:
    print("missing key")  # → missing key
except (ValueError, TypeError):
    print("bad type")

# ══════════════ 3. else AND finally ══════════════

# 👉 else    → runs only if NO error happened.
# 👉 finally → runs ALWAYS (success, error, even return).

try:
    result = divide(10, 2)
except ZeroDivisionError:
    print("failed")
else:
    print("success:", result)  # → success: 5.0

try:
    divide(10, 0)
except ZeroDivisionError:
    print("failed")  # → failed
finally:
    print("cleanup")  # → cleanup

# 👉 finally runs BEFORE a return.


def demo():
    try:
        return "from try"
    finally:
        print("finally runs before return")


print(demo())
# → finally runs before return
# → from try

# ══════════════ 4. CUSTOM EXCEPTIONS ══════════════

# 👉 Subclass Exception to add your own fields and message.
# 👉 Call super().__init__(message) so str(err) works.


class LowAmountException(Exception):
    def __init__(self, balance: int, amount: int) -> None:
        super().__init__(f"You have {balance} balance, but you need {amount} amount")
        self.balance = balance
        self.amount = amount


def withdraw_amount(balance: int, amount: int):
    if balance < amount:
        raise LowAmountException(balance, amount)
    print("Payment successful")


try:
    withdraw_amount(2, 100)
except LowAmountException as err:
    print("Error:", err)
    # → Error: You have 2 balance, but you need 100 amount
    print("Short by:", err.amount - err.balance)  # → Short by: 98

# 👉 A custom base class lets callers catch a whole family of errors.

# class AppError(Exception): ...
# class NotFound(AppError): ...
# class PermissionDenied(AppError): ...
#
# except AppError:   # catches both NotFound and PermissionDenied

# ══════════════ 5. CHAINING AND RE-RAISING ══════════════

# 👉 raise new_error from old_error → keeps the original as __cause__.
# 👉 A bare "raise" inside except → re-raises the same error.


class ConfigError(Exception): ...


def load_config():
    try:
        int("not a number")
    except ValueError as err:
        raise ConfigError("config is invalid") from err


try:
    load_config()
except ConfigError as err:
    print("Error:", err)  # → Error: config is invalid
    print("Cause:", err.__cause__)
    # → Cause: invalid literal for int() with base 10: 'not a number'

# ══════════════ 6. RETRY LOGIC ══════════════

# 👉 Retry a few times, then raise a clear error that keeps the last cause.


def fetch_data(attempt: int):
    """Pretend the network is down — always fails."""
    raise ConnectionError(f"network down (attempt {attempt})")


def retry_fetch(max_retry=3):
    last_error = None

    for attempt in range(1, max_retry + 1):
        try:
            return fetch_data(attempt)
        except ConnectionError as err:
            last_error = err
            print(f"attempt {attempt} failed: {err}")

    # All attempts failed → raise clearer error, keep the original cause.
    raise RuntimeError("fetch failed after retries") from last_error


try:
    retry_fetch()
except RuntimeError as err:
    print("Error:", err)  # → Error: fetch failed after retries
    print("Cause:", err.__cause__)  # → Cause: network down (attempt 3)

# ══════════════ 7. BEST PRACTICES ══════════════

# - Catch specific exceptions, not bare "except:".
# - Don't swallow errors silently — log them or re-raise.
# - Use finally (or "with") for cleanup.
# - Use custom exceptions for your app's errors.
# - Use "raise ... from err" to keep the root cause.
# - ❌ Don't use exceptions for normal control flow.

# ❌ Bad: hides every error
# try:
#     do_stuff()
# except:
#     pass

# ✅ Good: only handles what it expects
# try:
#     do_stuff()
# except ValueError as err:
#     print("bad value:", err)

# ══════════════ 8. BONUS ══════════════

# 👉 contextlib.suppress: ignore one specific error cleanly.
from contextlib import suppress

with suppress(FileNotFoundError):
    open("missing.txt")  # no crash

# 👉 3.11+: ExceptionGroup bundles many errors; "except*" catches matches.
try:
    raise ExceptionGroup("boom", [ValueError("a"), TypeError("b")])
except* ValueError as eg:
    print("value errors:", eg.exceptions)  # → value errors: (ValueError('a'),)
except* TypeError as eg:
    print("type errors:", eg.exceptions)  # → type errors: (TypeError('b'),)
