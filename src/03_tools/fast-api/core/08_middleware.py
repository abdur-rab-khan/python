"""
🟡 Middleware is a way to run a piece of code for each request in FastAPI, like:
    1. "CORS"
    2. "Request timing"
    3. "Request id"
    4. "Logging"
    5. "Compression"
    6. "Trusted hosts"
    7. "Common response headers"
    8. "Global API key check"
    9. "Rate limiting"
    10. "Maintenance mode"

🟡 Things we do only using middleware are where we need to run a piece of code always for each request. We don't use middleware for:
    1. "Authentication"                 --> Use "Depends(get_current_user) instead
    2. "Role-based Access"              --> Use RoleChecker(["admin"]) instead
    3. "Pagination Values"              --> Read from query directly
    4. "Body Validation"                --> Pydantic Models
    5. "Query and Path Validation"      --> Query(), Path()
    6. "Error Handling"                 --> @app.exception_handler()
    8. "Hiding Field like Password      --> Response Model

🟡 The order of middleware is like this:
    1. The middleware added at the end will run first, then the middleware added second last, and then
       it runs the actual route if we have just two middlewares.
"""

from uuid import uuid4

from fastapi import Request
from fastapi.middleware.cors import CORSMiddleware

from ..main import app

# 🟡 Let's add "CORS MIDDLEWARE" using "CORSMiddleware"
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# 🟡 Let's add custom middleware add something inside the header and the route can access it
@app.middleware("http")
async def request_id_middleware(request: Request, call_next):
    request_id = uuid4().hex
    request.state.request_id = request_id

    # Calling the route
    response = await call_next(request)

    # Route will return a response and in that response we can attach Request-ID directly
    response.headers["X-Request-ID"] = request_id
    return response
