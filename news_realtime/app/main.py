import asyncio
from contextlib import suppress

from fastapi import FastAPI

from .models import SearchResponse
from .service import NewsService

app = FastAPI(title="Realtime News Search MVP", version="0.1.0")
service = NewsService(source_file="news_realtime/configs/sources.yaml")
_refresh_task = None


async def refresh_loop(interval_sec: int = 300):
    while True:
        await service.refresh()
        await asyncio.sleep(interval_sec)


@app.on_event("startup")
async def startup_event():
    global _refresh_task
    await service.refresh()
    _refresh_task = asyncio.create_task(refresh_loop())


@app.on_event("shutdown")
async def shutdown_event():
    if _refresh_task:
        _refresh_task.cancel()
        with suppress(asyncio.CancelledError):
            await _refresh_task


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.get("/search", response_model=SearchResponse)
async def search(q: str = "", limit: int = 20):
    items = service.index.search(q, limit=limit)
    return SearchResponse(query=q, total=len(items), items=items)


@app.post("/refresh")
async def refresh():
    return await service.refresh()
