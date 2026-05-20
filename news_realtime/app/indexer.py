from collections import OrderedDict
from .models import NewsItem


class InMemoryNewsIndex:
    def __init__(self, max_items: int = 5000) -> None:
        self.max_items = max_items
        self._store: OrderedDict[str, NewsItem] = OrderedDict()

    def _key(self, item: NewsItem) -> str:
        return item.link or f"{item.source}:{item.title}"

    def upsert_many(self, items: list[NewsItem]) -> int:
        count = 0
        for item in items:
            key = self._key(item)
            self._store[key] = item
            self._store.move_to_end(key)
            count += 1
        while len(self._store) > self.max_items:
            self._store.popitem(last=False)
        return count

    def search(self, query: str, limit: int = 20) -> list[NewsItem]:
        q = query.lower().strip()
        if not q:
            return list(self._store.values())[-limit:][::-1]

        hits = [
            item
            for item in reversed(self._store.values())
            if q in item.title.lower() or q in item.summary.lower()
        ]
        return hits[:limit]
