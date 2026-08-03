from src.ai_platform_observability.observability.distributed_tracer import DistributedTracer

def test_collect_distributed_traces():
    tracer = DistributedTracer()
    res = tracer.collect_distributed_traces("tr-trace-999", "agent-orchestrator")

    assert res.trace_id == "tr-trace-999"
    assert res.spans_collected_count >= 1
    assert res.status == "COLLECTED"
