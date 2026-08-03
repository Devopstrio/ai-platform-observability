from pydantic import BaseModel
from typing import List

class AlertEvaluationResult(BaseModel):
    evaluation_status: str
    active_alerts_count: int
    triggered_alert_names: List[str]

class AlertManager:
    def evaluate_telemetry_alerts(self, p99_latency_ms: float, gpu_temp_celsius: float) -> AlertEvaluationResult:
        """
        Evaluates real-time telemetry metrics against SLA thresholds (p99 latency > 300ms, GPU temp > 85C).
        """
        alerts = []
        if p99_latency_ms > 300.0:
            alerts.append("HIGH_P99_LATENCY_VIOLATION")
        if gpu_temp_celsius > 85.0:
            alerts.append("GPU_OVERHEATING_WARNING")

        return AlertEvaluationResult(
            evaluation_status="EVALUATED",
            active_alerts_count=len(alerts),
            triggered_alert_names=alerts
        )
