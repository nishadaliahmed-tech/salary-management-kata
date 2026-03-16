from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_employee():
    response = client.post("/employees/", json={
        "full_name": "Test User",
        "job_title": "Developer",
        "country": "India",
        "salary": 1000.0
    })
    assert response.status_code == 201
    assert response.json()["full_name"] == "Test User"

def test_calculate_salary_india():

    create = client.post(
        "/employees/",
        json={
            "full_name": "A",
            "job_title": "B",
            "country": "India",
            "salary": 1000.0
        }
    )

    emp_id = create.json()["id"]

    response = client.get(f"/employees/{emp_id}/calculate-salary")

    assert response.status_code == 200
    data = response.json()

    assert data["gross_salary"] == 1000.0
    assert data["deductions"] == 100.0
    assert data["net_salary"] == 900.0
