import time
from news_realtime.app.indexer import InMemoryNewsIndex
from news_realtime.app.models import NewsItem


def main():
    idx = InMemoryNewsIndex(max_items=20000)
    items = [
        NewsItem(source="bench", title=f"news {i} ai", link=str(i), summary="fast search")
        for i in range(10000)
    ]
    idx.upsert_many(items)

    start = time.time()
    for _ in range(200):
        idx.search("ai", limit=20)
    cost = time.time() - start
    print(f"200 queries cost: {cost:.4f}s")


if __name__ == "__main__":
    main()
