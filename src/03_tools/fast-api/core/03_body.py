from fastapi import APIRouter
from pydantic import BaseModel

body_router = APIRouter()


class Item(BaseModel):
    name: str
    price: float
    tax: float | None = None
    description: str | None = None


# 👉 FastAPI can automatically infer "Request Body", other can "Path Params" and "Query Params", if type is "dict".
# 👉 Similar to "Path Params" and "Query Params" we can also provide the "Request Body" annotation using "Body" function with validation
# 👉 Since it's using pydantic, FastAPI will automatically sanitize/validate/parse the incoming data based on the ""Pydantic Schema""
# 👉 We provide multiple ""body"" and FastAPI will automatically infer them as a group "body" dict
#    like we can have "item: Item, user: User" and then fastapi we expect to give data like this "{'item': item, 'user': user}"
@body_router.post("/items")
async def create_item(item: Item):
    return item.model_dump(exclude={"price"})
