from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_country_metrics():

    client.post("/employees/", json={
        "full_name": "Dev1",
        "job_title": "Developer",
        "country": "India",
        "salary": 50000
    })

    client.post("/employees/", json={
        "full_name": "Dev2",
        "job_title": "Developer",
        "country": "India",
        "salary": 70000
    })

    response = client.get("/metrics/country/India")

    assert response.status_code == 200


def test_job_metrics():

    response = client.get("/metrics/job/Developer")

    assert response.status_code == 200