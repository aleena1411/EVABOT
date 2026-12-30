from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.core.security import get_current_employee
from app.services.policy_service import PolicyService
from app.schemas.policy import PolicyListResponse

router = APIRouter()


@router.get("/policies", response_model=PolicyListResponse)
def get_policies(
    country_code: str | None = Query(default=None, min_length=2, max_length=2),
    limit: int = Query(default=10, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    employee_code: str = Depends(get_current_employee),
    db: Session = Depends(get_db)
):
    try:
        return PolicyService.get_policies(
            db=db,
            country_code=country_code,
            limit=limit,
            offset=offset
        )
    except ValueError as exc:
        raise HTTPException(
            status_code=400,
            detail=str(exc)
        )