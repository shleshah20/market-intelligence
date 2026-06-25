from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional


@dataclass(slots=True)
class Tweet:

    username: str
    timestamp: datetime
    content: str

    hashtags: List[str] = field(default_factory=list)
    mentions: List[str] = field(default_factory=list)

    likes: int = 0
    replies: int = 0
    reposts: int = 0
    views: int = 0
    signal: float = 0.0
    sentiment: float = 0.0
    source: str = ""
    confidence: float = 0.0

    url: Optional[str] = None

    