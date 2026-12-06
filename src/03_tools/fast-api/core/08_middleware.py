"""
MIDDLEWARE — plain-words notes

Middleware runs for EVERY request, before and after the route.

Quick contents: when to use it, when NOT to, order, two styles, examples
"""

# ══════════════ 1. WHEN TO USE IT ══════════════

# Good for: CORS, logging, request ids, timing, compression, rate limiting.
#
# ❌ Do NOT use middleware for these — use the right tool:
#   auth / role checks   → Depends(get_current_user)
#   body validation      → pydantic models
#   query / path checks  → Query() / Path()
#   error handling       → @app.exception_handler
#   hiding fields        → response_model

# ══════════════ 2. ORDER ══════════════

# 👉 The LAST middleware added runs FIRST.

# ══════════════ 3. TWO STYLES ══════════════

# 1. Function style: @app.middleware("http")   simple, inline
# 2. Class style: BaseHTTPMiddleware + app.add_middleware()
#    reusable and supports options (CORSMiddleware, TrustedHostMiddleware)

# ══════════════ 4. CORE RULE ══════════════

# 👉 Code before call_next runs on the way IN.
# 👉 Code after call_next runs on the way OUT.
# 👉 Return without call_next → the route is skipped.

# ══════════════ 5. EXAMPLES ══════════════

# Request id: uuid4().hex → request.state, then a response header.
# Timing: time.perf_counter() around call_next.
# Logging: log method, path, and status after call_next.
# Common headers: set response.headers after call_next.
# Maintenance mode: return JSONResponse(503) without call_next.
# Rate limit: count per client IP, return 429 over the limit (use Redis).

# Built-in middleware, just add with options:
#   app.add_middleware(CORSMiddleware, allow_origins=[...], allow_credentials=True,
#                      allow_methods=["*"], allow_headers=["*"])
#   app.add_middleware(TrustedHostMiddleware, allowed_hosts=["example.com"])
