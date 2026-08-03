import os
from pydantic import BaseModel

class AIPlatformObservabilitySettings(BaseModel):
    app_name: str = "Enterprise AI Platform Observability Engine"
    environment: str = os.getenv("ENVIRONMENT", "production")
    port: int = int(os.getenv("PORT", "8080"))
    log_level: str = os.getenv("LOG_LEVEL", "INFO")
    otel_exporter_endpoint: str = os.getenv("OTEL_EXPORTER_ENDPOINT", "http://otel-collector:4318")
