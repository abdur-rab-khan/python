from fastapi import APIRouter
from pydantic import BaseModel

body_router = APIRouter()


class Item(BaseModel):
    name: str
    price: float
    tax: float | None = None
    description: str | None = None


# <------------------------------------------> REQUEST BODY <------------------------------------------>
# 👉 FastAPI automatically infer as ""Request Body"" if the type is ""dict, list and pydantic"" or if you want to make ""string, number etc"" body you have to provide annotation with body like this """body: Annotated[type, Body()]"""
# 👉 Since it's using pydantic, FastAPI will automatically sanitize/validate/parse the incoming data based on the ""Pydantic Schema""
# 👉 We provide multiple ""body"" and FastAPI will automatically infer them as a group "body" dict, like we can have "item: Item, user: User" and then fastapi we expect to give data like this "{'item': item, 'user': user}"
@body_router.post("/items")
async def create_item(item: Item):
    return item.model_dump(exclude={"price"})
