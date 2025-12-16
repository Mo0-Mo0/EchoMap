from dataclasses import dataclass
from datetime import datetime
from typing  import Optional

@dataclass
class Comment:
    source: str
    article_url: str
    article_title: Optional[str]
    article_text: Optional[str]
    comment_id: str
    parent_id: Optional[str]
    author_id_hash: Optional[str]
    timestamp: Optional[datetime]
    text: str
