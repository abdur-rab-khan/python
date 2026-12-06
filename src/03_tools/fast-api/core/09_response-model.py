"""
RESPONSE MODEL — plain-words notes

response_model shapes and filters what the API sends back.

Quick contents: APIResponse wrapper, response_model, filtering fields
"""

from typing import Annotated, Literal

from fastapi import APIRouter
from pydantic import BaseModel, Field, computed_field

from ..advance.database.model import BaseUser, UserCreate

response_router = APIRouter()

# ══════════════ 1. RESPONSE WRAPPER ══════════════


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


# ══════════════ 2. USING response_model ══════════════

# 👉 response_model validates and filters the returned data.
# 👉 Fields not in the model (like password) are removed automatically.
@app.post("/users", response_model=APIResponse[BaseUser], status_code=201)
def create_user(user: UserCreate):
    new_user = BaseUser(id=user.id, name=user.name, email=user.email)
    return APIResponse[BaseUser](
        status_code=201, message="User is created successfully", data=new_user
    )
