from datetime import date

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.core.security import get_current_employee
from app.database import get_db
from app.schemas.holiday import HolidayListResponse
from app.services.holiday_service import HolidayService

router = APIRouter()


@router.get("/holidays", response_model=HolidayListResponse)
def get_holidays(
    country_code: str | None = Query(default=None, min_length=2, max_length=2),
    city: str | None = Query(default=None, min_length=1, max_length=100),
    from_date: date | None = Query(default=None),
    to_date: date | None = Query(default=None),
    limit: int = Query(default=10, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    employee_code: str = Depends(get_current_employee),
    db: Session = Depends(get_db)
):
    try:
        return HolidayService.get_holidays(
            db=db,
            country_code=country_code,
            city=city,
            from_date=from_date,
            to_date=to_date,
            limit=limit,
            offset=offset
        )
    except ValueError as exc:
        raise HTTPException(
            status_code=400,
            detail=str(exc)
        )