"""
PYDANTIC — plain-words notes

Pydantic validates data against a model (schema).
It can convert, check, and serialize data automatically.

Quick contents: models, fields, validators, serialization, base settings
"""

from __future__ import annotations

from typing import Annotated, Any, Self
from uuid import uuid4

from pydantic import (
    AliasChoices,
    BaseModel,
    Field,
    ValidationError,
    computed_field,
    field_serializer,
    field_validator,
    model_serializer,
    model_validator,
)
from pydantic_settings import BaseSettings, SettingsConfigDict

# ══════════════ 1. MODELS AND FIELDS ══════════════

# 👉 A model defines the shape of your data + how to validate it.
# 👉 By default pydantic CONVERTS values (float → int, string → number).
# 👉 Use strict mode to reject anything that doesn't match exactly.
# 👉 By default extra fields are allowed. Use extra="forbid" to reject them.

# 👉 A field configures ONE attribute: default, limits, alias, etc.
# 👉 Use Field() directly or Annotated[type, Field(...)].
# 👉 validation_alias / serialization_alias allow different names in/out.
# 👉 @computed_field adds a dynamic field built from other fields.


class APIRequest(BaseModel):
    # default_factory makes a fresh default per object (unlike a fixed default)
    id: str = Field(default_factory=lambda: uuid4().hex)
    confidence: float
    limit: Annotated[int, Field(gt=0, le=100)]
    raw_payload: str = Field(
        min_length=1, max_length=255, description="Raw binary payload data"
    )

    @computed_field
    def limit_confidence(self) -> str:
        return f"{self.limit}-{self.confidence}"

    # model_config = ConfigDict(strict=True, extra="forbid")


try:
    api_request = APIRequest(limit="50", confidence="0.8", raw_payload="binary data")
    print("API Request: ", api_request.model_dump())

    payload = {"limit": 50, "confidence": 0.8, "raw_payload": "binary data"}
    api_request_dict = APIRequest.model_validate(payload)
    print("From dict: ", api_request_dict.model_dump())
except ValidationError as err:
    print(f"Error on Model: {err.errors()}")

# ══════════════ 2. VALIDATORS ══════════════

# 👉 Validators clean, transform, or check data before/after pydantic does.
# 👉 mode="before" sees the raw input.
# 👉 mode="after" sees already-validated data.
# 👉 field_validator → one field. model_validator → the whole model.


class ToolCallInput(BaseModel):
    tags: list[str]
    temperature: float

    @field_validator("tags", mode="before")
    @classmethod
    def ensure_list(cls, v: Any):
        if isinstance(v, str):
            return [tag.strip() for tag in v.split(",")]
        return v

    @field_validator("temperature", mode="after")
    @classmethod
    def check_range(cls, v: float) -> float:
        if not (0.0 <= v <= 2.0):
            raise ValueError("Temperature must be between 0.0 and 2.0")
        return v


class UserRegistration(BaseModel):
    password: str = Field(pattern="^[A-Za-z0-9]{6}$")
    confirm_password: str = Field(pattern="^[A-Za-z0-9]{6}$", exclude=True)

    @model_validator(mode="after")
    def password_match(self) -> Self:
        if self.password != self.confirm_password:
            raise ValueError("Passwords do not match")
        return self

    @model_validator(mode="wrap")
    @classmethod
    def handle_validation_errors(cls, data: Any, handler) -> Any:
        try:
            return handler(data)
        except ValidationError as err:
            print(f"Failed to parse user data: {err}")
            raise err


try:
    tool_input = ToolCallInput(tags="Python, Fast-API, AI, LangChain", temperature=1.0)
    print(f"Tool Call: {tool_input.model_dump()}")

    user_form = UserRegistration(password="kX7mP4", confirm_password="kX7mP4")
    print(f"Form Data: {user_form.model_dump()}")
except ValidationError as err:
    print(f"Error on Validator: {err.errors()}")

# ══════════════ 3. SERIALIZATION ══════════════

# 👉 Convert a model into a dict (Python) or JSON.
# 👉 field_serializer → customize one field.
# 👉 model_serializer → customize the whole model.


class APIResponse(BaseModel):
    user_id: str
    secret_token: str
    password: str = Field(
        pattern="^[A-Za-z0-9]{6}$", serialization_alias="final_password"
    )

    @field_serializer("secret_token")
    def mask_token(self, token: str) -> str:
        return f"{token[:2]}***{token[-2:]}"

    @model_serializer(mode="wrap")
    def add_metadata(self, handler):
        data = handler(self)
        data["status"] = "success"
        return data


try:
    api_response = APIResponse(
        user_id="id_123",
        password="kX7mP4",
        secret_token="sk-12322422424242ALHPQHahsfK",
    )

    # to dict
    print("With alias: ", api_response.model_dump(by_alias=True))
    print("Plain: ", api_response.model_dump())
    print("Without password: ", api_response.model_dump(exclude={"password"}))

    # to JSON
    print("JSON: ", api_response.model_dump_json())
except ValidationError as err:
    print(f"Error on Serialization: {err.errors()}")

# ══════════════ 4. BASE SETTINGS ══════════════

# 👉 Reads settings from environment variables and validates them.
# 👉 Default: `debug` reads `DEBUG` (case-insensitive).
# 👉 Different env name? Use `validation_alias="DEBUG_MODE"`.
# 👉 `AliasChoices(...)` also allows `Settings(debug=True)`.
# 👉 `env=` is v1 — in v2 use `validation_alias`.


class Settings(BaseSettings):
    debug: bool = Field(
        default=False, validation_alias=AliasChoices("DEBUG_MODE", "debug")
    )
    secret_key: str
    database_url: str

    model_config = SettingsConfigDict(env_file=".env.example")


try:
    env = Settings()
    print(f"Environment: {env.model_dump()}")
except ValidationError as err:
    print(f"Failed to load settings: {err.errors()}")
