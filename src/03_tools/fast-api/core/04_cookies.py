# <------------------------------------------> 4. COOKIES <------------------------------------------>
# 👉 In FastAPI we can get ""cookies"" and ""headers"" same way like we define ""Body()"", ""Query()"", where we directly infer to inject stuff that we want using ""Annotated""
# 👉 We can also make ""pydantic"" model to group and declare validation on cookies
from typing import Annotated

from fastapi import APIRouter, Cookie

cookie_router = APIRouter()


@cookie_router.get("/cookies")
async def get_cookies(cookie: Annotated[str, Cookie()]):
    return {"cookie": cookie}
