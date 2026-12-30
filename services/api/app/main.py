from fastapi import FastAPI

app = FastAPI(title="AI Workforce API", version="0.1.0")

@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "ai-workforce-api"}

@app.get("/ready")
def ready() -> dict[str, str]:
    # Replace with database and dependency checks before production.
    return {"status": "ready"}
