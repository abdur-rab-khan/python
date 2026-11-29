from typing import Annotated, Literal

from fastapi import APIRouter, Query
from pydantic import BaseModel, Field

query_router = APIRouter()


class FilterParams(BaseModel):
    limit: Annotated[int, Field(default=100, gt=0, le=100)]
    offset: Annotated[int, Field(default=0, ge=0)]
    order_by: Literal["created_at", "updated_at"] = "created_at"
    tags: list[str] = []


# <------------------------------------------> QUERY PARAMS <------------------------------------------>
# 👉 FastAPI automatically infer parameters other than """PATH PARAMS""" as query and same as ""PATH PARAMS"" here as well validate/parse happens and send error to the client.
# 👉 We can also perform validation on the ""query params"" that we are getting by adding into the ""Annotated[type, Query(default="", max_length=2, ...etc)]""
# 👉 If we have related ""Query Params"", we can make a ""Pydantic"" model and group all the related ""Queries"" and define using ""Query()""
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
