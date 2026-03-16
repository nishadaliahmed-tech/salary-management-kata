from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List

from . import models, schemas, database

# Create database tables
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Salary Management API")


# ROOT API
@app.get("/")
def root():
    return {"message": "Salary Management API Running"}


# CREATE EMPLOYEE
@app.post("/employees/", response_model=schemas.Employee, status_code=201)
def create_employee(employee: schemas.EmployeeCreate, db: Session = Depends(database.get_db)):

    db_employee = models.Employee(**employee.model_dump())

    db.add(db_employee)
    db.commit()
    db.refresh(db_employee)

    return db_employee


# GET ALL EMPLOYEES
@app.get("/employees/", response_model=List[schemas.Employee])
def get_all_employees(db: Session = Depends(database.get_db)):

    employees = db.query(models.Employee).all()

    return employees


# GET EMPLOYEE BY ID
@app.get("/employees/{emp_id}", response_model=schemas.Employee)
def get_employee(emp_id: int, db: Session = Depends(database.get_db)):

    emp = db.query(models.Employee).filter(models.Employee.id == emp_id).first()

    if not emp:
        raise HTTPException(status_code=404, detail="Employee not found")

    return emp


# UPDATE EMPLOYEE
@app.put("/employees/{emp_id}", response_model=schemas.Employee)
def update_employee(emp_id: int, employee: schemas.EmployeeCreate, db: Session = Depends(database.get_db)):

    emp = db.query(models.Employee).filter(models.Employee.id == emp_id).first()

    if not emp:
        raise HTTPException(status_code=404, detail="Employee not found")

    emp.full_name = employee.full_name
    emp.job_title = employee.job_title
    emp.country = employee.country
    emp.salary = employee.salary

    db.commit()
    db.refresh(emp)

    return emp


# DELETE EMPLOYEE
@app.delete("/employees/{emp_id}")
def delete_employee(emp_id: int, db: Session = Depends(database.get_db)):

    emp = db.query(models.Employee).filter(models.Employee.id == emp_id).first()

    if not emp:
        raise HTTPException(status_code=404, detail="Employee not found")

    db.delete(emp)
    db.commit()

    return {"message": "Employee deleted successfully"}


# SALARY CALCULATION
@app.get("/employees/{emp_id}/calculate-salary", response_model=schemas.SalaryCalculation)
def calculate_salary(emp_id: int, db: Session = Depends(database.get_db)):

    emp = db.query(models.Employee).filter(models.Employee.id == emp_id).first()

    if not emp:
        raise HTTPException(status_code=404, detail="Employee not found")

    tax_rate = 0.0
    country_lower = emp.country.lower()

    if country_lower == "india":
        tax_rate = 0.10
    elif country_lower == "united states":
        tax_rate = 0.12

    deductions = emp.salary * tax_rate

    return {
        "employee_id": emp.id,
        "full_name": emp.full_name,
        "gross_salary": emp.salary,
        "deductions": deductions,
        "net_salary": emp.salary - deductions
    }


# SALARY METRICS BY COUNTRY
@app.get("/metrics/country/{country}")
def salary_metrics_country(country: str, db: Session = Depends(database.get_db)):

    result = db.query(
        func.min(models.Employee.salary).label("min_salary"),
        func.max(models.Employee.salary).label("max_salary"),
        func.avg(models.Employee.salary).label("avg_salary")
    ).filter(models.Employee.country == country).first()

    if not result or result.min_salary is None:
        raise HTTPException(status_code=404, detail="No employees found for this country")

    return {
        "country": country,
        "min_salary": result.min_salary,
        "max_salary": result.max_salary,
        "avg_salary": result.avg_salary
    }


# SALARY METRICS BY JOB TITLE
@app.get("/metrics/job/{job_title}")
def salary_metrics_job(job_title: str, db: Session = Depends(database.get_db)):

    avg_salary = db.query(func.avg(models.Employee.salary)).filter(
        models.Employee.job_title == job_title
    ).scalar()

    if avg_salary is None:
        raise HTTPException(status_code=404, detail="No employees found for this job title")

    return {
        "job_title": job_title,
        "average_salary": avg_salary
    }