"""
ERROR HANDLING — plain-words notes

Raise HTTPException and shape every error the same way.

Quick contents: APIResponse wrapper, custom exception handlers
"""

from typing import Annotated, Literal

from pydantic import BaseModel, Field, computed_field

from ..main import app

# ══════════════ 1. RESPONSE WRAPPER ══════════════

# 👉 Same shape for success and error responses.


class APIResponse[T = None](BaseModel):
    status_code: Annotated[int, Field(default=200, ge=200, le=599)]
    message: Annotated[str, Field(min_length=10, max_length=255)]
    data: T | None = None

    @computed_field
    def success(self) -> bool:
        return 200 <= self.status_code < 300

    @computed_field
    def status(self) -> Literal["success", "failed"]:
        return "success" if 200 <= self.status_code < 300 else "failed"


# ══════════════ 2. CUSTOM ERROR HANDLERS ══════════════

# 👉 Raise errors with HTTPException. FastAPI handles them automatically.
# 👉 @app.exception_handler(Error) overrides the default handler.
from fastapi import HTTPException, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse


@app.exception_handler(RequestValidationError)
async def handle_request_validation_error(_, exc: RequestValidationError):

    error_details = []
    for error in exc.errors():
        # e.g. "body -> age: input should be a valid number"
        location = " -> ".join(loc for loc in error["loc"])
        error_details.append(f"{location}: {error['msg']}")

    error_message = "Validation Failed: " + "; ".join(error_details)

    # Keep the message long enough to match APIResponse validation.
    response_body = APIResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_CONTENT, message=error_message
    )

    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
        content=response_body.model_dump(exclude={"data"}),
    )


@app.exception_handler(HTTPException)
async def handle_http_exception(_, exc: HTTPException):
    response_body = APIResponse(status_code=exc.status_code, message=str(exc.detail))
    return JSONResponse(
        status_code=exc.status_code, content=response_body.model_dump(exclude={"data"})
    )
