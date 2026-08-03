<div align="center">

<img src="https://raw.githubusercontent.com/Devopstrio/.github/main/assets/Browser_logo.png" height="90"/>

<h1>ai-platform-observability</h1>

<p><strong>Enterprise AI Telemetry, OpenTelemetry Tracing & GPU Metrics Engine</strong></p>

[![Build Status](https://img.shields.io/badge/Build-Passing-10B981?style=flat-square)](https://devopstrio.co.uk)
[![Python Version](https://img.shields.io/badge/Python-3.11%2B-3776AB.svg?style=flat-square)](https://python.org)
[![AI Observability](https://img.shields.io/badge/AI_Platform-Observability-8B5CF6?style=flat-square)](https://devopstrio.co.uk)
[![Terraform](https://img.shields.io/badge/IaC-OpenTofu_1.8.5-FF5733?style=flat-square)](https://opentofu.org)

</div>

---

## Executive Summary

The **ai-platform-observability** repository delivers an enterprise observability and telemetry aggregation engine for multi-cloud AI platforms. It aggregates GPU compute and VRAM metrics, collects OpenTelemetry (OTLP) distributed trace spans across autonomous agent calls, and evaluates real-time SLA alert rules.

## Business Problem

Operating enterprise AI platforms without centralized telemetry causes operational blind spots:
- **Unmonitored GPU Saturation**: Inability to track GPU VRAM utilization and temperature spikes across multi-cloud clusters.
- **Distributed Agent Tracing Blind Spots**: Inability to trace multi-hop LLM tool calls and vector DB queries back to root requests.
- **Uncontrolled SLA Degradation**: Delayed detection of p99 latency spikes and token throughput degradation.

## Business Value

- **Real-Time GPU Telemetry Aggregation**: Aggregates GPU utilization, VRAM allocation, and token generation rates per second.
- **OpenTelemetry Distributed Tracing**: Correlates multi-service LLM inference traces into unified span timelines.
- **Automated Anomaly Alerting**: Evaluates latency and thermal metrics against SLA thresholds for rapid incident mitigation.

## Architecture

![Architecture Diagram](images/architecture.png)

### High-Level Execution Sequence

```mermaid
graph TD
    AIWorkloads["Multi-Cloud AI Agents & LLM Clusters"] --> OTELCollector["OpenTelemetry Metrics & Trace Collector"]
    OTELCollector --> MetricsAggregator["GPU Telemetry & Metrics Aggregator"]
    OTELCollector --> DistributedTracer["Distributed LLM Span Tracer"]
    MetricsAggregator --> AlertManager["Latency & Token Anomaly Alert Manager"]
    AlertManager --> DashboardUI["Grafana & CloudWatch Telemetry Dashboards"]
```

## Core Components

- **Metrics Aggregator (`src/ai_platform_observability/observability/metrics_aggregator.py`)**: Aggregates GPU utilization and token throughput metrics.
- **Distributed Tracer (`src/ai_platform_observability/observability/distributed_tracer.py`)**: Collects and correlates OpenTelemetry trace spans.
- **Alert Manager (`src/ai_platform_observability/observability/alert_manager.py`)**: Evaluates real-time SLA latency and hardware metric alerts.
- **FastAPI Async Telemetry API (`src/ai_platform_observability/api/routes.py`)**: REST endpoints for metrics aggregation, trace collection, and alert evaluation.

## Repository Structure

```
ai-platform-observability/
├── .github/                            # CI/CD workflows, issue & PR templates, CODEOWNERS
├── architecture/                       # Mermaid sequence flow diagrams
├── deployment/                         # Kubernetes manifests & Kustomize environment overlays
├── docs/                               # Enterprise architectural, deployment, & operational guides
├── examples/                           # Real-world request/response JSON payloads
├── images/                             # High-resolution architecture & workflow diagrams
├── src/ai_platform_observability/      # Python Observability source (api, core, observability)
├── terraform/                          # Multi-cloud OpenTofu / Terraform IaC modules
├── tests/                              # Unit, integration, and API test suites
├── Dockerfile                          # Container build specification
├── docker-compose.yml                  # Multi-container local orchestration
├── pyproject.toml                      # PEP 621 package configuration
└── README.md                           # Accelerator documentation manual
```

## Capabilities

- **GPU & Token Metrics Scraping**: Real-time aggregation of GPU VRAM, compute saturation, and token generation speed.
- **OTLP Trace Collector**: OpenTelemetry gRPC/HTTP span collection across AI gateways and vector stores.
- **SLA Violation Alerting**: Automated evaluation of p99 latency thresholds and hardware thermal limits.
- **Multi-Cloud IaC Automation**: OpenTofu and Terraform modules for AWS VPC, IAM, ECS, and CloudWatch metrics.

## Technology Stack

- **Core Observability Engine**: Python 3.11+, FastAPI 0.110+, Pydantic v2
- **Infrastructure as Code**: OpenTofu 1.8.5 / Terraform 1.6+
- **Containerization**: Docker, Docker Compose, Kubernetes 1.28+
- **Quality Assurance**: Pytest 8.0+, GitHub Actions CI

## Implementation

```bash
# Clone repository
git clone https://github.com/Devopstrio/ai-platform-observability.git
cd ai-platform-observability

# Install in editable mode
pip install -e .[dev]

# Run automated unit and integration tests
pytest -v tests/
```

## Deployment

### OpenTofu / Terraform Provisioning

```bash
cd terraform
tofu init
tofu plan
tofu apply -auto-approve
```

### Kubernetes Kustomize Deployment

```bash
kubectl apply -k deployment/kubernetes/overlays/prod/
```

## API Reference

- `GET /health` &mdash; Returns AI platform observability service health status and version.
- `GET /api/v1/observability/metrics/aggregate` &mdash; Aggregates platform GPU and token throughput metrics.
- `POST /api/v1/observability/traces/collect` &mdash; Collects OpenTelemetry distributed trace spans.
- `POST /api/v1/observability/alerts/evaluate` &mdash; Evaluates real-time telemetry alert conditions.

## Examples

- [`examples/metrics-aggregation/`](examples/metrics-aggregation/) &mdash; Metrics aggregation payload
- [`examples/distributed-tracing/`](examples/distributed-tracing/) &mdash; Distributed tracing payload
- [`examples/alert-evaluation/`](examples/alert-evaluation/) &mdash; Alert evaluation payload

## Security

Refer to [`SECURITY.md`](SECURITY.md) for reporting security vulnerabilities. Telemetry collection pipelines enforce TLS encryption and OTLP authentication headers.

## Observability

The platform exports structured CloudWatch log groups (`/aws/ai-platform-observability/ai-platform-observability`) and metric alarms when p99 LLM inference latency exceeds SLA thresholds.

## Scalability

Horizontal pod autoscaling (HPA) overlays scale observability collector replicas dynamically based on incoming trace span volumes.

## Multi-cloud Strategy

Infrastructure blueprints support AWS ECS/VPC deployment with modular extensions for GCP Cloud Monitoring and Azure Monitor OpenTelemetry exporters.

## Roadmap

See [`docs/Roadmap.md`](docs/Roadmap.md) for upcoming milestones including pre-built Grafana dashboard models and Datadog APM exporter integration.

## Contribution

See [`CONTRIBUTING.md`](CONTRIBUTING.md) and [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) for community standards and contribution workflows.

---

<div align="center">
© 2026 Devopstrio — Engineering the Autonomous Enterprise.
</div>
