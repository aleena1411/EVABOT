from sqlalchemy.orm import Session

from app.repositories.policy_repository import PolicyRepository


class PolicyService:

    @staticmethod
    def get_policies(
        db: Session,
        country_code: str | None,
        limit: int,
        offset: int
    ):
        if limit < 1 or limit > 100:
            raise ValueError("Limit must be between 1 and 100")

        if offset < 0:
            raise ValueError("Offset cannot be negative")

        if country_code:
            country_code = country_code.strip().upper()

        return PolicyRepository.get_policies(
            db=db,
            country_code=country_code,
            limit=limit,
            offset=offset
        )