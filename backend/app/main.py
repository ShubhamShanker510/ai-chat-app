from fastapi import FastAPI

from app.core.config import get_settings

app = FastAPI(title="AI Chat API")


@app.get("/health")
def health() -> dict[str, str]:
    # Liveness only: the app is up. A database check is added in Milestone 3.
    return {"status": "ok", "env": get_settings().app_env}
