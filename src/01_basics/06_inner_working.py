"""
PYTHON INNER WORKING — plain-words notes

How Python runs a file and manages memory.

Flow: script → bytecode (.pyc) → Python Virtual Machine → output

Quick contents: bytecode, PVM, interpreter vs compiler,
               references, garbage collection, mutable vs immutable
"""

# ══════════════ 1. HOW A SCRIPT RUNS ══════════════

# 1. You run: python hello.py
# 2. Python compiles it to BYTECODE (fast, not human-readable)
# 3. The PVM (Python Virtual Machine) runs the bytecode
# 4. print() shows the output

# 👉 .pyc files are cached bytecode. Only used when a file is IMPORTED.
# 👉 Running a file directly does not reuse its .pyc.

# ══════════════ 2. THE PVM ══════════════

# A stack-based virtual machine written in C.
# It is the "interpreter" part of Python.
# Handles memory, garbage collection, exceptions, and the GIL.

# 👉 CPython is the default implementation.
# 👉 Others: PyPy (fast), Jython (Java), IronPython (.NET).

# ══════════════ 3. INTERPRETER VS COMPILER ══════════════

# Compiler:
#   - Reads ALL code at once, produces machine code.
#   - Fast to run, but you must compile before every change.
#   - C, C++, Java.
#
# Interpreter:
#   - Runs line by line, no build step.
#   - Slower to run, great for scripting and debugging.
#   - Python, Ruby.

# ══════════════ 4. VARIABLES ARE REFERENCES ══════════════

# A variable is just a NAME pointing at an object in memory.
# Each object keeps a ref_count: how many names point to it.
# When the count hits 0, the garbage collector frees the memory.

# 👉 sys.getrefcount(x) shows references + 1 (the argument itself counts).
import sys

x = 10
print(sys.getrefcount(x))

# 👉 a = a + 5 does NOT change the old number.
#    It creates a new object and moves the name to it.

# ══════════════ 5. MUTABLE VS IMMUTABLE ══════════════

# Mutable   → can change in place: list, dict, set
# Immutable → cannot change:        int, str, tuple

# Mutable example
a = [1, 2, 3]
b = a  # both names point at the SAME list
a[0] = 11  # changes the list itself
print(b)  # → [11, 2, 3]

# Immutable example
c = 5
d = c  # both point at the same 5
c = 10  # c moves to a NEW 10, d stays on 5
print(d)  # → 5
