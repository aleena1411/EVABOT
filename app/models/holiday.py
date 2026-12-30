import uuid

from datetime import date

from sqlalchemy import Boolean, Date, ForeignKey, Index, String, text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base
from app.models.mixins import RecordLifecycleMixin


class Holiday(RecordLifecycleMixin, Base):
    __tablename__ = "holidays"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    country_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("countries.id"),
        nullable=False
    )

    location_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("locations.id"),
        nullable=True
    )

    holiday_name: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    holiday_date: Mapped[date] = mapped_column(
        Date,
        nullable=False
    )

    is_optional: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        server_default=text("false")
    )

    __table_args__ = (
        Index("ix_holidays_country_date", "country_id", "holiday_date"),
        Index("ix_holidays_location_date", "location_id", "holiday_date"),
    )