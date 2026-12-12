"""
LOGGING — plain-words notes

logging records what your program is doing, at different levels.
Better than print() because you control the level, format, and destination.

Quick contents: basicConfig, levels, module logger, handlers,
               formatters, filters, the log flow, gotchas
"""

import logging
import sys
from pathlib import Path

# ══════════════ 1. SETUP ONCE (basicConfig) ══════════════

# 👉 Call basicConfig ONCE, at the start of the app.
# 👉 It configures the ROOT logger (adds a console handler + format).

logging.basicConfig(
    level=logging.INFO,  # tell about INFO and above (DEBUG is dropped)
    # filename="hello.log",  # write straight to a file
    # filemode="w",          # "a" append (default), "w" overwrite
    datefmt="%d/%m/%Y %I:%M:%S %p",
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)

# 👉 What thing will be included if select level:
#    1. DEBUG → all messages
#    2. INFO → INFO, WARNING, ERROR, CRITICAL
#    3. WARNING → WARNING, ERROR, CRITICAL
#    4. ERROR → ERROR, CRITICAL
#    5. CRITICAL → CRITICAL only

# 👉 Meaning of each level:
#   DEBUG    → fine details, only while debugging -> logging.debug("Query returned 42 rows")
#   INFO     → normal events -> logging.info("User logged in")
#   WARNING  → something looks off -> logging.warning("Disk space low")
#   ERROR    → something failed -> logging.error("File not found")
#   CRITICAL → app cannot continue -> logging.critical("Database unavailable")

# 👉 Format fields:
#   asctime   → time of the log
#   levelname → DEBUG / INFO / WARNING / ERROR / CRITICAL
#   name      → logger name (usually the module)
#   message   → the actual text
#   lineno    → line number in the source code
#   funcName  → function name

# ══════════════ 2. LOG LEVELS ══════════════

# 👉 Lower number = MORE verbose (not more important).
#   DEBUG    (10) → fine details, only while debugging
#   INFO     (20) → normal events
#   WARNING  (30) → something looks off
#   ERROR    (40) → something failed
#   CRITICAL (50) → app cannot continue
#
# 👉 level=INFO means INFO and above are shown; DEBUG is dropped.

logging.info(msg="Hello world")
logging.error("It's an error what just happend??")
logging.debug("Time to debug bro")  # ❌ dropped, level is INFO

# ══════════════ 3. MODULE LOGGER ══════════════

# 👉 In each module, get your own logger named after the module.
# 👉 __name__ is the file name (e.g. "__main__", "app.users").
logger = logging.getLogger(__name__)
logger.info("Log is coming from module level")

# 👉 getLogger("x") always returns the SAME logger for the same name.
# 👉 Dotted names build a TREE: "app.users" → child of "app" → child of root ("").

# ══════════════ 4. HANDLERS ══════════════

# 👉 A handler decides WHERE a log goes: console, file, email...
# 👉 One logger can have MANY handlers, so one message can go many places.
#   StreamHandler        → console
#   FileHandler          → file
#   RotatingFileHandler  → file, rotates when it gets too big
#   TimedRotatingHandler → file, rotates on a schedule

logger2 = logging.getLogger(__name__ + " 2")
logger2.setLevel(logging.DEBUG)

console = logging.StreamHandler(sys.stderr)
console.setLevel(logging.DEBUG)
logger2.addHandler(console)

file_handler = logging.FileHandler(
    filename=f"{Path(__file__).parent}/hello.log", mode="a"
)
file_handler.setLevel(logging.ERROR)
logger2.addHandler(file_handler)

# ══════════════ 5. FORMATTERS ══════════════

# 👉 A formatter controls the TEXT of each line.
# 👉 Attach it to a handler. (basicConfig already set one for the root.)

formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")
console.setFormatter(formatter)
file_handler.setFormatter(formatter)

# ══════════════ 6. FILTERS ══════════════

# 👉 A filter decides WHICH records pass. Return False to drop one.
# 👉 You can attach it to a logger or a handler.


def only_errors(record: logging.LogRecord) -> bool:
    return record.levelno >= logging.ERROR


file_handler.addFilter(only_errors)

# ══════════════ 7. PUT IT TOGETHER ══════════════


# 👉 Without this, child records ALSO go to the root handler → duplicates.
logger2.propagate = False

logger2.debug("Hello from debugging in logger 2")  # console only
logger2.warning("Hey, getting an warning from logger 2")  # console only
logger2.error("Hey, getting an error from logger2")  # console + file

# 👉 Inside an except block, use logger.exception() to include the traceback.
try:
    1 / 0
except ZeroDivisionError:
    logger.exception("math failed")

# ══════════════ 8. THE LOG FLOW ══════════════

# logger.info("msg")
#   1. Is the logger's level low enough? If not → stop.
#   2. Build a LogRecord (name, level, message, time...).
#   3. Send it to the handlers:
#        a. the logger's own handlers
#        b. then parent loggers' handlers (propagate=True by default)
#      Each handler:
#        - checks its own level
#        - runs its filters
#        - formats the record
#        - emits it (console / file / ...)

# ══════════════ 9. GOTCHAS ══════════════

# - Call basicConfig ONCE. A second call does nothing (root already has handlers).
# - propagate=True (default) + a handler on a parent = duplicate lines.
# - Setting a handler's level does NOT limit the logger itself:
#     logger level first, then handler level, then filter.
# - ❌ Don't use print() for real apps; use logging.
