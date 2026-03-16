from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_employee():

    response = client.post("/employees/", json={
        "full_name": "John Doe",
        "job_title": "Developer",
        "country": "India",
        "salary": 50000
    })

    assert response.status_code == 201
    data = response.json()
    assert data["full_name"] == "John Doe"


def test_get_employees():

    response = client.get("/employees/")
    assert response.status_code == 200