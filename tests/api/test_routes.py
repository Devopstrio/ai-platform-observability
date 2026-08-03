from fastapi.testclient import TestClient
from src.ai_platform_observability.main import app

client = TestClient(app)

def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_metrics_aggregate_endpoint():
    response = client.get("/api/v1/observability/metrics/aggregate")
    assert response.status_code == 200
    assert response.json()["gpu_utilization_avg_percent"] > 0

def test_collect_traces_endpoint():
    payload = {"trace_id": "tr-777", "root_service": "ai-gateway"}
    response = client.post("/api/v1/observability/traces/collect", json=payload)
    assert response.status_code == 200
    assert response.json()["status"] == "COLLECTED"
