from pydantic import BaseModel, EmailStr, ConfigDict


class EmployeeProfile(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    employee_code: str
    first_name: str
    last_name: str
    email: EmailStr
    department: str
    designation: str
    grade: str
    country: str
    location: str
    policy_group: str