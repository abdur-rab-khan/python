"""
SCOPES — plain-words notes

Where Python looks for a name, and how long that name lives.

Python checks 4 scopes in order (LEGB):
    1. Local
    2. Enclosing
    3. Global
    4. Built-in

Quick contents: local, enclosing, global, built-in, global/nonlocal
"""

# ══════════════ 1. LOCAL SCOPE ══════════════

# Created when a function is called. Dies when it ends.
# You can READ a global variable inside a function.
# But ASSIGNING to the name creates a new local variable.
# Use "global" to change the real global.


# ══════════════ 2. ENCLOSING SCOPE ══════════════

# The outer function that wraps an inner function.
# The inner function can read the outer's variables.
# Use "nonlocal" to change them.
# If the inner function keeps them alive, that's a closure.


# ══════════════ 3. GLOBAL SCOPE ══════════════

# The module level. Every file gets its own global names.
# Functions can read globals.
# Use "global" to assign to them from inside a function.


# ══════════════ 4. BUILT-IN SCOPE ══════════════

# Names Python gives you: print, len, abs, int, str, ...
# Created when the interpreter starts, alive for the whole run.

# 👉 Namespace = a mapping of names → objects.
# 👉 Scope = the rules that decide where Python looks for a name.
