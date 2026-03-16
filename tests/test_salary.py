from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_salary_calculation():

    create = client.post("/employees/", json={
        "full_name": "Alice",
        "job_title": "Engineer",
        "country": "India",
        "salary": 60000
    })

    emp_id = create.json()["id"]

    response = client.get(f"/employees/{emp_id}/calculate-salary")

    assert response.status_code == 200
    data = response.json()

    assert data["gross_salary"] == 60000
    assert data["net_salary"] == 54000