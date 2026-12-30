from datetime import date

from pydantic import BaseModel, ConfigDict


class PolicyResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    policy_code: str
    title: str
    category: str
    country_code: str
    country_name: str
    version_number: int
    effective_from: date
    effective_to: date | None
    content: str


class PolicyListResponse(BaseModel):
    total: int
    limit: int
    offset: int
    items: list[PolicyResponse]