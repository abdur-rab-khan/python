"""
FUNCTIONS — plain-words notes

Group code into a reusable block.
Functions can have defaults, take many arguments, and return other functions.

Quick contents: def, default arguments, closures, LEGB lookup,
               global/nonlocal, *args, **kwargs, unpacking
"""

# ══════════════ 1. BASIC FUNCTION ══════════════

def greet() -> None:
    """Say hello."""
    print("Hello Python")


greet()  # → Hello Python

# ══════════════ 2. ARGUMENTS AND DEFAULTS ══════════════

# 👉 Default values are created ONCE when the function is defined and
#    shared across every call.
# ❌ Never use a mutable default (like []) — every call reuses that same list.
def greet_person(name: str, fav_lang: str = "C++") -> None:
    print(f"Hello {name}, fav language: {fav_lang}")


greet_person("Charlie", "Python")  # → Hello Charlie, fav language: Python

# 👉 Passing by name means order doesn't matter.
greet_person(fav_lang="C++", name="John")  # → Hello John, fav language: C++

# ══════════════ 3. CLOSURE ══════════════

# An inner function that remembers values from the outer function.
def power(n: int):
    def calc(num: int):
        return num**n

    return calc


square = power(2)
print(square(2))  # → 4
print(square(3))  # → 9
print(square(4))  # → 16

# ══════════════ 4. VARIABLE LOOKUP (LEGB) ══════════════

# Python looks for a name in this order:
#   1. Local     — inside the current function
#   2. Enclosing — the outer function (if this is a closure)
#   3. Global    — module level
#   4. Built-in  — print, len, etc.

name = "Python"


def no_name_fn():
    # 👉 Assigning here creates a NEW local variable. It does not touch the global.
    name = "C++"
    print(name)  # → C++


no_name_fn()
print(name)  # → Python

# 👉 Want to change the real global? Use "global".
# 👉 Want to change the outer function's variable? Use "nonlocal".
def change_global():
    global name
    name = "Java"


change_global()
print(name)  # → Java


def outer():
    count = 0

    def inner():
        nonlocal count
        count += 1
        return count

    return inner


# ══════════════ 5. *ARGS AND **KWARGS ══════════════

# *args   → extra positional arguments as a tuple
# **kwargs → extra keyword arguments as a dict
def show(name, *args, **kwargs):
    print("Name:", name)
    print("Args:", args)
    print("Kwargs:", kwargs)


show("John", 2, 3, 4, fav_lang="Python", age=35)
# → Name: John
# → Args: (2, 3, 4)
# → Kwargs: {'fav_lang': 'Python', 'age': 35}

# ══════════════ 6. UNPACKING ══════════════

# * spreads a list/tuple, ** spreads a dict.
list1 = [1, 2, 3]
list2 = [11, 22, 33, *list1]
print(list2)  # → [11, 22, 33, 1, 2, 3]

dict1 = {"fav_lang": "Python", "age": 25}
dict2 = {"age": 35}
print({**dict1, **dict2})  # → {'fav_lang': 'Python', 'age': 35}
