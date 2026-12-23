from app.database import SessionLocal
from app.models.employee import Employee


def seed_employees():
    db = SessionLocal()

    try:
        employees = [
            Employee(
                employee_code="EMP001",
                first_name="Alex",
                last_name="Morgan",
                email="alex@example.com",
                department="Engineering",
                designation="Software Engineer",
                grade="G7",
                country="India",
                location="Bangalore",
                policy_group="INDIA",
                created_by="seed_script",
                updated_by="seed_script",
            ),
            Employee(
                employee_code="EMP002",
                first_name="Jordan",
                last_name="Lee",
                email="jordan@example.com",
                department="Human Resources",
                designation="HR Executive",
                grade="G5",
                country="UK",
                location="London",
                policy_group="UK",
                created_by="seed_script",
                updated_by="seed_script",
            ),
        ]

        for employee in employees:
            existing_employee = (
                db.query(Employee)
                .filter(Employee.employee_code == employee.employee_code)
                .first()
            )

            if existing_employee is None:
                db.add(employee)
                print(f"Added employee: {employee.employee_code}")
            else:
                print(f"Employee already exists: {employee.employee_code}")

        db.commit()
        print("Synthetic employees seeded successfully!")

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


if __name__ == "__main__":
    seed_employees()