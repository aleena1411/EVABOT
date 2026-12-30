import uuid

from sqlalchemy import ForeignKey, String, UniqueConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base
from app.models.mixins import RecordLifecycleMixin


class Department(RecordLifecycleMixin, Base):
    __tablename__ = "departments"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    company_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("companies.id"),
        nullable=False
    )

    department_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    __table_args__ = (
    UniqueConstraint(
        "company_id",
        "department_name",
        name="uq_department_company_name"
    ),
    UniqueConstraint(
        "company_id",
        "id",
        name="uq_department_company_id"
    ),
)