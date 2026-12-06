"""
REQUEST BODY — plain-words notes

Data sent in the request body (usually JSON).

Quick contents: body model, automatic validation, multiple bodies
"""

from fastapi import APIRouter
from pydantic import BaseModel

body_router = APIRouter()

# ══════════════ 1. BODY MODEL ══════════════


class Item(BaseModel):
    name: str
    price: float
    tax: float | None = None
    description: str | None = None


# ══════════════ 2. USING IT ══════════════

# 👉 A pydantic / dict / list argument is read from the request body.
# 👉 Add validation with Body() when you need it.
# 👉 FastAPI validates and parses the body using the pydantic schema.
# 👉 Multiple body models are grouped: {"item": ..., "user": ...}.
@body_router.post("/items")
async def create_item(item: Item):
    return item.model_dump(exclude={"price"})
