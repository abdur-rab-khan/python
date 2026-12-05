from typing import Annotated, Literal

from fastapi import APIRouter, Query
from pydantic import BaseModel, Field

query_router = APIRouter()


class FilterParams(BaseModel):
    limit: Annotated[int, Field(default=100, gt=0, le=100)]
    offset: Annotated[int, Field(default=0, ge=0)]
    order_by: Literal["created_at", "updated_at"] = "created_at"
    tags: list[str] = []


# 👉 FastAPI automatically infer "Query Params", after "Path Params" and "Body".
# 👉 We can annotate the "Query Params" using "Query" function and also put the validation logic
# 👉 We can also combine the related query params with annotate and "Query" function, it's important to provide "Query" in the annotated
#    this is how fastAPI will infer it.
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
