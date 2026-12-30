from datetime import date

from app.database import SessionLocal
from app.models.employee import Employee
from app.models.country import Country
from app.models.company import Company
from app.models.department import Department
from app.models.grade import Grade
from app.models.location import Location
from app.models.grade_configuration import GradeConfiguration
from app.models.reporting_line import ReportingLine
from app.models.policy import Policy
from app.models.policy_version import PolicyVersion
from app.models.holiday import Holiday


SEED_USER = "seed_script"


def get_existing_record(db, model, **filters):
    return (
        db.query(model)
        .filter(
            *[
                getattr(model, key) == value
                for key, value in filters.items()
            ],
            model.deleted_at.is_(None),
        )
        .first()
    )


def seed_employees(db):
    company = get_existing_record(
        db, Company, company_code="HGS"
    )

    if not company:
        raise ValueError("Company HGS not found.")

    employees = [
        {
            "employee_code": "EMP001",
            "first_name": "Alex",
            "last_name": "Morgan",
            "email": "alex@example.com",
            "designation": "Software Engineer",
            "country_code": "IN",
            "department_name": "Engineering",
            "grade_code": "G7",
            "city": "Bangalore",
        },
        {
            "employee_code": "EMP002",
            "first_name": "Jordan",
            "last_name": "Lee",
            "email": "jordan@example.com",
            "designation": "HR Executive",
            "country_code": "GB",
            "department_name": "Human Resources",
            "grade_code": "G5",
            "city": "London",
        },
        {
            "employee_code": "EMP003",
            "first_name": "Taylor",
            "last_name": "Smith",
            "email": "taylor@example.com",
            "designation": "Engineering Manager",
            "country_code": "IN",
            "department_name": "Engineering",
            "grade_code": "G8",
            "city": "Bangalore",
        },
    ]

    for data in employees:
        if get_existing_record(
            db, Employee, employee_code=data["employee_code"]
        ):
            print(f"Employee already exists: {data['employee_code']}")
            continue

        country = get_existing_record(
            db, Country, country_code=data["country_code"]
        )
        department = get_existing_record(
            db,
            Department,
            company_id=company.id,
            department_name=data["department_name"],
        )
        grade = get_existing_record(
            db, Grade, grade_code=data["grade_code"]
        )
        location = get_existing_record(
            db,
            Location,
            country_id=country.id,
            city=data["city"],
        ) if country else None

        if not all([country, department, grade, location]):
            raise ValueError(
                f"Missing master data for {data['employee_code']}."
            )

        grade_configuration = get_existing_record(
            db,
            GradeConfiguration,
            company_id=company.id,
            department_id=department.id,
            grade_id=grade.id,
        )

        if not grade_configuration or not grade_configuration.is_active:
            raise ValueError(
                f"Invalid grade configuration for "
                f"{data['department_name']} - {data['grade_code']}."
            )

        db.add(
            Employee(
                employee_code=data["employee_code"],
                first_name=data["first_name"],
                last_name=data["last_name"],
                email=data["email"],
                designation=data["designation"],
                country_id=country.id,
                company_id=company.id,
                department_id=department.id,
                location_id=location.id,
                grade_id=grade.id,
                is_active=True,
                created_by=SEED_USER,
                updated_by=SEED_USER,
            )
        )

        print(f"Added employee: {data['employee_code']}")

    db.flush()

    employee = get_existing_record(
        db, Employee, employee_code="EMP001"
    )
    manager = get_existing_record(
        db, Employee, employee_code="EMP003"
    )

    if not employee or not manager:
        raise ValueError("Employee or manager not found.")

    reporting_line = (
        db.query(ReportingLine)
        .filter(
            ReportingLine.employee_id == employee.id,
            ReportingLine.effective_to.is_(None),
            ReportingLine.deleted_at.is_(None),
        )
        .first()
    )

    if not reporting_line:
        db.add(
            ReportingLine(
                employee_id=employee.id,
                manager_id=manager.id,
                effective_from=date.today(),
                created_by=SEED_USER,
                updated_by=SEED_USER,
            )
        )
        print("Assigned Taylor Smith as manager of Alex Morgan.")
    else:
        print("Reporting relationship already exists for EMP001.")


