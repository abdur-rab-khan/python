"""
🟡 Dependency injection: build logic once and inject it into routes (or other
   dependencies) with Depends — no copy-paste per route.
🟡 Unlike NestJS singletons, a dependency instance is created per request.
   For a shared one, wrap the class in a function cached with @lru_cache.
"""

from fastapi import Depends, HTTPException, Query


# 🟡 Dependencies can read params too (Query, Header, ...) — reusable pagination.
def pagination(
    page: int = Query(1, description="Current page"),
    limit: int = Query(10, ge=10, le=100, description="Number of items needed"),
):
    return {"page": page, "limit": limit}


# 🟡 Dependencies can depend on other dependencies (e.g. an auth chain).
def get_current_user():
    return {"id": 1, "name": "Python"}


# 🟡 Real apps inject auth checks into private routes like this.
def get_admin(user=Depends(get_current_user)):  # noqa: B008
    if user["name"] != "Python":
        raise HTTPException(status_code=403, detail="Not allowed")
    return user
