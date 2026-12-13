"""Ex03 — Blocking the event loop.

Concept: the event loop runs on one thread. A blocking call (time.sleep, a sync DB driver,
`requests`) freezes it, so no other coroutine can run. asyncio.to_thread moves blocking
work to a worker thread and keeps the loop responsive.
Project use: why we use async libraries (asyncpg, an async HTTP client) in the backend.

A heartbeat task ticks every 0.2s. We measure the longest gap between ticks.
"""

import asyncio
import time
from collections.abc import Awaitable, Callable


async def heartbeat(stop: asyncio.Event, gaps: list[float]) -> None:
    last = time.perf_counter()
    while not stop.is_set():
        await asyncio.sleep(0.2)
        now = time.perf_counter()
        gaps.append(now - last)
        last = now


def blocking_io() -> None:
    time.sleep(1)  # stands in for a synchronous DB query or HTTP call


async def blocks_the_loop() -> None:
    blocking_io()  # BAD: runs on the event loop thread


async def offloaded_to_thread() -> None:
    await asyncio.to_thread(blocking_io)  # GOOD: runs in a worker thread


async def run_scenario(label: str, work: Callable[[], Awaitable[None]]) -> None:
    stop = asyncio.Event()
    gaps: list[float] = []
    ticker = asyncio.create_task(heartbeat(stop, gaps))
    await asyncio.sleep(0.3)  # let the heartbeat tick normally first
    await work()
    await asyncio.sleep(0.3)
    stop.set()
    await ticker
    print(f"  {label:<28} longest heartbeat gap: {max(gaps):.2f}s")


async def main() -> None:
    print("Heartbeat expected every ~0.20s")
    await run_scenario("time.sleep in async code", blocks_the_loop)
    await run_scenario("asyncio.to_thread", offloaded_to_thread)
    print("  -> blocking stalls everything (~1s gap); to_thread keeps the loop free (~0.2s)")


if __name__ == "__main__":
    asyncio.run(main())
