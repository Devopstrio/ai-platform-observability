from src.ai_platform_observability.observability.metrics_aggregator import MetricsAggregator

def test_aggregate_platform_metrics():
    aggregator = MetricsAggregator()
    summary = aggregator.aggregate_platform_metrics()

    assert summary.gpu_utilization_avg_percent > 0
    assert summary.gpu_vram_used_gb > 0
    assert summary.p99_latency_ms > 0
