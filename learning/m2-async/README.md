# Milestone 2 — Async Python Fundamentals

Standalone exercises that demonstrate the async concepts used throughout the backend.
They are learning material only and are not part of the application (`backend/app/`).

## How to run
From the repository root:

```bash
uv run --project backend python learning/m2-async/ex01_coroutines.py
```

Each script prints labelled steps with measured timings and the expected result.

## Exercises

| File | Concept | Used in the project |
|---|---|---|
| `ex01_coroutines.py` | Coroutines, `await`, the event loop, `asyncio.run` | Every async route and service |
| `ex02_concurrency.py` | `gather`, `create_task`, `TaskGroup`, failure handling | Independent I/O within one request |
| `ex03_blocking.py` | Blocking vs non-blocking calls, `asyncio.to_thread` | Choosing async libraries (asyncpg, async HTTP client) |
| `ex04_timeouts.py` | `asyncio.timeout`, cancellation, cleanup in `finally` | LLM timeouts (M6), client disconnects (M7) |
| `ex05_stream.py` | Async generators, async context managers | SSE token streaming (M7), DB sessions (M3) |
| `ex06_fastapi_demo.py` | `def` vs `async def` routes under concurrent load | Route design from M3 onward |
