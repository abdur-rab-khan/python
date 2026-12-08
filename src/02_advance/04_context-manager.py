"""
CONTEXT MANAGER — plain-words notes

A context manager sets something up, then ALWAYS cleans it up — even on error.
You use it with the "with" keyword.

Quick contents: the with block, class version, @contextmanager,
               try/finally, errors, gotchas, common uses
"""

# ══════════════ 1. HOW IT WORKS ══════════════

# with MyManager() as c:
#     ...
#
# 1. __enter__ runs. Its return value becomes "c".
# 2. The block runs.
# 3. __exit__ runs — even if the block raises an error.
#
# 👉 __exit__ returning True hides the error.
# 👉 Returning False (or None) lets the error through.

# ══════════════ 2. CLASS VERSION ══════════════


class ContextManager:
    def __enter__(self):
        print("Lock")
        return self  # this becomes "c"

    def __exit__(self, exc_type, exc_value, traceback):
        print("Release")
        return False  # don't hide errors


with ContextManager() as c:
    print("Working inside the block")
# → Lock
# → Working inside the block
# → Release

# ══════════════ 3. @contextmanager (the short way) ══════════════

# Instead of a class, write a normal generator function.
# Python builds __enter__ and __exit__ from it.
#
#   code BEFORE yield  → __enter__
#   the yielded value  → what "as c" gets
#   code AFTER yield   → __exit__
#
# 👉 Same behavior as the class above, with much less code.
# 👉 Same idea as a FastAPI DB session: create → yield → close.

from contextlib import contextmanager


@contextmanager
def context_manager():
    print("Lock")  # __enter__
    try:
        yield "resource"  # becomes "c"
    finally:
        print("Release")  # __exit__ — always runs


with context_manager() as c:
    print("Working inside the block")
# → Lock
# → Working inside the block
# → Release

# ══════════════ 4. WHY try / finally ══════════════

# If the block raises, the code after yield is skipped.
# Wrap yield in try/finally so cleanup ALWAYS runs.


@contextmanager
def open_thing():
    print("setup")
    try:
        yield "resource"
    finally:
        print("cleanup")


try:
    with open_thing() as x:
        raise ValueError("boom")
except ValueError as e:
    print("Got:", e)
# → setup
# → cleanup
# → Got: boom   (cleanup ran, then the error still came through)

# ══════════════ 5. ERRORS PASS THROUGH THE yield ══════════════

# An error in the block is thrown AT the yield line.
# So you can catch it there — like __exit__ returning True.


@contextmanager
def swallow():
    try:
        yield
    except ValueError:
        print("caught it, ignoring")


with swallow():
    raise ValueError("bad")
# → caught it, ignoring

# ══════════════ 6. GOTCHAS ══════════════

# - yield exactly once (0 or 2 → RuntimeError)
# - one-shot: one "with" per object (call the function again for a new one)
# - lazy: setup runs on "with", not when you call the function
# - always use try/finally if cleanup must happen on errors

# ══════════════ 7. COMMON USES ══════════════

# timer, DB session, lock, temp setting, log around a block
