from pathlib import Path

from fastapi import Header, HTTPException, status
from pydantic_settings import BaseSettings, SettingsConfigDict


class EmployeeAPIKeys(BaseSettings):
    employee_api_key_emp001: str
    employee_api_key_emp002: str

    model_config = SettingsConfigDict(
        env_file=Path(__file__).resolve().parents[2] / ".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


api_keys = EmployeeAPIKeys()


def get_current_employee(
    x_api_key: str = Header(...)
) -> str:

    employee_keys = {
        api_keys.employee_api_key_emp001: "EMP001",
        api_keys.employee_api_key_emp002: "EMP002"
    }

    employee_id = employee_keys.get(x_api_key)

    if employee_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid API key"
        )

    return employee_id