from datetime import date

from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.policy import Policy
from app.models.policy_version import PolicyVersion
from app.models.country import Country


class PolicyRepository:

    @staticmethod
    def get_policies(
        db: Session,
        country_code: str | None,
        limit: int,
        offset: int
    ):

        today = date.today()

        query = (
            db.query(
                Policy.policy_code,
                Policy.title,
                Policy.category,
                Country.country_code,
                Country.country_name,
                PolicyVersion.version_number,
                PolicyVersion.effective_from,
                PolicyVersion.effective_to,
                PolicyVersion.content
            )
            .join(
                Country,
                Policy.country_id == Country.id
            )
            .join(
                PolicyVersion,
                PolicyVersion.policy_id == Policy.id
            )
            .filter(
                Policy.is_active.is_(True),
                Policy.deleted_at.is_(None),
                PolicyVersion.is_published.is_(True),
                PolicyVersion.deleted_at.is_(None),
                PolicyVersion.effective_from <= today,
                (
                    PolicyVersion.effective_to.is_(None)
                    | (PolicyVersion.effective_to >= today)
                ),
                Country.deleted_at.is_(None)
            )
        )

        if country_code:
            query = query.filter(
                func.upper(Country.country_code) == country_code.upper()
            )

        total = query.count()

        results = (
            query
            .order_by(
                Policy.policy_code,
                PolicyVersion.version_number.desc()
            )
            .limit(limit)
            .offset(offset)
            .all()
        )

        items = [
            {
                "policy_code": row.policy_code,
                "title": row.title,
                "category": row.category,
                "country_code": row.country_code,
                "country_name": row.country_name,
                "version_number": row.version_number,
                "effective_from": row.effective_from,
                "effective_to": row.effective_to,
                "content": row.content
            }
            for row in results
        ]

        return {
            "total": total,
            "limit": limit,
            "offset": offset,
            "items": items
        }