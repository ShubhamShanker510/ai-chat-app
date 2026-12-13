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

### 2026-12-13 — M2: Async Python fundamentals
- **What:** Six exercises in `learning/m2-async/` (coroutines, concurrency, blocking, timeouts/cancellation, async streaming, `def` vs `async def` routes)
- **Why:** The backend's DB access, LLM calls and SSE streaming are I/O-bound; async lets one process serve many waiting requests
- **Gotchas:** Never block inside `async def` (measured: 5 requests took 5.02s vs 1.02s); always re-raise `CancelledError`; call `aclose()` on generators you stop early so cleanup runs immediately

**Self-check answers**
1. *What does the event loop do while a coroutine awaits?* It suspends that coroutine and runs other ready coroutines, resuming it when its I/O completes (ex02: three 1s waits finished in 1.01s).
2. *Why does `time.sleep(2)` in an `async def` route slow every request?* It blocks the single event-loop thread, so no other request can progress until it returns (ex06: 5.02s vs 1.02s).
3. *When should a route be a plain `def`?* When it must call blocking, sync-only code; FastAPI runs `def` routes in a threadpool. Use `async def` only with awaitable, non-blocking I/O.
4. *What happens when a task is cancelled?* `CancelledError` is raised at its current `await`; cleanup belongs in `finally`, and the error must be re-raised (ex04: partial tokens saved as incomplete).
5. *How does an async generator help stream LLM tokens?* It yields each token as it arrives; the route sends each one as an SSE event while accumulating the full text, and its `finally` handles disconnects (ex05).
