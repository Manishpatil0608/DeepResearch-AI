import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch, MagicMock

from server import app, jobs

client = TestClient(app)

def test_health_endpoint():
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "version": "RC1"}

def test_status_endpoint_not_found():
    response = client.get("/api/status/invalid-job-id")
    assert response.status_code == 404
    assert response.json()["detail"] == "Job not found"

def test_report_endpoint_not_found():
    response = client.get("/api/report/invalid-job-id")
    assert response.status_code == 404
    assert response.json()["detail"] == "Job not found"

def test_download_endpoint_not_found():
    response = client.get("/api/download/invalid-job-id/pdf")
    assert response.status_code == 404
    assert response.json()["detail"] == "Job not found"

def test_report_endpoint_not_completed():
    job_id = "test-job-not-completed"
    jobs[job_id] = {
        "status": "planning",
        "progress": 10,
        "current_stage": "planning",
        "logs": [],
        "results": None,
        "error": None
    }
    try:
        response = client.get(f"/api/report/{job_id}")
        assert response.status_code == 400
        assert response.json()["detail"] == "Job is not completed yet"
    finally:
        del jobs[job_id]

def test_download_endpoint_not_completed():
    job_id = "test-job-download-not-completed"
    jobs[job_id] = {
        "status": "planning",
        "progress": 10,
        "current_stage": "planning",
        "logs": [],
        "results": None,
        "error": None
    }
    try:
        response = client.get(f"/api/download/{job_id}/pdf")
        assert response.status_code == 400
        assert response.json()["detail"] == "Job is not completed yet"
    finally:
        del jobs[job_id]

def test_download_endpoint_invalid_format():
    job_id = "test-job-download-invalid-format"
    jobs[job_id] = {
        "status": "completed",
        "progress": 100,
        "current_stage": "completed",
        "logs": [],
        "results": {"report_content": "test"},
        "error": None
    }
    try:
        response = client.get(f"/api/download/{job_id}/invalid_format")
        assert response.status_code == 400
        assert "Unsupported download format" in response.json()["detail"]
    finally:
        del jobs[job_id]

@patch("server.run_research_background")
def test_research_endpoint_success(mock_background):
    response = client.post(
        "/api/research",
        json={
            "topic": "Machine Learning",
            "mode": "fast",
            "report_mode": "template",
            "formats": ["pdf", "markdown"]
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert "job_id" in data
    assert data["status"] == "started"
    
    # Check that job is registered in memory
    job_id = data["job_id"]
    assert job_id in jobs
    assert jobs[job_id]["status"] == "planning"
    assert jobs[job_id]["progress"] == 5
    
    # Cleanup
    del jobs[job_id]
