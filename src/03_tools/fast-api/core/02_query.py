"""
QUERY PARAMS — plain-words notes

Arguments that are NOT in the path become query params (?key=value).

Quick contents: Query validation, grouping params in a model
"""

from typing import Annotated, Literal

from fastapi import APIRouter, Query
from pydantic import BaseModel, Field

query_router = APIRouter()

# ══════════════ 1. GROUPING QUERY PARAMS ══════════════

# 👉 Group related query params in a pydantic model.


class FilterParams(BaseModel):
    limit: Annotated[int, Field(default=100, gt=0, le=100)]
    offset: Annotated[int, Field(default=0, ge=0)]
    order_by: Literal["created_at", "updated_at"] = "created_at"
    tags: list[str] = []


# ══════════════ 2. USING THEM ══════════════

# 👉 FastAPI infers query params from arguments that are not path params.
# 👉 Annotate with Query() to add validation.
# 👉 To group them, pass the model as Annotated[FilterParams, Query()].
#    The Query() marker is required, or FastAPI treats it as a body.
@query_router.put("/items", status_code=201)
async def put_items(
    item_id: str,
    item: list[str],
    # q: Annotated[str | None, Query(max_length=10)] = None,
    filter_query: Annotated[FilterParams, Query()],
):
    return {
        "item_id": item_id,
        "item": item,
        "query": filter_query.model_dump() if filter_query else None,
    }
