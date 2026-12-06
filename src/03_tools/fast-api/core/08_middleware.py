"""
🟡 Middleware runs for EVERY request. Good for: CORS, logging, request ids,
   timing, compression, trusted hosts, rate limiting, maintenance mode.

🟡 Not for middleware (use the right tool instead):
   - Auth / role checks   -> Depends(get_current_user) / RoleChecker
   - Body validation      -> Pydantic models
   - Query / path checks  -> Query() / Path()
   - Error handling       -> @app.exception_handler
   - Hiding fields        -> response_model

🟡 Order: the LAST middleware added runs FIRST.

🟡 Two ways to write middleware:
   1. Function style: @app.middleware("http")  (simple, inline)
   2. Class style: BaseHTTPMiddleware subclass + app.add_middleware()
      (reusable, supports options — e.g. CORSMiddleware, TrustedHostMiddleware)

🟡 CORE RULE: everything before `call_next` runs on the way IN,
   everything after runs on the way OUT. Returning without `call_next`
   short-circuits the route entirely.

🟡 EXAMPLE — Request-ID: generate uuid4().hex, store on request.state,
   set response.headers["X-Request-ID"] after call_next.

🟡 EXAMPLE — Timing: start = time.perf_counter() before call_next,
   after it: response.headers["X-Process-Time-ms"] = f"{(perf_counter()-start)*1000:.2f}".

🟡 EXAMPLE — Logging: after call_next log
   f"{request.method} {request.url.path} -> {response.status_code}".

🟡 EXAMPLE — Common headers: after call_next just set
   response.headers["X-API-Version"] = "1.0.0".

🟡 EXAMPLE — Maintenance mode: return JSONResponse(503) directly
   (skip call_next) when a flag is on, except for /health.

🟡 EXAMPLE — Rate limit (class style): subclass BaseHTTPMiddleware,
   override async dispatch(request, call_next); count per client IP,
   return JSONResponse(429) over the limit. Use Redis in real apps.
"""

# Built-in ones come ready-made, just add with options:
#   app.add_middleware(CORSMiddleware, allow_origins=[...], allow_credentials=True,
#                      allow_methods=["*"], allow_headers=["*"])
#   app.add_middleware(TrustedHostMiddleware, allowed_hosts=["example.com"])
