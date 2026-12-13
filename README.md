# AI Chat API

An AI chat application built as a learning-first project, following production-quality engineering practices.

## Stack
- **Frontend:** React + Vite
- **Backend:** Python, FastAPI, Pydantic
- **Database:** PostgreSQL, SQLAlchemy 2.0, Alembic
- **Auth:** JWT (access tokens first; refresh tokens later)
- **LLM:** external provider behind an internal abstraction
- **Streaming:** Server-Sent Events (SSE)

## Status
Milestone 2 complete: PostgreSQL in Docker, FastAPI skeleton with `/health`, async
fundamentals. Next: Milestone 3 (SQLAlchemy + Alembic).

## Docs
- [Architecture](docs/architecture.md)
- [Learning log](docs/learning-log.md)
- [Day 1, Part 1: Foundation & Backend Skeleton](docs/daily/day-01.md)
- [Day 1, Part 2: Async Python Fundamentals](docs/daily/day-01-part-2-async-fundamentals.md)
- [Async exercises (Milestone 2)](learning/m2-async/README.md)

## Setup
Prerequisites: Docker Desktop, Python 3.13+, [uv](https://docs.astral.sh/uv/).

1. Copy `.env.example` to `.env` and fill in values (change the passwords).
2. Start the database (from the repo root):
   ```bash
   docker compose up -d
   docker compose ps        # wait for "healthy"
   ```
3. Run the backend:
   ```bash
   cd backend
   uv sync
   uv run uvicorn app.main:app --reload
   ```
   Open http://127.0.0.1:8000/health and http://127.0.0.1:8000/docs.
4. Run tests and lint (from `backend/`):
   ```bash
   uv run pytest
   uv run ruff check .
   ```
