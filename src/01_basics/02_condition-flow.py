"""
CONDITION FLOW — plain-words notes

How Python makes decisions and repeats work: if, match, for, while.

Quick contents: if/elif/else, and/or/not, match, for, zip, while, enumerate
"""

# ══════════════ 1. IF / ELIF / ELSE ══════════════

a = 55
b = 66

if a == b:
    print("a and b are same")
elif a > b:
    print("a is greater")
else:
    print("a is smaller")  # → a is smaller

# 👉 Use "and", "or", "not" instead of &&, ||, !
is_true = True

if is_true and a < b:
    print("matched")  # → matched

if not is_true or a != b:
    print("is_true is false, or a != b")  # → prints

# ══════════════ 2. MATCH (like switch) ══════════════

# day = input("Enter day number: ")
# match int(day):
#     case 1:
#         print("Monday")
#     case 2:
#         print("Tuesday")
#     case 3:
#         print("Wednesday")
#     case _:
#         print("Not handled")   # _ = default

# ══════════════ 3. FOR LOOP ══════════════

# range(start, end, step) — "end" is NOT included.
# reversed() flips the order.
for i in reversed(range(1, 11)):
    print(i, end=" ")  # → 10 9 8 7 6 5 4 3 2 1
print()

# zip() pairs items from two lists
questions = ["name", "quest", "favorite color"]
answers = ["lancelot", "the holy grail", "blue"]

for q, a in zip(questions, answers):
    print(f"{q} → {a}")

# ══════════════ 4. WHILE LOOP ══════════════

i = 5
while i >= 0:
    print(i, end=" ")  # → 5 4 3 2 1 0
    i -= 1
print()

# ══════════════ 5. LOOPING OVER COLLECTIONS ══════════════

# List: items only
for val in ["apple", "banana", "mango"]:
    print(val, end=" ")  # → apple banana mango
print()

# List: index + item
for idx, val in enumerate(["apple", "banana", "mango"]):
    print(f"{idx}: {val}")

# Dict: keys only
dict1 = {"name": "Python", "age": 35}
for key in dict1:
    print(key)  # → name, then age

# Dict: key + value together
for key, val in dict1.items():
    print(f"{key} = {val}")
