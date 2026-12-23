from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.security import get_current_employee
from app.database import get_db
from app.models.employee import Employee
from app.schemas.employee import EmployeeProfile

router = APIRouter()


@router.get("/me/profile", response_model=EmployeeProfile)
def get_my_profile(
    employee_code: str = Depends(get_current_employee),
    db: Session = Depends(get_db)
):
    employee = (
        db.query(Employee)
        .filter(
            Employee.employee_code == employee_code,
            Employee.deleted_at.is_(None),
            Employee.is_active.is_(True)
        )
        .first()
    )

    if employee is None:
        raise HTTPException(
            status_code=404,
            detail="Employee profile not found"
        )

    return employee