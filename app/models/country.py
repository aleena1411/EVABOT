import uuid

from sqlalchemy import String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base
from app.models.mixins import RecordLifecycleMixin


class Country(RecordLifecycleMixin, Base):
    __tablename__ = "countries"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    country_code: Mapped[str] = mapped_column(
        String(2),
        nullable=False,
        unique=True
    )

    country_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        unique=True
    )