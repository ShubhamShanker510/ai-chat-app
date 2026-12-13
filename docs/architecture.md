# Architecture

## Overview

    React (Vite) ──HTTP/JSON + SSE──▶ FastAPI ──▶ PostgreSQL
                                         │
                                         └──▶ External LLM API (via app/llm/)

## Backend layers
| Layer       | Responsibility                                  |
|-------------|-------------------------------------------------|
| `api/`      | HTTP routes, dependencies, request/response I/O |
| `schemas/`  | Pydantic models for validation and serialization|
| `services/` | Business logic; orchestrates DB and LLM         |
| `models/`   | SQLAlchemy 2.0 ORM models                       |
| `db/`       | Engine, session management, declarative base    |
| `core/`     | Settings (env), security (hashing, JWT)         |
| `llm/`      | Provider interface + one concrete implementation|

Rule: modular, but add a layer or abstraction only when it removes real duplication
or isolates a real dependency (e.g. the LLM vendor).

## Data model (initial)
- **users**: id, email (unique), password_hash, created_at
- **conversations**: id, user_id → users, title, created_at, updated_at
- **messages**: id, conversation_id → conversations, role (user|assistant|system),
  content, status (complete|incomplete|failed), created_at
- **usage_logs**: id, user_id → users, conversation_id → conversations,
  message_id → messages (nullable), provider, model, prompt_tokens,
  completion_tokens, total_tokens, cost_usd, latency_ms, status, created_at

Why a separate `usage_logs` table: token and cost data is operational/billing data
with a different lifecycle and query pattern than chat content. Keeping it separate
keeps `messages` clean and makes usage reporting simple.

## LLM abstraction
- `llm/base.py` defines one interface (e.g. `generate()` and `stream()`).
- One OpenAI-compatible implementation, configured by `LLM_BASE_URL`, `LLM_API_KEY`
  and `LLM_MODEL`. Initial provider: NVIDIA free tier
  (`https://integrate.api.nvidia.com/v1`; dev model `openai/gpt-oss-20b`, main model
  `meta/llama-3.3-70b-instruct`; model IDs verified via `/v1/models` in Milestone 6).
  Any OpenAI-compatible provider (Groq, OpenRouter, Ollama) works by changing config only.
- NVIDIA's free tier is for prototyping (~40 req/min, HTTP 429 when exceeded); a
  production deployment would switch provider via config.
- Returns content plus usage metadata so services can write `usage_logs`.
- Provider-specific errors are mapped to a small set of internal error types.
- No other module imports a vendor SDK.

## Streaming (SSE)
Endpoint returns `text/event-stream`. Request lifecycle:

1. **Persist the user message first**, before calling the LLM. It is saved even if
   generation later fails, so the conversation history stays truthful.
2. **Stream tokens** to the client as `delta` events while accumulating the full
   text server-side.
3. **On success:** persist the assistant message (`status=complete`), write a
   `usage_logs` row, and send a final `done` event (includes message id + usage).
4. **On provider error** (timeout, rate limit, auth, 5xx): send an `error` event
   with a safe, non-leaking message; persist any partial text as
   `status=failed` (or skip if empty); write a `usage_logs` row with error status.
5. **On client disconnect:** detect it, stop consuming the provider stream (cancel
   the upstream request to avoid paying for unused tokens), persist partial text
   as `status=incomplete`.
6. **Usage metadata:** taken from the provider's final usage payload when
   available. If the stream ends early and the provider sends no usage, record
   tokens as unknown (null) rather than guessing; estimation may be added later.

Event types: `delta`, `done`, `error`. Clients must treat a stream ending without
`done` as incomplete.

Frontend uses a `fetch`-based stream reader (native `EventSource` cannot send an
`Authorization` header).

## Authentication (progressive)
1. Password hashing + access JWT (short-lived, `Authorization: Bearer`).
2. Later: refresh tokens, rotation, logout/revocation.

## Milestones
| #  | Goal                                                         |
|----|--------------------------------------------------------------|
| 0  | Repo foundation: git, docs, CLAUDE.md, env template          |
| 1  | Postgres (Docker Compose) + FastAPI skeleton + `/health` (app only) |
| 2  | Async fundamentals (concepts + small exercises)              |
| 3  | SQLAlchemy async + Alembic + `users` table + DB check in `/health` |
| 4  | Auth: register, login, access JWT, protected route           |
| 5  | Conversations + messages CRUD                                |
| 6  | LLM abstraction + normal (non-streaming) chat + usage_logs   |
| 7  | SSE streaming                                                |
| 8  | React frontend: login, chat, streaming UI                    |
| 9  | Structured JSON responses                                    |
| 10 | Refresh tokens, hardening, tests, deployment prep            |

## Decisions
Significant decisions are recorded as short ADRs in `docs/decisions/`.
