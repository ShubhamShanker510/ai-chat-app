# AI Chat API

Learning-first, production-quality AI chat app. The developer must understand
and be able to maintain everything we build.

Architecture details: `docs/architecture.md` (read when relevant, don't duplicate here).

## Stack
React + Vite | FastAPI + Pydantic | PostgreSQL + SQLAlchemy 2.0 + Alembic |
JWT auth | external LLM via `app/llm/` abstraction | SSE streaming

## Layout
- `backend/app/` — `api/` (thin routes), `services/` (logic), `models/`,
  `schemas/`, `db/`, `core/` (config, security), `llm/` (provider adapter)
- `backend/tests/`
- `frontend/src/`
- `docs/` — architecture, decisions/, learning-log

## Learning-first rules
1. Learn by building: teach each concept inside real project code at the point it is needed,
   stating where it is used. No standalone exercises or demo code. Claude writes the code.
2. Propose a plan (files + changes) and wait for approval before writing.
3. Implement one small, testable vertical slice at a time. Prefer small changes,
   but don't enforce an arbitrary line limit. Avoid speculative features.
4. Comment only non-obvious lines; explain trade-offs when choosing an approach. After
   implementing, walk through what the code does and why.
5. Verify each step (test, curl, or browser) before moving on.
6. After each slice, suggest a 3-line entry for `docs/learning-log.md`.
7. Never install dependencies or run migrations without asking.
8. Keep all documentation, commit messages and communication professional and concise.

## Engineering rules
- Modular, but no abstraction without a current need.
- Routes stay thin; business logic lives in `services/`.
- All LLM calls go through `app/llm/`; never call a vendor SDK elsewhere.
- Log LLM token usage/cost to the `usage_logs` table.
- Config comes from env vars via `core/config.py`; never hard-code secrets.
- Never read or print `.env` contents.

## Current sequencing constraints
- Auth: access JWT only until refresh tokens are explicitly started.
- Async: concepts are taught while building the first async features (database layer).
- Chat: plain text responses before structured JSON output.

## Commands
Database (repo root; Docker Desktop must be running; host port 5433):
- `docker compose up -d` / `docker compose ps` / `docker compose down`
- `docker compose exec db psql -U aichat -d aichat`

Backend (run from `backend/`):
- `uv sync` — install deps from `uv.lock`
- `uv run uvicorn app.main:app --reload` — dev server on :8000 (`/health`, `/docs`)
- `uv run pytest` — tests
- `uv run ruff check .` and `uv run ruff format .` — lint / format
