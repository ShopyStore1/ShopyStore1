from dataclasses import dataclass
from typing import List


@dataclass
class TrendingTopic:
    title: str
    source: str
    score: float


class TrendingService:
    """Fetches trending topics from approved public sources."""

    def fetch_trending(self) -> List[TrendingTopic]:
        return []
