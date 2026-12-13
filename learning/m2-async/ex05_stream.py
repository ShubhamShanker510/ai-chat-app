"""Ex05 — Async generators and async context managers.

Concept: an async generator (`async def` + `yield`) produces values over time and is
consumed with `async for`. An async context manager (`async with`) guarantees setup and
teardown around a block.
Project use: streaming LLM tokens over SSE (M7); DB sessions (M3); the HTTP client (M6).

This simulates the M7 design: stream tokens, accumulate the full text, and on a client
disconnect close the upstream stream and save the partial text as incomplete.
"""

import asyncio
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager


@asynccontextmanager
async def db_session() -> AsyncIterator[str]:
    print("  [session] opened")
    try:
        yield "session-1"
    finally:
        print("  [session] closed")  # always runs, even if the block raises


async def fake_llm_stream() -> AsyncIterator[str]:
    tokens = "Async generators send each token as soon as it arrives.".split()
    try:
        for token in tokens:
            await asyncio.sleep(0.1)  # waiting for the provider's next chunk
            yield token + " "
    finally:
        print("\n  [stream] upstream closed")  # M7: cancel the provider request here


async def chat(disconnect_after: int | None) -> None:
    received: list[str] = []
    disconnected = False
    async with db_session():
        stream = fake_llm_stream()
        try:
            print("  tokens: ", end="")
            async for token in stream:
                print(token, end="", flush=True)  # M7: send as an SSE `delta` event
                received.append(token)
                if disconnect_after is not None and len(received) >= disconnect_after:
                    disconnected = True
                    break
        finally:
            # Close the generator now so its `finally` runs immediately,
            # rather than whenever it is garbage-collected.
            await stream.aclose()
        status = "incomplete" if disconnected else "complete"
        print(f"  saved message, status={status}: {''.join(received).strip()!r}")


async def main() -> None:
    print("1) Full stream: client stays connected")
    await chat(disconnect_after=None)

    print("\n2) Client disconnects after 3 tokens")
    await chat(disconnect_after=3)


if __name__ == "__main__":
    asyncio.run(main())
