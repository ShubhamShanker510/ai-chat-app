# Learning Log

One entry per completed slice. Keep each entry short.

## Template
### YYYY-MM-DD — <Milestone.Step>: <title>
- **What:** what was built
- **Why:** the concept or reason behind it
- **Gotchas:** what was surprising or easy to get wrong

---

### 2026-12-13 — M1.1: PostgreSQL via Docker Compose
- **What:** Single `db` service (postgres:18-alpine), named volume, localhost-only port 5433, healthcheck
- **Why:** Reproducible local DB; healthcheck distinguishes "running" from "ready"
- **Gotchas:** Docker Desktop must be running (pipe error otherwise); a local Postgres held 5432, so we use 5433; POSTGRES_* only apply on first init (empty volume); PG18 volume path is /var/lib/postgresql; `$$` escapes Compose interpolation

### 2026-12-13 — M1.2: FastAPI skeleton with /health
- **What:** uv project in `backend/`, `Settings` via pydantic-settings, `GET /health`, TestClient test, ruff
- **Why:** FastAPI is the ASGI app, uvicorn the server; typed settings fail fast; `uv.lock` makes installs reproducible
- **Gotchas:** `.env` lives at the repo root, so `env_file` is resolved from `config.py`'s path, not the working dir; `extra="ignore"` lets `.env` hold future settings; `pythonpath=["."]` lets pytest import `app`
