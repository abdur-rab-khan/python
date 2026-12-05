from fastapi import FastAPI, Request

from fastapi import Cookie, FastAPI, HTTPException, Path, Query, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, computed_field


# 👉 Generic Pydantic model used as a structured response wrapper.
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


class Item(BaseModel):
    name: str
    price: float
    tax: float | None = None
    description: str | None = None


class FilterParams(BaseModel):
    limit: Annotated[int, Field(default=100, gt=0, le=100)]
    offset: Annotated[int, Field(default=0, ge=0)]
    order_by: Literal["created_at", "updated_at"] = "created_at"
    tags: list[str] = []


# 🟡 LIFESPAN: a function that runs on startup and, after `yield`, on shutdown.
#    Useful e.g. for opening/closing a DB connection. Pass via FastAPI(lifespan=...).
app = FastAPI()


# 🟡 CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# 🟡 Custom middleware: runs for every request. Here we attach a request id that routes can read.
@app.middleware("http")
async def request_id_middleware(request: Request, call_next):
    request_id = uuid4().hex
    request.state.request_id = request_id

    # call_next runs the actual route
    response = await call_next(request)

    # Attach the id to the response header
    response.headers["X-Request-ID"] = request_id
    return response


# 🟡 Include routers
from .others.routers import user

app.include_router(user.router)


# <------------------------------------------> ERROR HANDLING <------------------------------------------>
# 👉 Throw errors with HTTPException — FastAPI handles them automatically.
# 👉 Override the default responses with @app.exception_handler(SomeError) so every error has the same shape.
@app.exception_handler(RequestValidationError)
async def handle_request_validation_error(_, exc: RequestValidationError):

    error_details = []
    for error in exc.errors():
        # e.g, "body -> age: input should be valid number"
        location = " -> ".join(loc for loc in error["loc"])
        error_details.append(f"{location}: {error['msg']}")

    error_message = "Validation Failed: " + "; ".join(error_details)

    # Force to strict to match APIResponse schema validation
    response_body = APIResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_CONTENT, message=error_message
    )

    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
        content=response_body.model_dump(exclude={"data"}),
    )


@app.exception_handler(HTTPException)
async def handle_http_exception(_, exc: HTTPException):
    response_body = APIResponse(status_code=exc.status_code, message=str(exc.detail))
    return JSONResponse(
        status_code=exc.status_code, content=response_body.model_dump(exclude={"data"})
    )


@app.get("/")
async def root(request: Request):
    # 🟡 Directly accessing from the request which is attached by the middleware
    return {"hello": "Python", "request_id": request.state.request_id}
<<<<<<< HEAD


# <------------------------------------------> 1. PATH PARAMS <------------------------------------------>
# 👉 Path params are inferred from the arg name and validated by type (pydantic under the hood).
# 👉 Add validation with Path() / Query() inside Annotated.
@app.get("/items/{item_id}")
async def get_items(
    item_id: Annotated[
        int, Path(title="Id of the item that you want to get", gt=1, le=1000)
    ],
) -> APIResponse[dict]:
    return APIResponse[dict](
        status_code=200,
        data={"item_id": item_id},
        message=f"here's the item with this {item_id}",
    )


# <------------------------------------------> 2. QUERY PARAMS <------------------------------------------>
# 👉 Non-path args become query params, validated the same way (Annotated[type, Query(...)]).
# 👉 Group related queries into a Pydantic model and declare it with Annotated[Model, Query()].
@app.put("/items", status_code=201)
async def put_items(
    item_id: str,
    item: list[str],
    # q: Annotated[str | None, Query(max_length=10)] = None,
    filter_query: Annotated[FilterParams, Query()],
):
    return {
        "item_id": item_id,
        "item": item,
        "query": filter_query.model_dump() if filter_query else None,
    }


# <------------------------------------------> 3. REQUEST BODY <------------------------------------------>
# 👉 dict / list / Pydantic args are inferred as the request body and validated automatically.
# 👉 For primitive bodies use Annotated[type, Body()]. Multiple models arrive nested: {"item": ..., "user": ...}.
@app.post("/items")
async def create_item(item: Item):
    return item.model_dump(exclude={"price"})


# <------------------------------------------> 4. COOKIES <------------------------------------------>
# 👉 Cookies and headers inject the same way: Annotated[str, Cookie()] / Header().
# 👉 Can also be grouped into a Pydantic model with validation.
@app.get("/cookies")
async def get_cookies(cookie: Annotated[str, Cookie()]):
    return {"cookie": cookie}


# <------------------------------------------> 5. RESPONSE MODEL <------------------------------------------>
from .others.models.user import BaseUser, UserCreate


@app.post("/users", response_model=APIResponse[BaseUser], status_code=201)
def create_user(user: UserCreate):
    new_user = BaseUser(id=user.id, name=user.name, email=user.email)
    return APIResponse[BaseUser](
        status_code=201, message="User is created successfully", data=new_user
    )
=======
>>>>>>> bbbcfe5402ea6a6b1533556011f4966188fc2d53
