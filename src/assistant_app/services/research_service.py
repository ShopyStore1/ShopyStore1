from dataclasses import dataclass
from typing import List


@dataclass
class ResearchSummary:
    topic: str
    bullets: List[str]
    sources: List[str]


class ResearchService:
    """Performs compliant web research and produces structured summaries."""

    def summarize_topic(self, topic: str) -> ResearchSummary:
        return ResearchSummary(
            topic=topic,
            bullets=["Summary will appear after running the research pipeline."],
            sources=[],
        )
