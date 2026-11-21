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
1. Explain the concept briefly (5–10 lines) before implementing it.
2. Propose a plan (files + changes) and wait for approval before writing.
3. Implement one small, testable vertical slice at a time. Prefer small changes,
   but don't enforce an arbitrary line limit. Avoid speculative features.
4. Annotate only non-obvious lines; explain trade-offs when choosing an approach.
5. Verify each step (test, curl, or browser) before moving on.
6. After each slice, suggest a 3-line entry for `docs/learning-log.md`.
7. Never install dependencies or run migrations without asking.

## Engineering rules
- Modular, but no abstraction without a current need.
- Routes stay thin; business logic lives in `services/`.
- All LLM calls go through `app/llm/`; never call a vendor SDK elsewhere.
- Log LLM token usage/cost to the `usage_logs` table.
- Config comes from env vars via `core/config.py`; never hard-code secrets.
- Never read or print `.env` contents.

## Current sequencing constraints
- Auth: access JWT only until refresh tokens are explicitly started.
- Async: concepts are taught before async DB/LLM code is written.
- Chat: plain text responses before structured JSON output.

## Commands
_Added as they become real (run, test, lint, migrate)._
