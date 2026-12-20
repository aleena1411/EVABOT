from fastapi import APIRouter, Depends, HTTPException

from app.core.security import get_current_employee
from app.data.employees import employees
from app.schemas.employee import EmployeeProfile

router = APIRouter()


@router.get("/me/profile", response_model=EmployeeProfile)
async def get_my_profile(
    employee_id: str = Depends(get_current_employee)
):
    employee = employees.get(employee_id)

    if employee is None:
        raise HTTPException(
            status_code=404,
            detail="Employee profile not found"
        )

    return employee