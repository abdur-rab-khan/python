"""
CONTEXT MANAGER — plain-words notes

A context manager sets something up, then ALWAYS cleans it up — even on error.
You use it with the "with" keyword.

Quick contents: __enter__, __exit__, the with block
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
