from typing import Annotated

from fastapi import APIRouter, Cookie

cookie_router = APIRouter()


# 👉 We can get "Cookie" and "Header" same way like we define ""Body()"", ""Query()"", if will automatically grab the cookie value
#    based on the "param name" you provided.
# 👉 We can also make ""pydantic"" model to group and declare validation on cookies,
# 👉 But we can also get and set using "Request" and "Response", like "req.cookies.get("key")", "res.cookies.set("key", "value", ...others)"
@cookie_router.get("/cookies")
async def get_cookies(auth_token: Annotated[str, Cookie()]):
    return {"cookie": auth_token}
