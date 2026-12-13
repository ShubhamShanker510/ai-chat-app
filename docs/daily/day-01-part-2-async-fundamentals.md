# Day 1 — Part 2: Async Python Fundamentals (Milestone 2) ✅ Completed

| | |
|---|---|
| **Date** | 2026-12-13 |
| **Milestone** | 2: Async fundamentals |
| **Status** | Completed |
| **Previous** | [Part 1: Foundation & Backend Skeleton](day-01.md) |

## Objective
Build a working understanding of asynchronous Python before it is used in production code.
By the end of this session you should be able to explain, and show in code, how the event loop
runs concurrent I/O, why blocking calls are harmful, and how the async patterns map to the
upcoming milestones:

| Concept | Used in |
|---|---|
| `async`/`await`, event loop | Every async endpoint |
| Async context managers (`async with`) | Database sessions (M3), HTTP client (M6) |
| Timeouts and cancellation | LLM calls (M6), client disconnects during streaming (M7) |
| Async generators (`async for`) | Token streaming over SSE (M7) |
| `def` vs `async def` in FastAPI | All routes from M3 onward |

## Scope
**In scope:** Concepts, standalone exercises and a small FastAPI demo, all kept in
`learning/m2-async/`. None of it goes into the application code under `backend/app/`.

**Out of scope:** SQLAlchemy, Alembic, database access from the app, LLM calls.

## Prerequisites
- [x] Part 1 complete (`a024adc`)
- [x] Backend environment set up with `uv`

## Part A — Housekeeping (items left from Part 1)
- [x] **A1.** Push to GitHub: branch renamed to `main` and pushed to
      `origin` (`ShubhamShanker510/ai-chat-app`).
- [x] **A2.** `.gitattributes` (`* text=auto eol=lf`) added; all text files verified as LF
      → `9e2b275`.
- [x] **A3.** Dev dependency `httpx` replaced with `httpx2`; pytest warning removed
      → `362fd63`.

## Part B — Learning modules
For each module, Claude explains the concept and its role in this project, writes a complete,
commented exercise, runs it, and walks through the output. The focus for the developer is
understanding the concept, not writing the code.

| # | Module | Exercise | Measured result |
|---|---|---|---|
| B1 | Concurrency models | (concept only) | — |
| B2 | Coroutines and the event loop | `ex01_coroutines.py` | 3 sequential 1s awaits: 3.03s |
| B3 | Running work concurrently | `ex02_concurrency.py` | 3 × 1s concurrently: 1.01s; failing TaskGroup cancelled peers at 0.51s |
| B4 | Blocking the loop | `ex03_blocking.py` | Heartbeat gap 1.12s (blocking) vs 0.22s (`to_thread`) |
| B5 | Timeouts and cancellation | `ex04_timeouts.py` | Timeout at 0.51s; cancelled task saved partial output in `finally` |
| B6 | Async generators and context managers | `ex05_stream.py` | Disconnect after 3 tokens saved as `incomplete`; session and stream closed |
| B7 | Async in FastAPI | `ex06_fastapi_demo.py` | 5 requests: `def` 1.07s, blocking `async def` 5.02s, non-blocking `async def` 1.02s |

All exercises are in `learning/m2-async/` (see its `README.md`) → `1982834`.

## Part C — Consolidation
- [x] **C1.** Concept review: self-check answers recorded in the learning log.
- [x] **C2.** Learning-log entry for M2.
- [x] **C3.** Work committed and pushed.

### Self-check questions
1. What does the event loop do while a coroutine is waiting on `await`?
2. Why does `time.sleep(2)` inside an `async def` route slow down *every* request?
3. When should a FastAPI route be a plain `def` instead of `async def`?
4. What happens to a running task when it is cancelled, and where does cleanup belong?
5. How would an async generator let us send LLM tokens to the browser as they arrive?

Answers: see the M2 entry in [`docs/learning-log.md`](../learning-log.md).

## Definition of done
- [x] All six exercises run and the measured timings match expectations
- [x] Self-check questions reviewed and answers recorded in the learning log
- [x] Housekeeping items A1–A3 resolved
- [x] Work committed; `git status` clean

## Next
**Milestone 3:** SQLAlchemy 2.0 (async) + Alembic + `users` table, plus the database check in
`/health`.

## Session summary
**Outcome:** Milestone 2 complete. Repository housekeeping finished (GitHub remote, LF line
endings, clean test run). Six async exercises demonstrate, with measured timings, every async
pattern the backend will use.

**Key rules carried forward:**
- Use only non-blocking, awaited I/O inside `async def`; use `def` or `asyncio.to_thread` for
  sync-only code.
- Bound external calls with timeouts; put cleanup in `finally`; re-raise `CancelledError`.
- Stream with async generators and close them explicitly on early exit.

**Open items:** None.

**Next session:** Milestone 3: async SQLAlchemy engine and session, Alembic setup, `users`
model and first migration, database check in `/health`.
