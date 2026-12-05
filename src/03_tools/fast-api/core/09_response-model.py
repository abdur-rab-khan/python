from typing import Annotated, Literal

from fastapi import APIRouter
from pydantic import BaseModel, Field, computed_field

from ..advance.database.model import BaseUser, UserCreate

response_router = APIRouter()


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


# <------------------------------------------> 5. RESPONSE MODEL <------------------------------------------>
@app.post("/users", response_model=APIResponse[BaseUser], status_code=201)
def create_user(user: UserCreate):
    new_user = BaseUser(id=user.id, name=user.name, email=user.email)
    return APIResponse[BaseUser](
        status_code=201, message="User is created successfully", data=new_user
    )
