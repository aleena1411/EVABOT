import uuid

from sqlalchemy import Integer, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base
from app.models.mixins import RecordLifecycleMixin


class Grade(RecordLifecycleMixin, Base):
    __tablename__ = "grades"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    grade_code: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        unique=True
    )

    grade_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    level_rank: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )