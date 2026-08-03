# Enterprise AI Platform Observability Implementation Guide

This guide details how to integrate and use the `ai-platform-observability` Python SDK.

## 1. Aggregate GPU & Telemetry Metrics

```python
from ai_platform_observability import MetricsAggregator

aggregator = MetricsAggregator()
metrics = aggregator.aggregate_platform_metrics()
print(f"GPU Util: {metrics.gpu_utilization_avg_percent}% | Tokens/sec: {metrics.total_tokens_processed_per_sec} | p99 Latency: {metrics.p99_latency_ms}ms")
```

## 2. Collect OpenTelemetry Distributed Traces

```python
from ai_platform_observability import DistributedTracer

tracer = DistributedTracer()
res = tracer.collect_distributed_traces("tr-1001", root_service="ai-gateway")
print(f"Trace ID: {res.trace_id} | Spans: {res.spans_collected_count} | Status: {res.status}")
```

## 3. Evaluate Real-Time Telemetry Alerts

```python
from ai_platform_observability import AlertManager

manager = AlertManager()
alerts = manager.evaluate_telemetry_alerts(p99_latency_ms=350.0, gpu_temp_celsius=90.0)
print(f"Active Alerts: {alerts.active_alerts_count} | Triggered: {alerts.triggered_alert_names}")
```
