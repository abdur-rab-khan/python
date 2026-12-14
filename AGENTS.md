# Python Notes — Formatting Guide for Agents

## Purpose

These are personal learning notes written while learning Python.
Every note must be **so simple that it can be understood just by reading it** —
short sentences, plain words, one idea per line, real output shown inline.

When asked to "format" or "clean up" a note file, rewrite it into the exact
format below without dropping any topic the user already covered.

## Scope

- **In scope:** `src/01_basics/`, `src/02_advance/`, `src/03_tools/`
- **Do NOT touch:** `src/04_dsa/` (unless the user explicitly asks)
- **Only edit if asked:** `src/03_tools/fast-api/core/fastapi.md` (long-form
  hand-maintained doc)
- **Not notes:** generated artifacts like `hello.log`, `__pycache__/`, `.venv/`

## Two kinds of note files

1. **Runnable code notes** — code + comments. Keep the code runnable and keep
   it intact; only the comments change. Example: `01_data-types.py`,
   `02_decorator.py`, `07_exception-handling.py`.
2. **Cheatsheet files** — only docstring/comments (commands, settings).
   Example: `01_package-manager.py`, `02_formatting-linting.py`,
   `03_type-checking.py`.

## The Skeleton

Every note file follows this shape:

```py
"""
TOPIC NAME — plain-words notes

2–3 line summary in simple English.
Quick contents: section 1, section 2, section 3
"""

# ══════════════ 1. SECTION NAME ══════════════

code example

# 👉 one simple point (1–2 lines max)
# ❌ a mistake or gotcha to avoid
print(...)  # → the actual output

# ══════════════ 2. NEXT SECTION ══════════════
```

## Marker Rules

Use only these markers, always with the same meaning:

| Marker | Meaning |
|---|---|
| `# ══════════════ N. TITLE ══════════════` | Section heading (numbered, in order) |
| `# 👉` | One plain-English point. Max 1–2 lines. |
| `# ❌` | Common mistake / gotcha / thing that errors |
| `# →` | Real output, placed after the code or `print()` that produces it |

Rules:

- Put the comment directly above or beside the code it explains.
- `# →` outputs must match what the code **actually** prints.
  Run the file (or reason it out carefully) and correct the comment if needed.
- Do not leave old markers like `🟡`, `⭕`, `<----> END <---->`, `..` or
  long `<---------- ... ---------->` dividers.
- Inside the top docstring, keep a `Quick contents:` line listing the sections.

## Writing Rules

**Do:**

- Use short sentences and plain words.
- One idea per line.
- Use `→` for outputs and `❌` for gotchas (not words like "Note that...").
- Explain the concept first, then show code, then show output.
- When comparing to another language (e.g. JS), say it in one short line.
- Keep all topics the user wrote. Reorder into the skeleton if needed.

**Don't:**

- Don't write long run-on sentences or multi-clause "It's because of..." lines.
- Don't use filler words, slang, or motivational text.
- Don't delete code or topics just to make the file shorter.
- Don't invent features or change behavior of the code.
- Don't change the filename or split one note into multiple files.

**Fix obvious bugs** when you see them (wrong output comment, broken f-string,
unreachable code, off-by-one), then **tell the user what you fixed**.

## Before / After

Before (the user's raw style):

```py
# 👉 It's because of, after redeclaring a with 50 for 50 python creates new memory block and b will still point to that memory block where "a = 20"
```

After:

```py
# 👉 a = 50 points "a" at a new number. b still points at the old 20.
```

Before:

```py
# 🟡 <-------------------> FILE HANDLING <-------------------> 🟡
# 👉 To open a file for "reading" and "writing" we use "open(path, mode)" function
```

After:

```py
# ══════════════ 1. OPEN A FILE ══════════════

# 👉 open(path, mode) opens a file.
```

## Example: a finished section

```py
# ══════════════ 1. WHAT A FOR LOOP DOES ══════════════

# for x in obj:
#   1. calls iter(obj) once → gets an iterator
#   2. calls next(iterator) again and again
#   3. stops when next() raises StopIteration

# ══════════════ 2. GENERATORS (yield) ══════════════

# A function with "yield" is a generator. It writes an iterator for you.
# It PAUSES at each yield and resumes on the next next().

def count_up_to(n: int):
    i = 1
    while i <= n:
        yield i  # pause here, hand out one value
        i += 1   # resume here next time

for num in count_up_to(5):
    print(num)  # → 1 2 3 4 5

# 👉 A generator IS an iterator: it already has __iter__ and __next__.
# ❌ next(gen) after the last item → StopIteration
```

## Checklist Before Finishing

- [ ] Top docstring has title, summary, and `Quick contents:`
- [ ] Every section has the `═══ N. TITLE ═══` heading, numbered in order
- [ ] Only `👉`, `❌`, `→` markers are used (no old `🟡` / `<---->` style)
- [ ] Every `# →` matches real output
- [ ] No topic from the original note was dropped
- [ ] Simple, short sentences throughout
- [ ] Code is unchanged in behavior (unless a bug was fixed and reported)
- [ ] Runnable files were actually run; cheatsheet files compile-checked
- [ ] `04_dsa/` and unrelated files were not touched
