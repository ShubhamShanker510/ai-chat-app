"""Ex01 — Coroutines and the event loop.

Concept: calling an `async def` function creates a coroutine object; it runs only when
awaited. `await` suspends the coroutine and hands control back to the event loop.
Project use: every async route and service in the backend.
"""

import asyncio
import time


async def fetch(name: str, delay: float) -> str:
    print(f"  start {name}")
    # asyncio.sleep stands in for real I/O (a DB query, an LLM API call).
    # While it waits, the event loop is free to run other coroutines.
    await asyncio.sleep(delay)
    print(f"  done  {name}")
    return f"{name}-result"


async def main() -> None:
    print("1) Calling an async function does not run it")
    coro = fetch("A", 1)
    print(f"  fetch('A', 1) returned a {type(coro).__name__} object; 'start A' was not printed")
    coro.close()  # discard it without running (avoids a 'never awaited' warning)

    print("\n2) Sequential awaits: each call waits for the previous one")
    start = time.perf_counter()
    for name in ("A", "B", "C"):
        await fetch(name, 1)
    print(f"  total: {time.perf_counter() - start:.2f}s (expected ~3s)")


if __name__ == "__main__":
    # asyncio.run creates the event loop, runs main() to completion, then closes the loop.
    asyncio.run(main())
