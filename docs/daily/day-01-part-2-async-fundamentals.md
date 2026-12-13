# Day 1 — Part 2: Async Python Fundamentals (Milestone 2)

| | |
|---|---|
| **Date** | 2026-12-13 |
| **Milestone** | 2: Async fundamentals |
| **Status** | Planned |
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
- [x] Backend environment set up with `uv`; `httpx` is already a dev dependency

## Part A — Housekeeping (items left from Part 1)
- [ ] **A1.** Push to GitHub. Decide whether to rename `master` to `main`, then run
      `git push -u origin <branch>` (remote: `ShubhamShanker510/ai-chat-app`).
- [ ] **A2.** Add `.gitattributes` (`* text=auto eol=lf`) to standardise line endings, then
      renormalise.
- [ ] **A3.** Resolve the pytest deprecation warning: test whether replacing the `httpx` dev
      dependency with `httpx2` removes it; keep whichever is clean.

## Part B — Learning modules
For each module, Claude explains the concept and its role in this project, writes a complete,
commented exercise, runs it, and walks through the output. The focus for the developer is
understanding the concept, not writing the code.

| # | Module | Key ideas | Exercise |
|---|---|---|---|
| B1 | Concurrency models | Sequential vs concurrent vs parallel; I/O-bound vs CPU-bound; why async fits web APIs | (concept only) |
| B2 | Coroutines and the event loop | `async def`, `await`, `asyncio.run`; a coroutine runs only when awaited | `ex01_coroutines.py` |
| B3 | Running work concurrently | `asyncio.gather`, `asyncio.create_task`, `asyncio.TaskGroup`; measuring speed-ups | `ex02_concurrency.py` |
| B4 | Blocking the loop | `time.sleep` vs `asyncio.sleep`; `asyncio.to_thread` for blocking code | `ex03_blocking.py` |
| B5 | Timeouts and cancellation | `asyncio.timeout`, `CancelledError`, cleanup in `finally` | `ex04_timeouts.py` |
| B6 | Async generators and context managers | `async for`, `async with`; simulate a token stream | `ex05_stream.py` |
| B7 | Async in FastAPI | `def` routes run in a threadpool, `async def` routes run on the loop; when to use each | `ex06_fastapi_demo.py` + load test with `httpx.AsyncClient` |

Exercise files live in `learning/m2-async/`, with a short `README.md` explaining how to run them:
`uv run --project backend python learning/m2-async/ex01_coroutines.py`

## Part C — Consolidation
- [ ] **C1.** Concept review: go through the self-check questions with Claude; Claude records
      the agreed answers in the learning log.
- [ ] **C2.** Learning-log entry for M2.
- [ ] **C3.** Commit: `docs(learning): add milestone 2 async exercises` (plus housekeeping
      commits from Part A).

### Self-check questions
1. What does the event loop do while a coroutine is waiting on `await`?
2. Why does `time.sleep(2)` inside an `async def` route slow down *every* request?
3. When should a FastAPI route be a plain `def` instead of `async def`?
4. What happens to a running task when it is cancelled, and where does cleanup belong?
5. How would an async generator let us send LLM tokens to the browser as they arrive?

## Definition of done
- [ ] All six exercises run and the measured timings match expectations
- [ ] Self-check questions reviewed and answers recorded in the learning log
- [ ] Housekeeping items A1–A3 resolved
- [ ] Work committed; `git status` clean

## Next
**Milestone 3:** SQLAlchemy 2.0 (async) + Alembic + `users` table, plus the database check in
`/health`.

## Session summary
_Completed at the end of the session: outcomes, issues, and next steps._
