from datetime import datetime
from pydantic import BaseModel, Field


class NewsItem(BaseModel):
    source: str
    title: str
    link: str
    summary: str = ""
    published: datetime | None = None
    fetched_at: datetime = Field(default_factory=datetime.utcnow)


class SearchResponse(BaseModel):
    query: str
    total: int
    items: list[NewsItem]
