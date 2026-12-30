from datetime import date

from pydantic import BaseModel


class HolidayResponse(BaseModel):
    holiday_name: str
    holiday_date: date
    country_code: str
    country_name: str
    city: str | None = None
    is_optional: bool


class HolidayListResponse(BaseModel):
    total: int
    limit: int
    offset: int
    items: list[HolidayResponse]