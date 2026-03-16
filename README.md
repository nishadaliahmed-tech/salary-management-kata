# Salary Management API

This project implements a REST API for managing employees and calculating salary metrics.

## Tech Stack

- Python
- FastAPI
- SQLAlchemy
- Pytest

## Setup

Clone the repository

git clone https://github.com/nishadaliahmed-tech/salary-management-kata.git

cd salary-management-kata

Install dependencies

pip install -r requirements.txt

## Run the API

python -m uvicorn app.main:app --reload

Open API docs:

http://127.0.0.1:8000/docs

## Run Tests

python -m pytest

## Features

- Create employee
- Get employee
- Update employee
- Delete employee
- Salary calculation
- Salary metrics by country
- Salary metrics by job title
- Automated tests