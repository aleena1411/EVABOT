from sqlalchemy.orm import Session

from app.repositories.employee_repository import EmployeeRepository


class EmployeeService:

    @staticmethod
    def get_employee_profile(
        db: Session,
        employee_code: str
    ):
        """
        Retrieve an employee profile using the repository.
        """

        employee_profile = (
            EmployeeRepository.get_profile_by_employee_code(
                db=db,
                employee_code=employee_code
            )
        )

        return employee_profile