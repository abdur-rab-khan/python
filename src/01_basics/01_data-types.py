"""
DATA TYPES — plain-words notes

The core types you use every day.
Mutable (can change):   list, dict, set
Immutable (can't change): number, string, tuple

Quick contents: variables, numbers, strings, lists, comprehensions,
               dicts, sets, tuples, == vs is
"""

# ══════════════ 1. VARIABLES ══════════════

# No keyword needed. Just name = value.
var1 = 50

# := (walrus) creates a variable and returns its value in one step.
# Useful inside if / while.
# while (var2 := input("Enter: ")) != "":
#     print("You typed:", var2)

# 👉 "==" compares values. "is" asks "same object in memory?".
print([1, 2] == [1, 2])  # → True
print([1, 2] is [1, 2])  # → False

# ══════════════ 2. NUMBERS ══════════════

# Numbers are immutable. Assigning creates a NEW object.
x = 20
y = 50

a = 20
b = a
a = 50

# 👉 a = 50 points "a" at a new number. b still points at 20.
print(a)  # → 50
print(b)  # → 20

print("Multiplication:", x * y)  # → Multiplication: 1000

# ** is power
print("Square of 4:", 4**2)  # → Square of 4: 16

# ❌ No hoisting like JS "var". Define before use.
# print(z)
# z = 90   # this errors

# String * number repeats the string (it does NOT auto-convert like JS).
string_num = "50"
print(string_num * 2)  # → 5050
print(int(string_num) * 2)  # → 100  (int() converts "50" to 50)

# type() tells you what something is
print(type(string_num))  # → <class 'str'>
print(type(string_num) == str)  # → True

# ord() gives the ASCII code of a character
print("ASCII of a:", ord("a"))  # → ASCII of a: 97

# ══════════════ 3. STRINGS ══════════════

# '' and "" both work the same.
singleStr = "Hello Python"
doubleStr = "Hello String"
print(singleStr + doubleStr)  # → Hello PythonHello String

# \ is for escapes: \t tab, \n new line, \" quote
str1 = 'C:\t Hello "Python", how are you!'
print(str1)

# r"" (raw string) keeps backslashes as-is, no escapes.
str2 = r"C:\home\name\t\x"
print(str2)  # → C:\home\name\t\x

# * repeats, + joins
print("Hello " * 3 + "Python")  # → Hello Hello Hello Python

name = "Python"

# Indexing starts at 0
print(name[0])  # → P

# Slicing name[start:end] — "end" is NOT included
print(name[0:2])  # → Py
print(name[2:4])  # → th
print(name[:2])  # → Py   (start defaults to 0)
print(name[2:])  # → thon (end defaults to last)
print(name[-1])  # → n    (last char)
print(name[-2])  # → o    (second last char)

print("Size:", len(name))  # → Size: 6

print("123".isalnum())  # → True
print("abc".isalpha())  # → True

# ══════════════ 4. LISTS ══════════════

# Lists are mutable. Two names can point to the SAME list.
list_a = [1, 2, 3, 4]
list_b = list_a

print(list_a)  # → [1, 2, 3, 4]
list_a[0] = 10
print(list_b)  # → [10, 2, 3, 4]  (same list!)

# 👉 Reassigning list_a makes a NEW list. list_b keeps the old one.
list_a = [100, 200, 300, 400]
print(list_a)  # → [100, 200, 300, 400]
print(list_b)  # → [10, 2, 3, 4]

squares: list[int] = [2, 4, 8, 16, 32]
cubes: list[int] = [1, 8, 27, 65, 25]

# Indexing, slicing, + and * work like strings.
print(squares[0])  # → 2
print(squares[1:3])  # → [4, 8]
print(squares[1:])  # → [4, 8, 16, 32]
print(squares + cubes)  # → [2, 4, 8, 16, 32, 1, 8, 27, 65, 25]
print(squares * 2)  # → [2, 4, 8, 16, 32, 2, 4, 8, 16, 32]

# Common methods
squares.append(2**6)  # add ONE item to the end
squares.extend((11, 22, 33))  # add MANY items (list, tuple, set...)
squares.extend({1000, 2000, 3000})
print(squares)

squares.pop()  # remove last item (or by index) — ❌ IndexError if missing
squares.remove(3000)  # remove first match by value — ❌ ValueError if missing
squares.sort(reverse=False)  # small → large (True for large → small)

squares_string = " - ".join(str(num) for num in squares)
print(squares_string)  # → 2 - 4 - 8 - 11 - 16 - 22 - 32 - 33 - 64 - 1000

# 👉 copy() = shallow copy — inner objects are still shared.
# 👉 deepcopy() = full independent copy.
from copy import deepcopy

sqr_copy = squares.copy()
sqr_deepcopy = deepcopy(squares)

# ══════════════ 5. LIST COMPREHENSION ══════════════

# Build a new list from an iterable in one line.
sqr = [num**2 for num in range(2, 11)]
print(sqr)  # → [4, 9, 16, 25, 36, 49, 64, 81, 100]

# Nested comprehension = nested loops, written left to right.
num1 = [1, 2, 3]
num2 = [2, 1, 4]
nested_list = [(x, y) for x in num1 if x != 3 for y in num2 if x != y]
print(nested_list)  # → [(1, 2), (1, 4), (2, 1), (2, 4)]

# Transpose a matrix
matrix = [
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12],
]
print([[row[i] for row in matrix] for i in range(len(matrix[0]))])
# → [[1, 5, 9], [2, 6, 10], [3, 7, 11], [4, 8, 12]]

# enumerate() gives index + value together
for i, value in enumerate(["Hello", "World", "Python"]):
    print(f"{i}: {value}")

# ══════════════ 6. DICTS ══════════════

# Key → value pairs. Keys must be immutable (number, string, tuple).
my_dict = {
    "name": "Python",
    "age": 35,
    "released_at": {"date": 21, "month": "February", "year": 1991},
    ("key1", "key2", "key3"): "Tuple type",
}

print(my_dict.keys())
print(my_dict.values())
print(my_dict.get("name"))  # → Python
print(my_dict[("key1", "key2", "key3")])  # → Tuple type

# items() gives key + value together
for key, value in my_dict.items():
    print(f"{key} = {value}")

my_dict.update({"name": "Python3"})

# ══════════════ 7. SETS ══════════════

# Unordered, no duplicates. Great for fast membership checks.
bucket = {"apple", "orange", "pears"}
print("apple" in bucket)  # → True  (O(1) lookup)

# ══════════════ 8. TUPLES ══════════════

# Immutable, so safe to use as dict keys.
tup1 = "a", "b", "c", "d"  # parentheses not needed
tup2 = ("a", "b", "c", "d")  # same thing
print(tup1)  # → ('a', 'b', 'c', 'd')

# ❌ tup1[0] = "55"  → error, tuples can't change

# Packing: collect values into one tuple
a, b, c, d = 55, 66, 88, [1, 2, 3, 4]
abc_pack = a, b, c, d

# 👉 Changing a number doesn't affect the tuple (it's a new object).
# 👉 Changing the list inside DOES show up (the tuple holds that same list).
a = 44
d[0] = 88
print(abc_pack)  # → (55, 66, 88, [88, 2, 3, 4])

# Unpacking: split a tuple back into variables
a1, b2, c2, d2 = abc_pack
print(a1, b2, c2, d2)  # → 55 66 88 [88, 2, 3, 4]
