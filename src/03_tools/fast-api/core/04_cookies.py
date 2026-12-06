"""
COOKIES — plain-words notes

Read cookies sent with the request.

Quick contents: Cookie(), validation, grouping in a model
"""

from typing import Annotated

from fastapi import APIRouter, Cookie

cookie_router = APIRouter()

# ══════════════ 1. READING A COOKIE ══════════════

# 👉 Annotated[type, Cookie()] grabs the cookie with the SAME name as the argument.
# 👉 You can also group cookies in a pydantic model for validation.
# 👉 With Request / Response you can read and set them by hand:
#    req.cookies.get("key")
#    res.set_cookie("key", "value", ...)
@cookie_router.get("/cookies")
async def get_cookies(auth_token: Annotated[str, Cookie()]):
    return {"cookie": auth_token}
