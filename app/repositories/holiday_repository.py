from sqlalchemy.orm import Session

from app.models.holiday import Holiday
from app.models.country import Country
from app.models.location import Location


class HolidayRepository:

    @staticmethod
    def get_holidays(
        db: Session,
        country_code: str | None,
        city: str | None,
        from_date,
        to_date,
        limit: int,
        offset: int
    ):
        query = (
            db.query(
                Holiday.holiday_name,
                Holiday.holiday_date,
                Country.country_code,
                Country.country_name,
                Location.city,
                Holiday.is_optional
            )
            .join(
                Country,
                Holiday.country_id == Country.id
            )
            .outerjoin(
                Location,
                Holiday.location_id == Location.id
            )
            .filter(
                Holiday.deleted_at.is_(None),
                Country.deleted_at.is_(None)
            )
        )

        if country_code:
            query = query.filter(
                Country.country_code == country_code.upper()
            )

        if city:
            query = query.filter(
                Location.city.ilike(city)
            )

        if from_date:
            query = query.filter(
                Holiday.holiday_date >= from_date
            )

        if to_date:
            query = query.filter(
                Holiday.holiday_date <= to_date
            )

        total = query.count()

        results = (
            query
            .order_by(Holiday.holiday_date.asc())
            .limit(limit)
            .offset(offset)
            .all()
        )

        items = [
            {
                "holiday_name": row.holiday_name,
                "holiday_date": row.holiday_date,
                "country_code": row.country_code,
                "country_name": row.country_name,
                "city": row.city,
                "is_optional": row.is_optional
            }
            for row in results
        ]

        return {
            "total": total,
            "limit": limit,
            "offset": offset,
            "items": items
        }