from datetime import date

from sqlalchemy.orm import Session

from app.repositories.holiday_repository import HolidayRepository


class HolidayService:

    @staticmethod
    def get_holidays(
        db: Session,
        country_code: str | None,
        city: str | None,
        from_date: date | None,
        to_date: date | None,
        limit: int,
        offset: int
    ):
        if limit < 1 or limit > 100:
            raise ValueError("Limit must be between 1 and 100")

        if offset < 0:
            raise ValueError("Offset cannot be negative")

        if from_date and to_date and from_date > to_date:
            raise ValueError("from_date cannot be later than to_date")

        if country_code:
            country_code = country_code.strip().upper()

        if city:
            city = city.strip()

        return HolidayRepository.get_holidays(
            db=db,
            country_code=country_code,
            city=city,
            from_date=from_date,
            to_date=to_date,
            limit=limit,
            offset=offset
        )