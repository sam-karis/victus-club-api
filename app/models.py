import uuid
from datetime import UTC, datetime

from sqlmodel import DateTime, Field, SQLModel


def utc_now() -> datetime:
    return datetime.now(UTC)


class TimestampMixin(SQLModel):
    created_at: datetime = Field(
        default_factory=utc_now, sa_type=DateTime(timezone=True)
    )
    updated_at: datetime = Field(
        default_factory=utc_now,
        sa_type=DateTime(timezone=True),
        sa_column_kwargs={"onupdate": utc_now},
    )


class BaseModel(TimestampMixin):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)


class Club(BaseModel, table=True):
    name: str = Field(unique=True)
    description: str | None = None
