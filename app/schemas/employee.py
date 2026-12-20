from pydantic import BaseModel, EmailStr


class EmployeeProfile(BaseModel):
    employee_id: str
    first_name: str
    last_name: str
    email: EmailStr
    department: str
    designation: str
    grade: str
    country: str
    location: str
    reporting_manager: str