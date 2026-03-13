"""Tests for FastAPI endpoints."""
import pytest
import json
import sys
from pathlib import Path
from fastapi.testclient import TestClient

# Add project root to path
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

from backend.app.main import app


@pytest.fixture
def client():
    """FastAPI test client."""
    return TestClient(app)


def test_health_endpoint(client):
    """Test /health endpoint."""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"
    assert "version" in data
    assert "commit" in data
    assert "searcher_ready" in data


def test_search_endpoint_no_searcher(client):
    """Test /search endpoint when searcher not initialized."""
    response = client.post("/search", json={
        "query": "test",
        "top_k": 10,
        "alpha": 0.5
    })
    # Should return 503 if searcher not ready
    assert response.status_code in [503, 500]


def test_search_request_validation(client):
    """Test search request validation."""
    # Missing required field
    response = client.post("/search", json={
        "top_k": 10,
        "alpha": 0.5
    })
    assert response.status_code == 422  # Validation error


def test_search_request_constraints(client):
    """Test search request constraints."""
    # Query too long
    response = client.post("/search", json={
        "query": "x" * 1000,
        "top_k": 10,
        "alpha": 0.5
    })
    assert response.status_code == 422


def test_search_alpha_bounds(client):
    """Test alpha parameter bounds."""
    # Alpha > 1.0
    response = client.post("/search", json={
        "query": "test",
        "top_k": 10,
        "alpha": 1.5
    })
    assert response.status_code == 422
    
    # Alpha < 0.0
    response = client.post("/search", json={
        "query": "test",
        "top_k": 10,
        "alpha": -0.5
    })
    assert response.status_code == 422


def test_search_top_k_bounds(client):
    """Test top_k parameter bounds."""
    # top_k > 100
    response = client.post("/search", json={
        "query": "test",
        "top_k": 200,
        "alpha": 0.5
    })
    assert response.status_code == 422
    
    # top_k < 1
    response = client.post("/search", json={
        "query": "test",
        "top_k": 0,
        "alpha": 0.5
    })
    assert response.status_code == 422


def test_metrics_endpoint(client):
    """Test /metrics endpoint."""
    response = client.get("/metrics")
    assert response.status_code == 200
    data = response.json()
    assert "total_queries" in data
    assert "avg_latency_ms" in data
    assert "top_queries" in data


def test_logs_endpoint(client):
    """Test /logs endpoint."""
    response = client.get("/logs")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)


def test_logs_endpoint_limit(client):
    """Test /logs endpoint with limit parameter."""
    response = client.get("/logs?limit=5")
    assert response.status_code == 200
    data = response.json()
    assert len(data) <= 5


def test_feedback_endpoint(client):
    """Test /feedback endpoint."""
    response = client.post("/feedback", json={
        "query": "test",
        "doc_id": "doc1",
        "relevant": True
    })
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"
