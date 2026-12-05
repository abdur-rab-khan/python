# FastAPI

Notes from learning + lessons applied while building a real project (todo-app: Postgres + SQLModel + Alembic + JWT auth).

## Table of Contents

- [1. Folder Structure](#1-folder-structure)
- [2. Settings — core/config.py](#2-settings--coreconfigpy)
- [3. Session — db/session.py](#3-session--dbsessionpy)
- [4. Models — SQLModel](#4-models--sqlmodel)
- [5. Schemas — request/response shapes](#5-schemas--requestresponse-shapes)
- [6. Migrations — Alembic](#6-migrations--alembic)
- [7. Repository — queries only](#7-repository--queries-only)
- [8. Service — business logic](#8-service--business-logic)
- [9. Dependencies — wiring](#9-dependencies--wiring)
- [10. Router — endpoints only](#10-router--endpoints-only)
- [11. Auth — password + JWT in httpOnly cookies](#11-auth--password--jwt-in-httponly-cookies)
- [12. Auth dependency — core/authentication.py](#12-auth-dependency--coreauthenticationpy)
- [13. Global error handlers — main.py](#13-global-error-handlers--mainpy)
- [14. Response wrapper — core/schema.py](#14-response-wrapper--coreschemapy)
- [15. Entrypoint — pyproject.toml](#15-entrypoint--pyprojecttoml)

## 1. Folder Structure

```md
project/
├── app/
│   ├── main.py                # App starts here — only wires things together
│   ├── core/
│   │   ├── config.py          # Settings from .env (pydantic-settings)
│   │   ├── schema.py          # Shared response wrapper (APIResponse)
│   │   └── authentication.py  # JWT check as a dependency
│   ├── db/
│   │   └── session.py         # Engine + get_session dependency
│   ├── users/                 # One feature = one folder
│   │   ├── router.py          # URLs (endpoints)
│   │   ├── models.py          # DB tables (SQLModel)
│   │   ├── schemas.py         # Request/response shapes (Pydantic)
│   │   ├── repository.py      # Only DB queries
│   │   ├── service.py         # Business logic
│   │   └── dependencies.py    # Wires repo + service (Depends)
│   └── todo/                  # Same files as users/
├── migrations/                # Alembic migrations
├── .env
├── pyproject.toml
├── compose.yml                # Postgres etc.
└── Dockerfile
```

## 2. Settings — `core/config.py`

- pydantic-settings loads `.env`; `validation_alias` maps custom env var names.
- Keep ONE `database_url` property — the app engine and Alembic both read it, so credentials are never duplicated (or committed to alembic.ini).

```py
from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    user: str = Field(validation_alias="POSTGRES_USER")
    password: str = Field(validation_alias="POSTGRES_PASSWORD")
    # ... jwt secret, algo, token lifetimes, cookie paths ...
    model_config = {"env_file": ".env"}

    @property
    def database_url(self) -> str:
        return URL.create(
            "postgresql+psycopg", username=self.user, password=self.password, ...
        ).render_as_string(hide_password=False)


settings = Settings()
```

## 3. Session — `db/session.py`

- SQLModel = Pydantic + SQLAlchemy in one. Query with `select()` + `session.exec()`.
- Table creation is Alembic's job in real projects — not `create_all()`.
- Yield one session per request; roll back on error.

```py
engine = create_engine(settings.database_url)


def get_session():
    with Session(engine) as session:
        try:
            yield session
        except Exception:
            session.rollback()
            raise
```

## 4. Models — SQLModel

- `table=True` makes the class a DB table; without it, it's just a Pydantic model.
- Fine-tune columns with `sa_type`, `sa_column`, `sa_column_kwargs`.
- `server_default=func.now()` → DB fills the value on INSERT; `onupdate=func.now()` → on UPDATE.
- `Relationship(back_populates=...)` gives related data without a manual `.join()`.

```py
class Todo(SQLModel, table=True):
    __tablename__ = "todos"

    id: UUID | None = Field(
        default=None,
        sa_column=Column(PG_UUID(), primary_key=True, server_default=text("gen_random_uuid()")),
    )
    user_id: UUID = Field(sa_type=PG_UUID(), foreign_key="users.id")
    created_at: datetime | None = Field(
        default=None,
        sa_column=Column(DateTime(timezone=True), server_default=func.now(), nullable=False),
    )
    user: "User" = Relationship(back_populates="todos")
```

## 5. Schemas — request/response shapes

- Separate models per job: `CreateUser`, `UpdateUser`, `UserData` (never contains the password).
- Partial update: all fields optional + `model_validator(mode="after")` rejecting an empty payload.
- `computed_field` for derived values (full_name, age).

```py
class UpdateTodo(BaseModel):
    title: str | None = None
    description: str | None = None
    is_done: bool | None = None

    @model_validator(mode="after")
    def check(self):
        if self.title is None and self.description is None and self.is_done is None:
            raise ValueError("At least one field required")
        return self
```

## 6. Migrations — Alembic

- Setup: `alembic init migrations` (once). Then: `alembic revision --autogenerate -m "..."` → `alembic upgrade head`.
- Two things in `env.py` matter:
  1. Import every models module, or autogenerate sees an empty schema.
  2. Set the URL from settings, never alembic.ini (`%` must be escaped to `%%`).

```py
from app.users import models as user_models  # noqa: F401

config.set_main_option("sqlalchemy.url", settings.database_url.replace("%", "%%"))
target_metadata = SQLModel.metadata
```

## 7. Repository — queries only

- No business rules here. Only map "not found" to 404.
- `.where(a, b)` → conditions separated by comma are AND.
- `.one()` raises `NoResultFound` → catch it and raise 404.
- Pattern: `add()` → `commit()` → `refresh()` (refresh re-reads server-generated values).

```py
class TodoRepository:
    def __init__(self, db: Session):
        self.db = db

    def find_user_todo(self, user_id: str, todo_id: str):
        try:
            return self.db.exec(select(Todo).where(Todo.user_id == user_id, Todo.id == todo_id)).one()
        except NoResultFound:
            raise HTTPException(status_code=404, detail="Todo not found") from None

    def create(self, data: CreateTodo, user_id: str) -> Todo:
        todo = Todo(**data.model_dump(), user_id=user_id)
        self.db.add(todo)
        self.db.commit()
        self.db.refresh(todo)
        return todo
```

## 8. Service — business logic

- The router calls this, so the router stays small.
- Duplicate checks, password hashing, token issuing live here.

```py
class UserService:
    def __init__(self, repo: UserRepository):
        self.repo = repo

    def create_user(self, data: CreateUser, res: Response):
        if self.repo.find_by_email(data.email):
            raise HTTPException(status_code=400, detail="Email already exists")
        user = self.repo.create_user(data)
        # ... issue tokens + set cookies ...
        return user
```

## 9. Dependencies — wiring

- The glue: db → repository → service, injected with Depends.
- Dependency instances are per-request (unlike NestJS singletons); cache with `@lru_cache` if you need a shared one.

```py
def get_user_service(db: Session = Depends(get_session)):
    return UserService(UserRepository(db))
```

## 10. Router — endpoints only

- Takes the request, calls the service, wraps the result.
- `dependencies=[Depends(authentication)]` protects the route; read the user from `req.state` afterwards.

```py
@todo_router.post(
    "/", status_code=201, dependencies=[Depends(authentication)],
    response_model=APIResponse[Todo],
)
def create_todo(
    req: Request,
    data: CreateTodo,
    service: TodoService = Depends(get_todo_service),
):
    return APIResponse(
        status=201, message="Todo is added successfully",
        data=service.create_todo(req.state.id, data),
    )
```

## 11. Auth — password + JWT in httpOnly cookies

- Hash with pwdlib: `PasswordHash.recommended().hash(pw)` / `.verify(hash=..., password=...)`.
- Two tokens: short-lived access + long-lived refresh. Store the refresh token in the DB — clearing it revokes the session (logout, "session revoked" on refresh).
- Cookies are `httponly + secure + samesite=lax`, so frontend JS can never read them.
- On refresh: decode the cookie token, compare with the DB copy, rotate both tokens.

```py
res.set_cookie(key="access_token", value=token, path="/", secure=True, httponly=True, samesite="lax", max_age=expire)
res.delete_cookie(key="refresh_token", path="/auth/refresh")
```

## 12. Auth dependency — `core/authentication.py`

- Reads the cookie, decodes the JWT, loads the user, stores it on `req.state`.
- Every protected route adds `dependencies=[Depends(authentication)]` and reads `req.state.id`.

```py
def authentication(
    req: Request,
    service=Depends(get_user_service),
    access_token: Annotated[str | None, Cookie(alias="access_token")] = None,
):
    payload = jwt.decode(access_token, key=settings.jwt_secret, algorithms=[settings.jwt_algo])  # PyJWTError -> 401
    user = service.repo.find_by_id(payload["sub"])
    req.state.id, req.state.email = user.id, user.email
```

## 13. Global error handlers — `main.py`

- `@app.exception_handler(SQLAlchemyError)` → log + generic 500. Never leak DB errors.
- `@app.exception_handler(HTTPException)` → wrap in APIResponse so all errors share one shape.

```py
@app.exception_handler(SQLAlchemyError)
async def db_error_handler(request, exc):
    logger.exception("Database error on %s %s", request.method, request.url.path)
    return JSONResponse(
        status_code=500,
        content=APIResponse[None](status=500, message="Server internal error").model_dump(),
    )
```

## 14. Response wrapper — `core/schema.py`

```py
class APIResponse[T](BaseModel):
    status: int = 200
    message: str = ""
    data: T | None = None
```

- Generic Pydantic model; `response_model=APIResponse[Todo]` keeps the OpenAPI docs accurate.

## 15. Entrypoint — `pyproject.toml`

```toml
[tool.fastapi]
entrypoint = "app.main:app"   # `fastapi dev` / `fastapi run`
```
