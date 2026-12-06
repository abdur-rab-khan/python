"""
LIFESPAN — plain-words notes

A lifespan function runs code on startup and on shutdown.

Quick contents: startup, yield, shutdown
"""

# ══════════════ 1. HOW IT WORKS ══════════════

# 👉 Code BEFORE yield runs once when the app starts.
# 👉 Code AFTER yield runs once when the app stops.
# 👉 Pass it with FastAPI(lifespan=lifespan).
# 👉 Great for opening and closing a database connection.
