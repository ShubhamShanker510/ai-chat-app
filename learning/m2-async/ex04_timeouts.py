"""Ex04 — Timeouts and cancellation.

Concept: asyncio.timeout bounds how long we wait. Cancelling a task raises CancelledError
inside it at its current await; cleanup belongs in `finally`, and CancelledError must be
re-raised.
Project use: LLM call timeouts (M6); a client disconnecting mid-stream (M7), where the
partial answer is saved with status=incomplete.
"""

import asyncio
import time


async def slow_llm_call() -> str:
    await asyncio.sleep(3)  # a provider that is taking too long
    return "full answer"


async def generate(partial: list[str]) -> None:
    try:
        for i in range(10):
            await asyncio.sleep(0.2)  # waiting for the next token
            partial.append(f"tok{i}")
        print("  generation finished")
    except asyncio.CancelledError:
        print(f"  cancelled after {len(partial)} tokens")
        raise  # re-raise: swallowing it would leave the task looking 'successful'
    finally:
        # Runs on success, error and cancellation alike.
        print(f"  finally: save '{' '.join(partial)}' with status=incomplete")


async def main() -> None:
    print("1) asyncio.timeout: give up on a slow call")
    start = time.perf_counter()
    try:
        async with asyncio.timeout(0.5):
            await slow_llm_call()
    except TimeoutError:
        print(f"  TimeoutError after {time.perf_counter() - start:.2f}s (expected ~0.5s)")
        print("  in M6 this becomes a clean error response instead of a hung request")

    print("\n2) Cancellation: cleanup runs in finally")
    partial: list[str] = []
    task = asyncio.create_task(generate(partial))
    await asyncio.sleep(0.7)  # the client disconnects after ~0.7s
    task.cancel()
    try:
        await task
    except asyncio.CancelledError:
        print(f"  task.cancelled() = {task.cancelled()}")


if __name__ == "__main__":
    asyncio.run(main())
