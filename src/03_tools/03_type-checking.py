"""
TYPE CHECKING — plain-words notes

A type checker reads your type hints and warns when they don't match.

Quick contents: mypy, pyright, pyrefly, ty, type hints, automation
"""

# ══════════════ 1. IMPORTANT COMMANDS ══════════════

# mypy:
#   uv add --dev mypy
#   mypy .                check all files
#   mypy --strict .       very strict mode
#
# pyright:
#   uv add --dev pyright
#   pyright               check the project
#
# pyrefly:
#   uv add --dev pyrefly
#   pyrefly init          create config (copies mypy/pyright settings)
#   pyrefly check         check the project
#   pyrefly infer         write type hints into files automatically
#
# ty:
#   uvx ty check          run without installing
#   uv add --dev ty       install in the project
#   ty check              check the project

# ══════════════ 2. TYPE HINTS YOU SHOULD KNOW ══════════════

# def greet(name: str) -> str:   hints for input and output
# list[int], dict[str, int]      use built-in types, not typing.List
# int | None                     number or None (better than Optional)
# Any                            means "skip checking" — use as little as possible
# # type: ignore                 skip one line

# ══════════════ 3. RUN IT AUTOMATICALLY ══════════════

# Editor: use ONE checker, so you don't get double errors.
#
# CI:
#   ruff check .
#   ruff format --check .
#   mypy .        # or: pyrefly check / pyright / ty check
