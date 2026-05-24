from pydantic import BaseModel
from typing import Optional

class NewsItem(BaseModel):
    title: str
    description: Optional[str]
    url: Optional[str]
    published_at: Optional[str]

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            title=data.get('title'),
            description=data.get('description'),
            url=data.get('url'),
            published_at=data.get('publishedAt')
        )
