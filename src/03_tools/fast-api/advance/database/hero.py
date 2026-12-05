from datetime import UTC, datetime
from typing import Optional
from uuid import UUID, uuid4

from pydantic import field_validator
from sqlmodel import DateTime, Field, Relationship, SQLModel


def utc_now():
    return datetime.now(UTC)


class Hero(SQLModel, table=True):
    __tablename__ = "heroes"

    secret_name: str
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    age: int | None = Field(default=None, ge=18, le=120)
    name: str = Field(index=True)  # 🟡 indexed column
    user_id: UUID | None = Field(default=None, foreign_key="users.id")

    # 🟡 Relationship: related data without a manual .join().
    #    back_populates = the field name on the other model.
    user: Optional["User"] = Relationship(back_populates="heroes")

    # 🟡 Auto-filled timestamps
    created_at: datetime = Field(
        default_factory=utc_now, sa_type=DateTime(timezone=True)
    )
    updated_at: datetime = Field(
        default_factory=utc_now,
        sa_type=DateTime(timezone=True),
        sa_column_kwargs={"onupdate": utc_now},
    )

    # 🟡 Custom field validation
    @field_validator("name")
    @classmethod
    def name_not_empty(cls, v: str):
        if not v.strip():
            raise ValueError("Name cannot be empty")

        if len(v.strip()) > 255:
            raise ValueError("Name must be within 255 characters")

        return v.strip()


class User(SQLModel, table=True):
    __tablename__ = "users"

    id: UUID = Field(default_factory=uuid4, primary_key=True)
    age: int = Field(ge=18, le=120)
    first_name: str = Field(min_length=1, max_length=50)
    last_name: str = Field(min_length=1, max_length=50)
    address: str | None = Field(default=None, max_length=255)

    # 🟡 With Relationship, querying a User auto-populates its heroes
    #    (without it you'd .join() and merge pairs by hand).
    heroes: list[Hero] = Relationship(back_populates="user")