def seed_policies(db):
    countries = (
        db.query(Country)
        .filter(Country.deleted_at.is_(None))
        .all()
    )

    for country in countries:
        policy = get_existing_record(
            db,
            Policy,
            country_id=country.id,
            policy_code="ATTEND-001",
        )

        if not policy:
            policy = Policy(
                policy_code="ATTEND-001",
                title="Sample Attendance Policy",
                category="Attendance",
                country_id=country.id,
                is_active=True,
                created_by=SEED_USER,
                updated_by=SEED_USER,
            )
            db.add(policy)
            db.flush()

            print(f"Added attendance policy for {country.country_name}")

        versions = [
            {
                "version_number": 1,
                "effective_from": date(2026, 1, 1),
                "effective_to": date(2026, 12, 31),
            },
            {
                "version_number": 2,
                "effective_from": date(2027, 1, 1),
                "effective_to": None,
            },
        ]

        for version in versions:
            existing = get_existing_record(
                db,
                PolicyVersion,
                policy_id=policy.id,
                version_number=version["version_number"],
            )

            if existing:
                print(
                    f"Policy version already exists: "
                    f"{country.country_code} v{version['version_number']}"
                )
                continue

            db.add(
                PolicyVersion(
                    policy_id=policy.id,
                    version_number=version["version_number"],
                    effective_from=version["effective_from"],
                    effective_to=version["effective_to"],
                    content=(
                        "SYNTHETIC DEMO DATA - NOT AN OFFICIAL HGS POLICY. "
                        "Created exclusively for EVABOT development."
                    ),
                    is_published=True,
                    created_by=SEED_USER,
                    updated_by=SEED_USER,
                )
            )

            print(
                f"Added {country.country_code} policy "
                f"version {version['version_number']}"
            )


def seed_holidays(db):
    holiday_data = [
        {
            "country_code": "IN",
            "city": None,
            "holiday_name": "Sample India National Holiday",
            "holiday_date": date(2027, 1, 26),
            "is_optional": False,
        },
        {
            "country_code": "GB",
            "city": None,
            "holiday_name": "Sample UK National Holiday",
            "holiday_date": date(2027, 1, 1),
            "is_optional": False,
        },
        {
            "country_code": "AU",
            "city": None,
            "holiday_name": "Sample Australia National Holiday",
            "holiday_date": date(2027, 1, 26),
            "is_optional": False,
        },
        {
            "country_code": "IN",
            "city": "Bangalore",
            "holiday_name": "Sample Bangalore Local Holiday",
            "holiday_date": date(2027, 3, 1),
            "is_optional": True,
        },
        {
            "country_code": "GB",
            "city": "London",
            "holiday_name": "Sample London Local Holiday",
            "holiday_date": date(2027, 3, 1),
            "is_optional": True,
        },
    ]

    for data in holiday_data:
        country = get_existing_record(
            db, Country, country_code=data["country_code"]
        )

        if not country:
            raise ValueError(
                f"Country {data['country_code']} not found."
            )

        location = None

        if data["city"]:
            location = get_existing_record(
                db,
                Location,
                country_id=country.id,
                city=data["city"],
            )

            if not location:
                raise ValueError(
                    f"Location {data['city']} not found."
                )

        query = db.query(Holiday).filter(
            Holiday.country_id == country.id,
            Holiday.holiday_name == data["holiday_name"],
            Holiday.holiday_date == data["holiday_date"],
            Holiday.deleted_at.is_(None),
        )

        if location:
            query = query.filter(
                Holiday.location_id == location.id
            )
        else:
            query = query.filter(
                Holiday.location_id.is_(None)
            )

        if query.first():
            print(
                f"Holiday already exists: {data['holiday_name']}"
            )
            continue

        db.add(
            Holiday(
                country_id=country.id,
                location_id=location.id if location else None,
                holiday_name=data["holiday_name"],
                holiday_date=data["holiday_date"],
                is_optional=data["is_optional"],
                created_by=SEED_USER,
                updated_by=SEED_USER,
            )
        )

        print(f"Added holiday: {data['holiday_name']}")


def run_seed():
    db = SessionLocal()

    try:
        seed_employees(db)
        seed_policies(db)
        seed_holidays(db)

        db.commit()

        print("\nEVABOT synthetic data seeding completed successfully!")

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


if __name__ == "__main__":
    run_seed()
