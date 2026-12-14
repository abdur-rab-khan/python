"""
PYTEST CLI OPTIONS — plain-words notes

How to choose which tests run from the command line.
Quick contents: run a whole file, run one test, run one class method, filter by keyword
"""

# ══════════════ 1. RUN ALL TESTS IN ONE FILE ══════════════

# 👉 Give pytest the file path.
# 👉 Every test inside the file runs.
# uv run pytest tests/<file_name>.py

# ══════════════ 2. RUN ONE TEST FUNCTION ══════════════

# 👉 Add `::<test_function_name>` after the file path.
# uv run pytest tests/<file_name>.py::<test_function_name>

# ══════════════ 3. RUN ONE METHOD OF A TEST CLASS ══════════════

# 👉 Add `::<TestClassName>::<test_method_name>` after the file path.
# 👉 The class name starts with "Test", the method name starts with "test_".
# uv run pytest tests/<file_name>.py::<TestClassName>::<test_method_name>

# ══════════════ 4. FILTER BY KEYWORD (-k) ══════════════

# 👉 -k runs only tests whose name matches the keyword.
# 👉 The match is a substring, so -k login also picks test_login_ok.
# uv run pytest -k <keyword>
