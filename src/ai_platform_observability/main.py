from fastapi import FastAPI
from .api.routes import router

app = FastAPI(
    title="ai-platform-observability",
    description="Enterprise AI Telemetry, OpenTelemetry Tracing & GPU Metrics Engine",
    version="1.0.0"
)

app.include_router(router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("src.ai_platform_observability.main:app", host="0.0.0.0", port=8080, reload=True)
