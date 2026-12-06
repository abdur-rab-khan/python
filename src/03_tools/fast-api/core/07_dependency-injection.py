"""
DEPENDENCY INJECTION — plain-words notes

Build shared logic once and inject it into routes with Depends.
No copy-paste per route.

Quick contents: reusable dependency, chained dependencies, per-request rule
"""

from fastapi import Depends, HTTPException, Query

# ══════════════ 1. A REUSABLE DEPENDENCY ══════════════

# 👉 Dependencies can read params too (Query, Header...).


def pagination(
    page: int = Query(1, description="Current page"),
    limit: int = Query(10, ge=10, le=100, description="Number of items needed"),
):
    return {"page": page, "limit": limit}


# ══════════════ 2. DEPENDENCIES THAT DEPEND ON OTHERS ══════════════

# 👉 This is how auth chains work.
#    One dependency finds the user; the next checks the role.


def get_current_user():
    return {"id": 1, "name": "Python"}


def get_admin(user=Depends(get_current_user)):  # noqa: B008
    if user["name"] != "Python":
        raise HTTPException(status_code=403, detail="Not allowed")
    return user


# 👉 Unlike NestJS singletons, a dependency instance is new per request.
#    For a shared one, wrap the class in a function cached with @lru_cache.
