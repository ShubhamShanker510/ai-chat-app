"""Ex06 — `def` vs `async def` routes in FastAPI.

Concept: FastAPI runs `def` routes in a threadpool, so blocking calls there are tolerated.
`async def` routes run on the event loop, so they must only use non-blocking (awaited) I/O.
Project use: choosing the route type for every endpoint from M3 onward.

The script starts a uvicorn server in a background thread, then sends 5 concurrent
requests to each route and measures the total time.
"""

import asyncio
import threading
import time

import httpx2
import uvicorn
from fastapi import FastAPI

HOST, PORT = "127.0.0.1", 8765
app = FastAPI()


@app.get("/def-blocking")
def def_blocking() -> dict[str, str]:
    time.sleep(1)  # acceptable: runs in a worker thread
    return {"route": "def-blocking"}


@app.get("/async-blocking")
async def async_blocking() -> dict[str, str]:
    time.sleep(1)  # ANTI-PATTERN: blocks the event loop; requests queue up
    return {"route": "async-blocking"}


@app.get("/async-nonblocking")
async def async_nonblocking() -> dict[str, str]:
    await asyncio.sleep(1)  # correct: yields to the loop while waiting
    return {"route": "async-nonblocking"}


async def load_test(client: httpx2.AsyncClient, path: str, requests: int = 5) -> float:
    start = time.perf_counter()
    responses = await asyncio.gather(*(client.get(path) for _ in range(requests)))
    assert all(r.status_code == 200 for r in responses)
    return time.perf_counter() - start


async def run_load_tests() -> None:
    cases = [
        ("/def-blocking", "~1s: threadpool runs them in parallel"),
        ("/async-blocking", "~5s: event loop blocked, one at a time"),
        ("/async-nonblocking", "~1s: loop interleaves the waits"),
    ]
    async with httpx2.AsyncClient(base_url=f"http://{HOST}:{PORT}", timeout=30) as client:
        print("5 concurrent requests per route, each doing 1s of 'I/O':")
        for path, expected in cases:
            took = await load_test(client, path)
            print(f"  {path:<20} {took:5.2f}s   (expected {expected})")


def main() -> None:
    server = uvicorn.Server(uvicorn.Config(app, host=HOST, port=PORT, log_level="warning"))
    # The server gets its own thread (and event loop), so the client's timings
    # are not affected by the server blocking its loop.
    thread = threading.Thread(target=server.run, daemon=True)
    thread.start()
    while not server.started:
        time.sleep(0.05)
    try:
        asyncio.run(run_load_tests())
    finally:
        server.should_exit = True
        thread.join()


if __name__ == "__main__":
    main()
