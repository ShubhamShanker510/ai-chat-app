"""Ex02 — Running coroutines concurrently.

Concept: gather, create_task and TaskGroup run several coroutines at once on one thread.
TaskGroup (Python 3.11+) is "structured concurrency": if one task fails, the others are
cancelled and the error is raised as an ExceptionGroup.
Project use: independent I/O in one request (e.g. load history while saving a message).
"""

import asyncio
import time


async def fetch(name: str, delay: float, fail: bool = False) -> str:
    try:
        await asyncio.sleep(delay)
        if fail:
            raise RuntimeError(f"{name} failed")
        return f"{name}-ok"
    except asyncio.CancelledError:
        print(f"  {name} was cancelled")
        raise  # always re-raise so the cancellation completes


def elapsed(start: float) -> str:
    return f"{time.perf_counter() - start:.2f}s"


async def main() -> None:
    print("1) asyncio.gather: run awaitables concurrently, results in call order")
    start = time.perf_counter()
    results = await asyncio.gather(fetch("A", 1), fetch("B", 1), fetch("C", 1))
    print(f"  {results} in {elapsed(start)} (expected ~1s, not 3s)")

    print("\n2) asyncio.create_task: start work now, await it later")
    start = time.perf_counter()
    task = asyncio.create_task(fetch("background", 1))
    await asyncio.sleep(0.5)  # other work happens while the task runs
    print(f"  other work finished at {elapsed(start)}; now awaiting the task")
    print(f"  {await task} in {elapsed(start)} (expected ~1s total)")

    print("\n3) asyncio.TaskGroup: all tasks finish before the block exits")
    start = time.perf_counter()
    async with asyncio.TaskGroup() as tg:
        tasks = [tg.create_task(fetch(name, 1)) for name in ("A", "B", "C")]
    print(f"  {[t.result() for t in tasks]} in {elapsed(start)} (expected ~1s)")

    print("\n4) TaskGroup failure: one task fails, the others are cancelled")
    start = time.perf_counter()
    try:
        async with asyncio.TaskGroup() as tg:
            tg.create_task(fetch("slow-1", 2))
            tg.create_task(fetch("slow-2", 2))
            tg.create_task(fetch("bad", 0.5, fail=True))
    except* RuntimeError as group:
        errors = [str(e) for e in group.exceptions]
        print(f"  caught {errors} after {elapsed(start)} (expected ~0.5s, not 2s)")


if __name__ == "__main__":
    asyncio.run(main())
