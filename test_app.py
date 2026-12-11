import os
import tempfile
import pytest
import app as jobtrack

@pytest.fixture
def client(tmp_path, monkeypatch):
    database = tmp_path / "test.db"
    monkeypatch.setattr(jobtrack, "DATABASE", str(database))
    jobtrack.init_db()
    jobtrack.app.config["TESTING"] = True
    with jobtrack.app.test_client() as client:
        yield client

def test_dashboard_loads(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Your job search dashboard" in response.data

def test_add_application(client):
    response = client.post("/add", data={
        "company": "Example Tech",
        "role": "Python Developer Intern",
        "location": "Remote",
        "applied_on": "2026-12-11",
        "status": "Applied"
    }, follow_redirects=True)
    assert response.status_code == 200
    assert b"Example Tech" in response.data

def test_csv_export(client):
    client.post("/add", data={
        "company": "Example Tech",
        "role": "QA Trainee",
        "location": "Noida",
        "applied_on": "2026-12-11",
        "status": "Interview"
    })
    response = client.get("/export")
    assert response.status_code == 200
    assert b"Example Tech" in response.data
