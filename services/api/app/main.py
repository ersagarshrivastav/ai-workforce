from __future__ import annotations

import os
from fastapi import FastAPI, HTTPException
from sqlalchemy import create_engine, text
from sqlalchemy.exc import SQLAlchemyError

app = FastAPI(title="AI Workforce API", version="0.2.0")


def _database_url() -> str | None:
    return os.getenv("DATABASE_URL")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "ai-workforce-api"}


@app.get("/ready")
def ready() -> dict[str, str]:
    database_url = _database_url()
    if not database_url:
        # Local unit tests and isolated development can run without a database.
        return {"status": "ready", "database": "not_configured"}
    try:
        engine = create_engine(database_url, pool_pre_ping=True)
        try:
            with engine.connect() as connection:
                connection.execute(text("SELECT 1"))
        finally:
            engine.dispose()
    except (SQLAlchemyError, ValueError) as exc:
        raise HTTPException(status_code=503, detail="database_unavailable") from exc
    return {"status": "ready", "database": "ok"}
