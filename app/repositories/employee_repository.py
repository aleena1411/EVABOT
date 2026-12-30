from datetime import date

from sqlalchemy.orm import Session, aliased

from app.models.employee import Employee
from app.models.department import Department
from app.models.grade import Grade
from app.models.country import Country
from app.models.location import Location
from app.models.reporting_line import ReportingLine


class EmployeeRepository:

    @staticmethod
    def get_profile_by_employee_code(
        db: Session,
        employee_code: str
    ):

        Manager = aliased(Employee)
        today = date.today()

        result = (
            db.query(
                Employee,
                Department.department_name,
                Grade.grade_code,
                Country.country_name,
                Location.city,
                Manager.first_name,
                Manager.last_name
            )
            .join(
                Department,
                Employee.department_id == Department.id
            )
            .join(
                Grade,
                Employee.grade_id == Grade.id
            )
            .join(
                Country,
                Employee.country_id == Country.id
            )
            .join(
                Location,
                Employee.location_id == Location.id
            )
            .outerjoin(
                ReportingLine,
                (ReportingLine.employee_id == Employee.id)
                & (ReportingLine.effective_from <= today)
                & (
                    (ReportingLine.effective_to.is_(None))
                    | (ReportingLine.effective_to >= today)
                )
                & (ReportingLine.deleted_at.is_(None))
            )
            .outerjoin(
                Manager,
                (ReportingLine.manager_id == Manager.id)
                & (Manager.deleted_at.is_(None))
                & (Manager.is_active.is_(True))
            )
            .filter(
                Employee.employee_code == employee_code,
                Employee.deleted_at.is_(None),
                Employee.is_active.is_(True)
            )
            .first()
        )

        if result is None:
            return None

        (
            employee,
            department_name,
            grade_code,
            country_name,
            city,
            manager_first_name,
            manager_last_name
        ) = result

        reporting_manager = None

        if manager_first_name and manager_last_name:
            reporting_manager = (
                f"{manager_first_name} {manager_last_name}"
            )

        return {
            "employee_code": employee.employee_code,
            "first_name": employee.first_name,
            "last_name": employee.last_name,
            "email": employee.email,
            "department": department_name,
            "designation": employee.designation,
            "grade": grade_code,
            "country": country_name,
            "location": city,
            "reporting_manager": reporting_manager
        }