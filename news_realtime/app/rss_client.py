import asyncio
from datetime import datetime
import feedparser
import httpx

from .models import NewsItem


async def fetch_feed(source_name: str, url: str, timeout_sec: int = 15) -> list[NewsItem]:
    async with httpx.AsyncClient(timeout=timeout_sec, follow_redirects=True) as client:
        resp = await client.get(url)
        resp.raise_for_status()

    parsed = feedparser.parse(resp.text)
    items: list[NewsItem] = []
    for entry in parsed.entries:
        published = None
        if getattr(entry, "published_parsed", None):
            published = datetime(*entry.published_parsed[:6])
        items.append(
            NewsItem(
                source=source_name,
                title=getattr(entry, "title", ""),
                link=getattr(entry, "link", ""),
                summary=getattr(entry, "summary", ""),
                published=published,
            )
        )
    return items


async def fetch_all(sources: list[dict]) -> list[NewsItem]:
    tasks = [fetch_feed(s["name"], s["url"]) for s in sources]
    results = await asyncio.gather(*tasks, return_exceptions=True)

    merged: list[NewsItem] = []
    for result in results:
        if isinstance(result, Exception):
            continue
        merged.extend(result)
    return merged
