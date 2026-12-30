from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.security import get_current_employee
from app.database import get_db
from app.services.employee_service import EmployeeService
from app.schemas.employee import EmployeeProfile

router = APIRouter()


@router.get("/me/profile", response_model=EmployeeProfile)
def get_my_profile(
    employee_code: str = Depends(get_current_employee),
    db: Session = Depends(get_db)
):
    employee_profile = EmployeeService.get_employee_profile(
        db=db,
        employee_code=employee_code
    )

    if employee_profile is None:
        raise HTTPException(
            status_code=404,
            detail="Employee profile not found"
        )

    return employee_profile