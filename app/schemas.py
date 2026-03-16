from pydantic import BaseModel

class EmployeeBase(BaseModel):
    full_name: str
    job_title: str
    country: str
    salary: float

class EmployeeCreate(EmployeeBase):
    pass

class Employee(EmployeeBase):
    id: int

    class Config:
        from_attributes = True

class SalaryCalculation(BaseModel):
    employee_id: int
    full_name: str
    gross_salary: float
    deductions: float
    net_salary: float
