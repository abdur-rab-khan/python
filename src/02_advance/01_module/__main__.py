"""
MODULES AND PACKAGES — plain-words notes

A module is one .py file. A package is a folder of modules.
This folder is a small package that shows how imports work.

Quick contents: modules, import styles, dir(), import search,
               packages, __init__.py, __all__, running packages,
               absolute vs relative imports, __main__
"""

# ══════════════ 1. WHAT A MODULE IS ══════════════

# A module is just a .py file.
# Each module gets its own namespace (its own global scope).
# "import" gives you access to that namespace.
#
# 👉 This file is the package entry point: __main__.py

# ══════════════ 2. IMPORT STYLES ══════════════

# import routes.a                  → routes.a.greetFn()
# from routes import a             → a.greetFn()
# from routes.a import greetFn     → greetFn()
# import routes.a as r             → r.greetFn()
#
# 👉 "import x" keeps the module; reach names with x.name.
# 👉 "from x import y" pulls one name out of the module.
# 👉 "as" gives it a shorter name.

from routes import a, b

a.greetFn()  # → Hello Python! I'm from routes/a.py
b.greetFn()  # → Hello Python! I'm from routes/b.py

# ══════════════ 3. dir() ══════════════

# dir() lists the names in the current namespace.
# dir(module) lists what a module exposes.
print(dir())
# 👉 You will see variables, functions, imported modules, and dunders.

# ══════════════ 4. WHERE PYTHON LOOKS FOR IMPORTS ══════════════

# Python checks, in order:
#   1. Built-in modules (sys, os, ...)
#   2. Folders in sys.path:
#        - the script's folder (or cwd when using -m)
#        - installed packages
#        - PYTHONPATH
#
# 👉 "from routes import a" works when you run from inside this
#    01_module folder, because that folder is on sys.path.

import sys

print(sys.path[0])  # → the folder Python searched first

# ══════════════ 5. WHAT A PACKAGE IS ══════════════

# A package is a folder you can import, like "routes".
# It can hold modules (a.py, b.py) and sub-packages (utils/helper/).
#
# 👉 "__init__.py" is what makes a folder a package.
#    (Modern Python also has namespace packages, but __init__.py is the safe rule.)

# ══════════════ 6. __init__.py AND __all__ ══════════════

# __init__.py runs once, when the package is first imported.
# Use it to set up the package or re-export names.
#
# __all__ lists what "from package import *" should include:
#
#   __all__ = ["a", "b"]
#
# 👉 Without __all__, "*" imports every public name.

# ══════════════ 7. RUNNING A MODULE OR PACKAGE ══════════════

# python -m package.module     run a module inside a package
# python -m package            run package/__main__.py
# python path/to/folder        also runs folder/__main__.py
#
# 👉 This file is 01_module/__main__.py, so:
#      cd src/02_advance/01_module
#      python .
#    (works because "routes" is importable from that folder)
#
# 👉 To run "python -m 01_module" from src/02_advance, the import
#    would need to be relative:  from .routes import a, b

# ══════════════ 8. ABSOLUTE VS RELATIVE IMPORTS ══════════════

# Absolute:  from routes import a       (found on sys.path)
# Relative:  from .routes import a      (from this package)
#            from ..utils import b       (go up one package)
#
# 👉 Use absolute imports in apps.
# 👉 Use relative imports inside a package run with -m.

# ══════════════ 9. if __name__ == "__main__" ══════════════

# Run directly  → __name__ is "__main__"
# Imported      → __name__ is the module name
#
# 👉 This guard runs code only when the file is the entry point.


def main():
    print("Running 01_module successfully")


if __name__ == "__main__":
    main()
