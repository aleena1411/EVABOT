"""Add multi-country HR schema.

Revision ID: 9f022f4aecc2
Revises: e5fad204c082
"""

import uuid
from datetime import date
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "9f022f4aecc2"
down_revision: Union[str, Sequence[str], None] = "e5fad204c082"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Create the multi-country HR schema and migrate existing employees."""

    # ==================================================
    # 1. COUNTRIES
    # ==================================================

    op.create_table(
        "countries",
        sa.Column("id", sa.UUID(), primary_key=True),
        sa.Column("country_code", sa.String(2), nullable=False, unique=True),
        sa.Column("country_name", sa.String(100), nullable=False, unique=True),
        sa.Column("created_at", sa.DateTime(timezone=True),
                  server_default=sa.text("now()"), nullable=False),
        sa.Column("created_by", sa.String(100), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True),
                  server_default=sa.text("now()"), nullable=False),
        sa.Column("updated_by", sa.String(100), nullable=False),
        sa.Column("deleted_at", sa.DateTime(timezone=True)),
        sa.Column("deleted_by", sa.String(100)),
    )

    # ==================================================
    # 2. COMPANIES
    # ==================================================

    op.create_table(
        "companies",
        sa.Column("id", sa.UUID(), primary_key=True),
        sa.Column("company_code", sa.String(32), nullable=False, unique=True),
        sa.Column("company_name", sa.String(150), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True),
                  server_default=sa.text("now()"), nullable=False),
        sa.Column("created_by", sa.String(100), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True),
                  server_default=sa.text("now()"), nullable=False),
        sa.Column("updated_by", sa.String(100), nullable=False),
        sa.Column("deleted_at", sa.DateTime(timezone=True)),
        sa.Column("deleted_by", sa.String(100)),
    )

    # ==================================================
    # 3. GRADES
    # ==================================================

    op.create_table(
        "grades",
        sa.Column("id", sa.UUID(), primary_key=True),
        sa.Column("grade_code", sa.String(20), nullable=False, unique=True),
        sa.Column("grade_name", sa.String(100), nullable=False),
        sa.Column("level_rank", sa.Integer(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True),
                  server_default=sa.text("now()"), nullable=False),
        sa.Column("created_by", sa.String(100), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True),
                  server_default=sa.text("now()"), nullable=False),
        sa.Column("updated_by", sa.String(100), nullable=False),
        sa.Column("deleted_at", sa.DateTime(timezone=True)),
        sa.Column("deleted_by", sa.String(100)),
    )

    # ==================================================
    # 4. LOCATIONS
    # ==================================================

    op.create_table(
        "locations",
        sa.Column("id", sa.UUID(), primary_key=True),
        sa.Column(
            "country_id",
            sa.UUID(),
            sa.ForeignKey("countries.id"),
            nullable=False,
        ),
        sa.Column("office_name", sa.String(100), nullable=False),
        sa.Column("city", sa.String(100), nullable=False),
        sa.Column("timezone", sa.String(64), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True),
                  server_default=sa.text("now()"), nullable=False),
        sa.Column("created_by", sa.String(100), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True),
                  server_default=sa.text("now()"), nullable=False),
        sa.Column("updated_by", sa.String(100), nullable=False),
        sa.Column("deleted_at", sa.DateTime(timezone=True)),
        sa.Column("deleted_by", sa.String(100)),
    )

    # ==================================================
    # 5. DEPARTMENTS
    # ==================================================

    op.create_table(
        "departments",
        sa.Column("id", sa.UUID(), primary_key=True),
        sa.Column(
            "company_id",
            sa.UUID(),
            sa.ForeignKey("companies.id"),
            nullable=False,
        ),
        sa.Column("department_name", sa.String(100), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True),
                  server_default=sa.text("now()"), nullable=False),
        sa.Column("created_by", sa.String(100), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True),
                  server_default=sa.text("now()"), nullable=False),
        sa.Column("updated_by", sa.String(100), nullable=False),
        sa.Column("deleted_at", sa.DateTime(timezone=True)),
        sa.Column("deleted_by", sa.String(100)),
        sa.UniqueConstraint(
            "company_id", "department_name",
            name="uq_department_company_name",
        ),
        sa.UniqueConstraint(
            "company_id", "id",
            name="uq_department_company_id",
        ),
    )

    # ==================================================
    # 6. GRADE CONFIGURATIONS
    # ==================================================

    op.create_table(
        "grade_configurations",
        sa.Column("id", sa.UUID(), primary_key=True),
        sa.Column(
            "company_id",
            sa.UUID(),
            sa.ForeignKey("companies.id"),
            nullable=False,
        ),
        sa.Column("department_id", sa.UUID(), nullable=False),
        sa.Column(
            "grade_id",
            sa.UUID(),
            sa.ForeignKey("grades.id"),
            nullable=False,
        ),
        sa.Column("is_active", sa.Boolean(),
                  server_default=sa.text("true"), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True),
                  server_default=sa.text("now()"), nullable=False),
        sa.Column("created_by", sa.String(100), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True),
                  server_default=sa.text("now()"), nullable=False),
        sa.Column("updated_by", sa.String(100), nullable=False),
        sa.Column("deleted_at", sa.DateTime(timezone=True)),
        sa.Column("deleted_by", sa.String(100)),
        sa.ForeignKeyConstraint(
            ["company_id", "department_id"],
            ["departments.company_id", "departments.id"],
            name="fk_grade_config_department_company",
        ),
        sa.UniqueConstraint(
            "company_id", "department_id", "grade_id",
            name="uq_company_department_grade",
        ),
    )

    # ==================================================
    # 7. POLICIES
    # ==================================================

    op.create_table(
        "policies",
        sa.Column("id", sa.UUID(), primary_key=True),
        sa.Column("policy_code", sa.String(50), nullable=False),
        sa.Column("title", sa.String(200), nullable=False),
        sa.Column("category", sa.String(100), nullable=False),
        sa.Column(
            "country_id",
            sa.UUID(),
            sa.ForeignKey("countries.id"),
            nullable=False,
        ),
        sa.Column("is_active", sa.Boolean(),
                  server_default=sa.text("true"), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True),
                  server_default=sa.text("now()"), nullable=False),
        sa.Column("created_by", sa.String(100), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True),
                  server_default=sa.text("now()"), nullable=False),
        sa.Column("updated_by", sa.String(100), nullable=False),
        sa.Column("deleted_at", sa.DateTime(timezone=True)),
        sa.Column("deleted_by", sa.String(100)),
        sa.UniqueConstraint(
            "country_id", "policy_code",
            name="uq_policy_country_code",
        ),
    )

    # ==================================================
    # 8. POLICY VERSIONS
    # ==================================================

    op.create_table(
        "policy_versions",
        sa.Column("id", sa.UUID(), primary_key=True),
        sa.Column(
            "policy_id",
            sa.UUID(),
            sa.ForeignKey("policies.id"),
            nullable=False,
        ),
        sa.Column("version_number", sa.Integer(), nullable=False),
        sa.Column("effective_from", sa.Date(), nullable=False),
        sa.Column("effective_to", sa.Date(), nullable=True),
        sa.Column("content", sa.Text(), nullable=False),
        sa.Column("is_published", sa.Boolean(),
                  server_default=sa.text("false"), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True),
                  server_default=sa.text("now()"), nullable=False),
        sa.Column("created_by", sa.String(100), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True),
                  server_default=sa.text("now()"), nullable=False),
        sa.Column("updated_by", sa.String(100), nullable=False),
        sa.Column("deleted_at", sa.DateTime(timezone=True)),
        sa.Column("deleted_by", sa.String(100)),
        sa.UniqueConstraint(
            "policy_id", "version_number",
            name="uq_policy_version_number",
        ),
        sa.CheckConstraint(
            "effective_to IS NULL OR effective_to >= effective_from",
            name="ck_policy_version_effective_dates",
        ),
    )

    # ==================================================
    # 9. HOLIDAYS
    # ==================================================

    op.create_table(
        "holidays",
        sa.Column("id", sa.UUID(), primary_key=True),
        sa.Column(
            "country_id",
            sa.UUID(),
            sa.ForeignKey("countries.id"),
            nullable=False,
        ),
        sa.Column(
            "location_id",
            sa.UUID(),
            sa.ForeignKey("locations.id"),
            nullable=True,
        ),
        sa.Column("holiday_name", sa.String(150), nullable=False),
        sa.Column("holiday_date", sa.Date(), nullable=False),
        sa.Column("is_optional", sa.Boolean(),
                  server_default=sa.text("false"), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True),
                  server_default=sa.text("now()"), nullable=False),
        sa.Column("created_by", sa.String(100), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True),
                  server_default=sa.text("now()"), nullable=False),
        sa.Column("updated_by", sa.String(100), nullable=False),
        sa.Column("deleted_at", sa.DateTime(timezone=True)),
        sa.Column("deleted_by", sa.String(100)),
    )

    op.create_index(
        "ix_holidays_country_date",
        "holidays",
        ["country_id", "holiday_date"],
    )

    op.create_index(
        "ix_holidays_location_date",
        "holidays",
        ["location_id", "holiday_date"],
    )

    # ==================================================
    # 10. REPORTING LINES
    # ==================================================

    op.create_table(
        "reporting_lines",
        sa.Column("id", sa.UUID(), primary_key=True),
        sa.Column(
            "employee_id",
            sa.UUID(),
            sa.ForeignKey("employees.id"),
            nullable=False,
        ),
        sa.Column(
            "manager_id",
            sa.UUID(),
            sa.ForeignKey("employees.id"),
            nullable=False,
        ),
        sa.Column("effective_from", sa.Date(), nullable=False),
        sa.Column("effective_to", sa.Date(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True),
                  server_default=sa.text("now()"), nullable=False),
        sa.Column("created_by", sa.String(100), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True),
                  server_default=sa.text("now()"), nullable=False),
        sa.Column("updated_by", sa.String(100), nullable=False),
        sa.Column("deleted_at", sa.DateTime(timezone=True)),
        sa.Column("deleted_by", sa.String(100)),
        sa.CheckConstraint(
            "employee_id <> manager_id",
            name="ck_reporting_line_not_self",
        ),
        sa.CheckConstraint(
            "effective_to IS NULL OR effective_to >= effective_from",
            name="ck_reporting_line_effective_dates",
        ),
    )

    op.create_index(
        "ix_reporting_lines_employee",
        "reporting_lines",
        ["employee_id"],
    )

    op.create_index(
        "ix_reporting_lines_manager",
        "reporting_lines",
        ["manager_id"],
    )

    op.create_index(
        "uq_reporting_line_current_employee",
        "reporting_lines",
        ["employee_id"],
        unique=True,
        postgresql_where=sa.text("effective_to IS NULL"),
    )

    # ==================================================
    # 11. SYNTHETIC MASTER DATA
    # ==================================================

    countries = [
        {
            "id": uuid.UUID("10000000-0000-0000-0000-000000000001"),
            "country_code": "IN",
            "country_name": "India",
        },
        {
            "id": uuid.UUID("10000000-0000-0000-0000-000000000002"),
            "country_code": "GB",
            "country_name": "United Kingdom",
        },
        {
            "id": uuid.UUID("10000000-0000-0000-0000-000000000003"),
            "country_code": "AU",
            "country_name": "Australia",
        },
    ]

    companies = [
        {
            "id": uuid.UUID("20000000-0000-0000-0000-000000000001"),
            "company_code": "HGS",
            "company_name": "HGS",
        }
    ]

    grades = [
        {
            "id": uuid.UUID("30000000-0000-0000-0000-000000000005"),
            "grade_code": "G5",
            "grade_name": "Grade 5",
            "level_rank": 5,
        },
        {
            "id": uuid.UUID("30000000-0000-0000-0000-000000000007"),
            "grade_code": "G7",
            "grade_name": "Grade 7",
            "level_rank": 7,
        },
        {
            "id": uuid.UUID("30000000-0000-0000-0000-000000000008"),
            "grade_code": "G8",
            "grade_name": "Grade 8",
            "level_rank": 8,
        },
    ]

    locations = [
        {
            "id": uuid.UUID("40000000-0000-0000-0000-000000000001"),
            "country_id": countries[0]["id"],
            "office_name": "Bangalore Office",
            "city": "Bangalore",
            "timezone": "Asia/Kolkata",
        },
        {
            "id": uuid.UUID("40000000-0000-0000-0000-000000000002"),
            "country_id": countries[1]["id"],
            "office_name": "London Office",
            "city": "London",
            "timezone": "Europe/London",
        },
        {
            "id": uuid.UUID("40000000-0000-0000-0000-000000000003"),
            "country_id": countries[2]["id"],
            "office_name": "Melbourne Office",
            "city": "Melbourne",
            "timezone": "Australia/Melbourne",
        },
    ]

    departments = [
        {
            "id": uuid.UUID("50000000-0000-0000-0000-000000000001"),
            "company_id": companies[0]["id"],
            "department_name": "Engineering",
        },
        {
            "id": uuid.UUID("50000000-0000-0000-0000-000000000002"),
            "company_id": companies[0]["id"],
            "department_name": "Human Resources",
        },
    ]

    grade_configurations = [
        {
            "id": uuid.UUID("60000000-0000-0000-0000-000000000001"),
            "company_id": companies[0]["id"],
            "department_id": departments[0]["id"],
            "grade_id": grades[0]["id"],
            "is_active": True,
        },
        {
            "id": uuid.UUID("60000000-0000-0000-0000-000000000002"),
            "company_id": companies[0]["id"],
            "department_id": departments[0]["id"],
            "grade_id": grades[1]["id"],
            "is_active": True,
        },
        {
            "id": uuid.UUID("60000000-0000-0000-0000-000000000003"),
            "company_id": companies[0]["id"],
            "department_id": departments[0]["id"],
            "grade_id": grades[2]["id"],
            "is_active": True,
        },
        {
            "id": uuid.UUID("60000000-0000-0000-0000-000000000004"),
            "company_id": companies[0]["id"],
            "department_id": departments[1]["id"],
            "grade_id": grades[0]["id"],
            "is_active": True,
        },
    ]

    # Insert master records.
    connection = op.get_bind()

    for table_name, records in [
        ("countries", countries),
        ("companies", companies),
        ("grades", grades),
        ("locations", locations),
        ("departments", departments),
        ("grade_configurations", grade_configurations),
    ]:
        columns = list(records[0].keys())

        insert_columns = ", ".join(
            columns + ["created_by", "updated_by"]
        )

        values = ", ".join(
            [f":{column}" for column in columns]
            + ["'migration'", "'migration'"]
        )

        connection.execute(
            sa.text(
                f"INSERT INTO {table_name} ({insert_columns}) "
                f"VALUES ({values})"
            ),
            records,
        )

    # ==================================================
    # 12. SYNTHETIC POLICIES AND POLICY VERSIONS
    # ==================================================

    policy_records = []

    for index, country in enumerate(countries, start=1):
        policy_records.append({
            "id": uuid.UUID(
                f"70000000-0000-0000-0000-{index:012d}"
            ),
            "policy_code": "LEAVE-001",
            "title": "Leave Policy",
            "category": "Leave",
            "country_id": country["id"],
            "is_active": True,
        })

    connection.execute(
        sa.text("""
            INSERT INTO policies (
                id, policy_code, title, category, country_id,
                is_active, created_by, updated_by
            )
            VALUES (
                :id, :policy_code, :title, :category, :country_id,
                :is_active, 'migration', 'migration'
            )
        """),
        policy_records,
    )

    policy_version_records = []

    for index, policy in enumerate(policy_records, start=1):
        policy_version_records.append({
            "id": uuid.UUID(
                f"71000000-0000-0000-0000-{index:012d}"
            ),
            "policy_id": policy["id"],
            "version_number": 1,
            "effective_from": date(2026, 1, 1),
            "effective_to": None,
            "content": (
                "Synthetic demonstration policy. "
                "This content is sample data and is not an official "
                "HGS policy. Replace it with approved policy content "
                "before production use."
            ),
            "is_published": True,
        })

    connection.execute(
        sa.text("""
            INSERT INTO policy_versions (
                id, policy_id, version_number, effective_from,
                effective_to, content, is_published,
                created_by, updated_by
            )
            VALUES (
                :id, :policy_id, :version_number, :effective_from,
                :effective_to, :content, :is_published,
                'migration', 'migration'
            )
        """),
        policy_version_records,
    )

    # ==================================================
    # 13. SYNTHETIC HOLIDAY DATA
    # ==================================================

    holiday_records = [
        {
            "id": uuid.UUID("80000000-0000-0000-0000-000000000001"),
            "country_id": countries[0]["id"],
            "location_id": None,
            "holiday_name": "Sample India Public Holiday",
            "holiday_date": date(2026, 1, 26),
            "is_optional": False,
        },
        {
            "id": uuid.UUID("80000000-0000-0000-0000-000000000002"),
            "country_id": countries[1]["id"],
            "location_id": None,
            "holiday_name": "Sample UK Public Holiday",
            "holiday_date": date(2026, 1, 1),
            "is_optional": False,
        },
        {
            "id": uuid.UUID("80000000-0000-0000-0000-000000000003"),
            "country_id": countries[2]["id"],
            "location_id": None,
            "holiday_name": "Sample Australia Public Holiday",
            "holiday_date": date(2026, 1, 26),
            "is_optional": False,
        },
    ]

    connection.execute(
        sa.text("""
            INSERT INTO holidays (
                id, country_id, location_id, holiday_name,
                holiday_date, is_optional, created_by, updated_by
            )
            VALUES (
                :id, :country_id, :location_id, :holiday_name,
                :holiday_date, :is_optional, 'migration', 'migration'
            )
        """),
        holiday_records,
    )

    # ==================================================
    # 14. ADD EMPLOYEE FOREIGN-KEY COLUMNS
    # ==================================================

    for column_name in [
        "country_id",
        "company_id",
        "department_id",
        "location_id",
        "grade_id",
    ]:
        op.add_column(
            "employees",
            sa.Column(column_name, sa.UUID(), nullable=True),
        )

    # ==================================================
    # 15. BACKFILL EXISTING EMPLOYEE DATA
    # ==================================================

    # Country mapping: India -> IN, UK -> GB.
    connection.execute(
        sa.text("""
            UPDATE employees e
            SET country_id = c.id
            FROM countries c
            WHERE
                UPPER(TRIM(e.country)) = UPPER(c.country_name)
                OR UPPER(TRIM(e.country)) = c.country_code
                OR (
                    UPPER(TRIM(e.country)) = 'UK'
                    AND c.country_code = 'GB'
                )
        """)
    )

    # Company mapping.
    connection.execute(
        sa.text("""
            UPDATE employees e
            SET company_id = c.id
            FROM companies c
            WHERE c.company_code = 'HGS'
        """)
    )

    # Department mapping.
    connection.execute(
        sa.text("""
            UPDATE employees e
            SET department_id = d.id
            FROM departments d
            WHERE
                LOWER(TRIM(d.department_name)) =
                LOWER(TRIM(e.department))
                AND d.company_id = e.company_id
        """)
    )

    # Location mapping.
    connection.execute(
        sa.text("""
            UPDATE employees e
            SET location_id = l.id
            FROM locations l
            WHERE
                LOWER(TRIM(l.city)) = LOWER(TRIM(e.location))
                AND l.country_id = e.country_id
        """)
    )

    # Grade mapping.
    connection.execute(
        sa.text("""
            UPDATE employees e
            SET grade_id = g.id
            FROM grades g
            WHERE
                UPPER(TRIM(g.grade_code)) =
                UPPER(TRIM(e.grade))
        """)
    )

    # ==================================================
    # 16. VALIDATE EMPLOYEE MAPPINGS
    # ==================================================

    unmapped_employees = connection.execute(
        sa.text("""
            SELECT employee_code
            FROM employees
            WHERE
                country_id IS NULL
                OR company_id IS NULL
                OR department_id IS NULL
                OR location_id IS NULL
                OR grade_id IS NULL
        """)
    ).fetchall()

    if unmapped_employees:
        employee_codes = [
            row.employee_code for row in unmapped_employees
        ]

        raise RuntimeError(
            f"Employee mapping failed for: {employee_codes}"
        )

    # Validate that every employee has an active grade configuration.
    invalid_grade_configs = connection.execute(
        sa.text("""
            SELECT e.employee_code
            FROM employees e
            LEFT JOIN grade_configurations gc
                ON gc.company_id = e.company_id
                AND gc.department_id = e.department_id
                AND gc.grade_id = e.grade_id
                AND gc.is_active = TRUE
                AND gc.deleted_at IS NULL
            WHERE gc.id IS NULL
        """)
    ).fetchall()

    if invalid_grade_configs:
        employee_codes = [
            row.employee_code for row in invalid_grade_configs
        ]

        raise RuntimeError(
            f"Invalid grade configuration for: {employee_codes}"
        )

    # ==================================================
    # 17. MIGRATE EXISTING REPORTING RELATIONSHIPS
    # ==================================================

    # Existing manager_id values are copied to reporting_lines.
    # The original manager_id column is preserved for now.

    existing_reporting_lines = connection.execute(
        sa.text("""
            SELECT id, manager_id
            FROM employees
            WHERE manager_id IS NOT NULL
        """)
    ).fetchall()

    for employee in existing_reporting_lines:

        if employee.id == employee.manager_id:
            raise RuntimeError(
                f"Employee {employee.id} cannot report to themselves."
            )

        connection.execute(
            sa.text("""
                INSERT INTO reporting_lines (
                    id,
                    employee_id,
                    manager_id,
                    effective_from,
                    created_by,
                    updated_by
                )
                VALUES (
                    :id,
                    :employee_id,
                    :manager_id,
                    :effective_from,
                    'migration',
                    'migration'
                )
            """),
            {
                "id": uuid.uuid4(),
                "employee_id": employee.id,
                "manager_id": employee.manager_id,
                "effective_from": date.today(),
            },
        )

    # ==================================================
    # 18. ADD EMPLOYEE FOREIGN-KEY CONSTRAINTS
    # ==================================================

    op.create_foreign_key(
        "fk_employee_country",
        "employees",
        "countries",
        ["country_id"],
        ["id"],
    )

    op.create_foreign_key(
        "fk_employee_company",
        "employees",
        "companies",
        ["company_id"],
        ["id"],
    )

    op.create_foreign_key(
        "fk_employee_department",
        "employees",
        "departments",
        ["department_id"],
        ["id"],
    )

    op.create_foreign_key(
        "fk_employee_location",
        "employees",
        "locations",
        ["location_id"],
        ["id"],
    )

    op.create_foreign_key(
        "fk_employee_grade",
        "employees",
        "grades",
        ["grade_id"],
        ["id"],
    )

    op.create_foreign_key(
        "fk_employee_grade_configuration",
        "employees",
        "grade_configurations",
        ["company_id", "department_id", "grade_id"],
        ["company_id", "department_id", "grade_id"],
    )

    # ==================================================
    # 19. MAKE EMPLOYEE FOREIGN KEYS MANDATORY
    # ==================================================

    for column_name in [
        "country_id",
        "company_id",
        "department_id",
        "location_id",
        "grade_id",
    ]:
        op.alter_column(
            "employees",
            column_name,
            existing_type=sa.UUID(),
            nullable=False,
        )


def downgrade() -> None:
    """Revert the multi-country HR schema."""

    # Remove employee constraints.
    op.drop_constraint(
        "fk_employee_grade_configuration",
        "employees",
        type_="foreignkey",
    )

    for constraint_name in [
        "fk_employee_grade",
        "fk_employee_location",
        "fk_employee_department",
        "fk_employee_company",
        "fk_employee_country",
    ]:
        op.drop_constraint(
            constraint_name,
            "employees",
            type_="foreignkey",
        )

    # Remove new employee columns.
    for column_name in [
        "grade_id",
        "location_id",
        "department_id",
        "company_id",
        "country_id",
    ]:
        op.drop_column("employees", column_name)

    # Drop reporting lines.
    op.drop_index(
        "uq_reporting_line_current_employee",
        table_name="reporting_lines",
    )
    op.drop_index(
        "ix_reporting_lines_manager",
        table_name="reporting_lines",
    )
    op.drop_index(
        "ix_reporting_lines_employee",
        table_name="reporting_lines",
    )
    op.drop_table("reporting_lines")

    # Drop holidays.
    op.drop_index(
        "ix_holidays_location_date",
        table_name="holidays",
    )
    op.drop_index(
        "ix_holidays_country_date",
        table_name="holidays",
    )
    op.drop_table("holidays")

    # Drop policy tables.
    op.drop_table("policy_versions")
    op.drop_table("policies")

    # Drop grade configuration and master tables.
    op.drop_table("grade_configurations")
    op.drop_table("departments")
    op.drop_table("locations")
    op.drop_table("grades")
    op.drop_table("companies")
    op.drop_table("countries")