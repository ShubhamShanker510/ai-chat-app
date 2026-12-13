# Day 1 — 2026-12-13

**Goal:** Close Milestone 0 and complete Milestone 1: PostgreSQL running in Docker, plus a
minimal FastAPI app with a tested `/health` endpoint.

## Where we are

### Done
- [x] Architecture, learning-first workflow and folder structure agreed
- [x] Isolated git repo (`ai-chat-api/`), separate from the home-directory repo
- [x] Foundation files committed (`e1920c2`): `.gitignore`, `.env.example`, `README.md`,
      `CLAUDE.md`, `docs/architecture.md`, `docs/learning-log.md`
- [x] Confirmed `.env` is git-ignored and `.env.example` is tracked
- [x] `docker-compose.yml` created (Postgres 18, localhost-only port, named volume, healthcheck)
      and validated with `docker compose config`
- [x] Third-party skills downloaded for review (graphify, ECC, ui-ux-pro-max); none installed

### Issues found
| Issue | Cause | Fix |
|---|---|---|
| `docker compose up` couldn't connect | Docker Desktop not running | Start Docker Desktop and wait for "Engine running" |
| Port 5432 "forbidden" | A local Windows Postgres was using 5432 | Use port 5433 for the Docker DB |

## Today's tasks

### Part A — Finish Milestone 0
- [x] **A1.** Third-party skills: **deferred.** ui-ux-pro-max (core skill only, project-scoped)
      at Milestone 8; graphify (skill only, no hooks) around Milestone 5; ECC bundle skipped.
- [x] **A2.** Default port: **5433** in `.env.example` and the compose fallback.
- [x] **A3.** LLM provider: **NVIDIA free tier** (OpenAI-compatible,
      `LLM_BASE_URL=https://integrate.api.nvidia.com/v1`). Dev model `openai/gpt-oss-20b`,
      main model `meta/llama-3.3-70b-instruct`; IDs verified in Milestone 6. Free tier is for
      prototyping only (~40 req/min). Add `LLM_BASE_URL` to your own `.env` before Milestone 6.

### Part B — Milestone 1.1: PostgreSQL in Docker
- [x] **B1.** Start Docker Desktop; check with `docker version` (server 29.0.1).
- [x] **B2.** In `.env`, set `POSTGRES_PORT=5433` and use `:5433` in `DATABASE_URL`. Use a real
      password in both places.
- [x] **B3.** Run `docker compose up -d`, then `docker compose ps`: healthy on `127.0.0.1:5433`.
- [x] **B4.** Run `docker compose exec db psql -U aichat -d aichat -c "select version();"`
      → PostgreSQL 18.7.
- [x] **B5.** Learning-log entry for M1.1.
- [x] **B6.** Commit `docker-compose.yml` and `.env.example`.

### Part C — Milestone 1.2: FastAPI skeleton
Concepts first (short explanation before any code):
- What ASGI is, and how uvicorn runs FastAPI
- How a FastAPI route works: path operation, return value, then JSON
- How `pydantic-settings` loads config from environment variables / `.env`
- What `uv` does: virtual environment, `pyproject.toml`, lockfile

Then build:
- [ ] **C1.** Agree on the dependency list (installing needs your approval):
      runtime `fastapi`, `uvicorn[standard]`, `pydantic-settings`;
      dev `pytest`, `httpx`, `ruff`
- [ ] **C2.** Set up `backend/` with `uv` (`pyproject.toml`, `uv.lock`, `.venv`)
- [ ] **C3.** `backend/app/core/config.py`: a `Settings` class that reads `APP_ENV` and similar
- [ ] **C4.** `backend/app/main.py`: the app plus `GET /health` → `{"status": "ok", "env": ...}`
- [ ] **C5.** `backend/tests/test_health.py`: test `/health` with FastAPI's `TestClient`
- [ ] **C6.** Verify: `uv run uvicorn app.main:app --reload`, then open `/health` in a browser and
      `/docs` (Swagger UI); `uv run pytest` passes; `uv run ruff check .` is clean
- [ ] **C7.** Fill in the "Commands" section of `CLAUDE.md` and "Setup" in `README.md`
- [ ] **C8.** Learning-log entry for M1.2
- [ ] **C9.** Commit

> The database check in `/health` is deferred to Milestone 3. Async fundamentals
> (Milestone 2) come first.

## Definition of done for today
- Postgres container shows as healthy on port 5433 and `psql` answers
- `GET /health` returns 200 locally and the test passes
- `CLAUDE.md` and `README.md` list the real commands
- Learning log has entries for M1.1 and M1.2
- All work committed; `git status` is clean

## Not today
Async lessons (Milestone 2), SQLAlchemy and Alembic (Milestone 3), auth, LLM work, frontend.

## Notes
- Never commit `.env`. Claude does not read it.
- `POSTGRES_*` values only apply the first time the volume is created. After changing them,
  recreate the volume with `docker compose down -v`, which **deletes the data**.
- If the local Windows Postgres starts again, it competes for 5432. That's why we use 5433.

## End-of-day summary
_Fill in at the end of the session: what was done, what's blocked, and the first task for Day 2._
