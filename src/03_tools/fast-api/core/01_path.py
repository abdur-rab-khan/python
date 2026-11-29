from typing import Annotated, Literal

from fastapi import APIRouter, Path
from pydantic import BaseModel, Field, computed_field

path_router = APIRouter()


# 👉 Model for making response in a structured manner using ""pydantic"" and generic in python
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


# <------------------------------------------> PATH PARAMS <------------------------------------------>
# 👉 FastAPI can automatically infer the ""path params"" by just using the ""params name"" (e.g "item_id"), and automatically validate/parse based on type and send error to the client, under the hood it uses ""pydantic"" for this.
# 👉 In FastAPI we can directly apply validation logic to each ""path params"" using ""Path"" function via ""Annotated"" and also using ""Query"" for query.
@path_router.get("/items/{item_id}")
async def get_items(
    item_id: Annotated[
        int, Path(title="Id of the item that you want to get", gt=1, le=1000)
    ],
) -> APIResponse[dict]:
    return APIResponse[dict](
        status_code=200,
        data={"item_id": item_id},
        message=f"here's the item with this {item_id}",
    )
