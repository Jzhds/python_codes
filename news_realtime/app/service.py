from pathlib import Path
import yaml

from .indexer import InMemoryNewsIndex
from .rss_client import fetch_all


class NewsService:
    def __init__(self, source_file: str, max_items: int = 5000) -> None:
        self.source_file = Path(source_file)
        self.index = InMemoryNewsIndex(max_items=max_items)

    def load_sources(self) -> list[dict]:
        data = yaml.safe_load(self.source_file.read_text(encoding="utf-8"))
        return data.get("sources", [])

    async def refresh(self) -> dict:
        sources = self.load_sources()
        items = await fetch_all(sources)
        ingested = self.index.upsert_many(items)
        return {"sources": len(sources), "fetched": len(items), "ingested": ingested}
