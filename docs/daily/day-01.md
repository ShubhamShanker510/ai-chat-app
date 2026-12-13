# Day 1 — 2026-12-13 ✅ Completed

**Goal:** Close Milestone 0 and complete Milestone 1: PostgreSQL running in Docker, plus a
minimal FastAPI app with a tested `/health` endpoint.

## Where we started

### Done before today's tasks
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
- [x] **B6.** Commit `docker-compose.yml` and `.env.example` → `ad5fdb3`.

### Part C — Milestone 1.2: FastAPI skeleton
Concepts covered first:
- [x] What ASGI is, and how uvicorn runs FastAPI
- [x] How a FastAPI route works: path operation, return value, then JSON
- [x] How `pydantic-settings` loads config from environment variables / `.env`
- [x] What `uv` does: virtual environment, `pyproject.toml`, lockfile

Built:
- [x] **C1.** Dependencies approved: runtime `fastapi`, `uvicorn[standard]`, `pydantic-settings`;
      dev `pytest`, `httpx`, `ruff`
- [x] **C2.** `backend/` set up with `uv` (`pyproject.toml`, `uv.lock`, `.venv`), Python 3.13.5
- [x] **C3.** `backend/app/core/config.py`: `Settings` (`app_env`), cached `get_settings()`
- [x] **C4.** `backend/app/main.py`: `GET /health` → `{"status": "ok", "env": "development"}`
- [x] **C5.** `backend/tests/test_health.py`: TestClient test
- [x] **C6.** Verified: `pytest` 1 passed; `ruff check` and `ruff format --check` clean;
      live server `/health` 200 and `/docs` 200
- [x] **C7.** `CLAUDE.md` "Commands" and `README.md` "Setup"/"Status" filled in
- [x] **C8.** Learning-log entry for M1.2
- [x] **C9.** Commit → `d07b66b`

> The database check in `/health` is deferred to Milestone 3. Async fundamentals
> (Milestone 2) come first.

## Definition of done for today
- [x] Postgres container shows as healthy on port 5433 and `psql` answers
- [x] `GET /health` returns 200 locally and the test passes
- [x] `CLAUDE.md` and `README.md` list the real commands
- [x] Learning log has entries for M1.1 and M1.2
- [x] All work committed; `git status` is clean

## Not today
Async lessons (Milestone 2), SQLAlchemy and Alembic (Milestone 3), auth, LLM work, frontend.

## Notes
- Never commit `.env`. Claude does not read it.
- `POSTGRES_*` values only apply the first time the volume is created. After changing them,
  recreate the volume with `docker compose down -v`, which **deletes the data**.
- If the local Windows Postgres starts again, it competes for 5432. That's why we use 5433.

## End-of-day summary
**Done:** Milestone 0 closed (all decisions recorded) and Milestone 1 complete. PostgreSQL 18.7
runs healthy in Docker on port 5433, and the FastAPI backend serves a tested `/health` endpoint.
Commits: `ad5fdb3`, `d07b66b`, plus this completion commit.

**Open items (not blocking):**
- pytest warns that Starlette's `TestClient` wants `httpx2` instead of `httpx`. Decide whether
  to switch the dev dependency.
- Git converts LF to CRLF on this machine. Consider adding a `.gitattributes` file to fix
  line endings.
- Add `LLM_BASE_URL` to your own `.env` and get an NVIDIA API key before Milestone 6.

**First task for Day 2:** Milestone 2, async fundamentals. Concepts and small exercises:
the event loop, `async`/`await`, coroutines vs threads, and why FastAPI, SQLAlchemy and LLM
calls benefit from async.
