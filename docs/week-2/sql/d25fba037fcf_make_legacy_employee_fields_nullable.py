"""Make legacy employee fields nullable."""

from alembic import op
import sqlalchemy as sa


revision = "d25fba037fcf"
down_revision = "9f022f4aecc2"
branch_labels = None
depends_on = None


def upgrade():
    legacy_columns = [
        "department",
        "grade",
        "country",
        "location",
        "policy_group",
    ]

    for column in legacy_columns:
        op.alter_column(
            "employees",
            column,
            existing_type=sa.String(),
            nullable=True,
        )


def downgrade():
    legacy_columns = [
        "department",
        "grade",
        "country",
        "location",
        "policy_group",
    ]

    for column in legacy_columns:
        op.alter_column(
            "employees",
            column,
            existing_type=sa.String(),
            nullable=False,
        )
