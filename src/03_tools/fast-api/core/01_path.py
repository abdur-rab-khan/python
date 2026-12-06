"""
PATH PARAMS — plain-words notes

FastAPI reads path parameters from the URL and validates their type.

Quick contents: shared APIResponse wrapper, path params, Path validation
"""

from typing import Annotated, Literal

from fastapi import APIRouter, Path
from pydantic import BaseModel, Field, computed_field

path_router = APIRouter()

# ══════════════ 1. A SHARED RESPONSE WRAPPER ══════════════

# 👉 Generic model: "T" is whatever data type you pass in.
# 👉 Gives every response the same shape.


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


# ══════════════ 2. PATH PARAMS ══════════════

# 👉 Put {name} in the path and add a matching argument. FastAPI fills it in.
# 👉 Annotate with Path() to add validation (gt, le, title...).
#    It uses pydantic under the hood.
@path_router.get("/items/{item_id}", response_model=APIResponse[dict])
async def get_items(
    item_id: Annotated[
        int, Path(title="Id of the item that you want to get", gt=1, le=1000)
    ],
):
    return {
        "status_code": 200,
        "data": {"item_id": item_id},
        "message": f"here's the item with this {item_id}",
    }
