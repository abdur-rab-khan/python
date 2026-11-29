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


# 👉 FastAPI can automatically infer the ""path params"" if you added the path params in the path.
# 👉 You can annotate the "path params" using "Path" function and we can also pass the validation logic, it uses pydantic under the hood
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
