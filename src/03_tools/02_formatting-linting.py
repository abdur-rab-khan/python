"""
RUFF — plain-words notes

Ruff finds mistakes (linting) and makes code neat (formatting).
It replaces flake8, isort, black, and more.

Quick contents: install, lint, format, settings, extra commands, automation
"""

# ══════════════ 1. INSTALL ══════════════

# uv add --dev ruff             add to the project with uv
# python -m pip install ruff    install with pip
# uv tool install ruff          install once, use everywhere
# uvx ruff check .              run without installing
# ruff --version                check the version

# ══════════════ 2. LINTING (find problems) ══════════════

# Finds unused imports, unused variables, bad habits.
#
# ruff check .                  check everything in this folder
# ruff check <file.py>          check one file
# ruff check --fix .            auto-fix what it can
# ruff check --diff .           show changes without applying them
# ruff check --watch .          re-check on every file change
# ruff check --statistics .     count each problem
# ruff check --select I .       check only some rules (here: import order)
# ruff check --unsafe-fixes --fix .   also apply risky fixes (review after)

# ══════════════ 3. FORMATTING (make it neat) ══════════════

# Fixes spaces, quotes, line breaks. Output is close to Black.
#
# ruff format .             format everything
# ruff format <file.py>     format one file
# ruff format --check .     check only, no changes (good for CI)
# ruff format --diff .      show what would change
#
# 👉 Best order: fix first, then format.
# ruff check --fix . && ruff format .

# ══════════════ 4. SETTINGS (pyproject.toml) ══════════════

# [tool.ruff]
# line-length = 88
# target-version = "py312"
#
# [tool.ruff.lint]
# select = ["E", "W", "F", "I", "UP", "B", "SIM", "RUF"]
# ignore = ["E501"]          # formatter already handles line length
#
# [tool.ruff.format]
# quote-style = "double"
#
# 👉 What the rule letters mean:
#   E, W  → basic style errors and warnings
#   F     → real mistakes, like unused imports
#   I     → import order (like isort)
#   UP    → update old code to new Python style
#   B     → likely bugs
#   SIM   → make code simpler
#   RUF   → Ruff's own rules

# ══════════════ 5. EXTRA COMMANDS ══════════════

# ruff rule <code>      explain one rule (example: ruff rule F401)
# ruff linter           list all rule groups
# ruff config           show all settings you can use
# ruff clean            delete Ruff's cache
# # noqa: F401          skip a rule on one line
# ruff check --add-noqa .   add noqa comments to all current problems

# ══════════════ 6. RUN IT AUTOMATICALLY ══════════════

# Editor (VS Code):
#   1. install the "Ruff" extension
#   2. set it as the default formatter for Python
#   3. turn off old flake8, pylint, and Black settings
#
# Pre-commit (runs before every commit):
#   repos:
#     - repo: https://github.com/astral-sh/ruff-pre-commit
#       rev: <version>
#       hooks:
#         - id: ruff
#           args: [--fix]
#         - id: ruff-format
#
# CI (GitHub Actions or any other):
#   ruff check .
#   ruff format --check .

# ══════════════ 7. TYPE CHECKING (a different job) ══════════════

# 👉 Ruff does NOT check types. Use a separate tool:
#   mypy .          popular, older type checker
#   pyright         fast, used in many editors
#   uvx ty check    newer checker from the Ruff team
