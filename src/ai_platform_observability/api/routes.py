from fastapi import APIRouter
from pydantic import BaseModel
from typing import List, Dict, Any
from ..observability.metrics_aggregator import MetricsAggregator, PlatformMetricsSummary
from ..observability.distributed_tracer import DistributedTracer, TraceCollectionResult
from ..observability.alert_manager import AlertManager, AlertEvaluationResult

router = APIRouter()
metrics_aggregator = MetricsAggregator()
distributed_tracer = DistributedTracer()
alert_manager = AlertManager()

class CollectTracePayload(BaseModel):
    trace_id: str
    root_service: str = "ai-gateway"

class EvaluateAlertsPayload(BaseModel):
    p99_latency_ms: float = 150.0
    gpu_temp_celsius: float = 65.0

@router.get("/health")
def health_check():
    return {"status": "healthy", "service": "ai-platform-observability", "version": "1.0.0"}

@router.get("/api/v1/observability/metrics/aggregate", response_model=PlatformMetricsSummary)
def aggregate_platform_metrics():
    return metrics_aggregator.aggregate_platform_metrics()

@router.post("/api/v1/observability/traces/collect", response_model=TraceCollectionResult)
def collect_distributed_traces(payload: CollectTracePayload):
    return distributed_tracer.collect_distributed_traces(
        payload.trace_id,
        payload.root_service
    )

@router.post("/api/v1/observability/alerts/evaluate", response_model=AlertEvaluationResult)
def evaluate_telemetry_alerts(payload: EvaluateAlertsPayload):
    return alert_manager.evaluate_telemetry_alerts(
        payload.p99_latency_ms,
        payload.gpu_temp_celsius
    )
