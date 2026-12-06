"""
DECORATORS — plain-words notes

A decorator is a function that takes another function and returns a new one.

Quick contents: what it is, plain wrapper, wrapper with args, @wraps,
               decorator with arguments, class decorator
"""

# ══════════════ 1. WHAT IT REALLY IS ══════════════

# @my_decorator
# def hello(): ...
#
# is exactly the same as:
# hello = my_decorator(hello)
#
# So the name "hello" now points at whatever my_decorator returned.

# ══════════════ 2. A PLAIN WRAPPER ══════════════


def wrapper_fn(fn):
    print(f"Calling {fn.__name__}")
    fn()  # call it right now


def inner_fun():
    print("This is inner")


wrapper_fn(inner_fun)
# → Calling inner_fun
# → This is inner

# ══════════════ 3. WRAPPER THAT PASSES ARGUMENTS ══════════════

# 👉 To pass arguments through, the wrapper must RETURN a function.


def with_args(fn):
    def wrapper(*args, **kwargs):
        print(f"Calling {fn.__name__}")
        return fn(*args, **kwargs)

    return wrapper


def greet(name):
    print(f"Hello {name}")


greet = with_args(greet)
greet("Python")
# → Calling greet
# → Hello Python

# ══════════════ 4. DECORATOR SYNTAX ══════════════


def log(fn):
    print(f"Registering {fn.__name__}")
    return fn


@log
def cb():
    print("Inner function")


cb()
# → Registering cb
# → Inner function
# 👉 log runs ONCE, when cb is defined — not on every call.

# ══════════════ 5. @wraps ══════════════

# 👉 Without @wraps, the wrapper loses the original name and docstring.
from functools import wraps


def outer_fn(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        return fn(*args, **kwargs)

    return wrapper


@outer_fn
def greet_me(first_name, last_name=""):
    """Greet someone."""
    print(f"Hello {first_name} {last_name}")
    return "King"


print(greet_me("Python"))  # → Hello Python / King

# ══════════════ 6. DECORATOR WITH ARGUMENTS ══════════════

# 👉 Needs one extra layer: the outer function takes the decorator's arguments.


def repeat(times):
    def decorator(fn):
        def wrapper(*args, **kwargs):
            for i in range(times):
                fn(*args, i, **kwargs)

        return wrapper

    return decorator


@repeat(3)
def say_hello(name, time=0):
    print(f"{time} -- Hello {name}")


say_hello("Python")
# → 0 -- Hello Python
# → 1 -- Hello Python
# → 2 -- Hello Python

# ══════════════ 7. CLASS AS A DECORATOR ══════════════

from collections.abc import Callable


class CountCalls:
    def __init__(self, fn: Callable[[str, int], None]) -> None:
        self.fn = fn
        self.count = 0

    def __call__(self, *args, **kwargs) -> None:
        self.count += 1
        print(f"Call #{self.count}")
        return self.fn(*args, **kwargs)


@CountCalls
def greet_python(name: str, age: int):
    print(f"{name}, age {age}")


greet_python("John", 14)  # → Call #1 / John, age 14
greet_python("Charlie", 10)  # → Call #2 / Charlie, age 10
