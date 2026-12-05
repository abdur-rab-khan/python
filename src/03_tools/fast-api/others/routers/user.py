"""
🟡 A router is a mini app for one feature (users, accounts, ...) instead of
   everything in main.py. Include it with app.include_router(router, prefix=...).
🟡 Router-level dependencies (auth here) apply to every route inside.
🟡 Dependency instances are per-request unless cached with @lru_cache.
"""

from fastapi import APIRouter, Depends

from ..dependency_injection import get_admin, pagination

router = APIRouter(prefix="/users", tags=["users"], dependencies=[Depends(get_admin)])


@router.get("")
def get_users(p: dict = Depends(pagination)):  # noqa: B008
    return p
