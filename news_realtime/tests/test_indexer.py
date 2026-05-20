from news_realtime.app.indexer import InMemoryNewsIndex
from news_realtime.app.models import NewsItem


def test_search_basic():
    idx = InMemoryNewsIndex()
    idx.upsert_many(
        [
            NewsItem(source="A", title="AI beats baseline", link="1", summary=""),
            NewsItem(source="B", title="Market update", link="2", summary="NVIDIA AI"),
        ]
    )
    hits = idx.search("ai")
    assert len(hits) == 2
