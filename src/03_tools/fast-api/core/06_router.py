"""
ROUTERS — plain-words notes

A router is a mini app for one feature, instead of one giant main.py.

Quick contents: APIRouter, include_router, router-level dependencies
"""

from fastapi import APIRouter, Depends

# ══════════════ 1. WHAT A ROUTER IS ══════════════

# 👉 Group routes for one feature (users, accounts...).
# 👉 Mount it with app.include_router(router, prefix="/users").
# 👉 Dependencies on the router run for EVERY route inside it.
# 👉 A dependency is created per request, unless cached with @lru_cache.

router = APIRouter(prefix="/users", tags=["users"], dependencies=[Depends(get_admin)])


@router.get("")
def get_users(p: dict = Depends(pagination)):  # noqa: B008
    return p
