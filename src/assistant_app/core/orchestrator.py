from dataclasses import dataclass
from typing import List

from assistant_app.content.video_pipeline import SubtitleService, VideoProductionService, VideoScriptService
from assistant_app.services.email_service import EmailAutomationService
from assistant_app.services.research_service import ResearchService
from assistant_app.services.trending_service import TrendingService
from assistant_app.social.uploader import SocialUploader


@dataclass
class AutomationStatus:
    name: str
    state: str


class AutomationOrchestrator:
    """Coordinates automation modules with compliance and approval checks."""

    def __init__(self) -> None:
        self.email_service = EmailAutomationService()
        self.research_service = ResearchService()
        self.trending_service = TrendingService()
        self.video_script_service = VideoScriptService()
        self.video_production_service = VideoProductionService()
        self.subtitle_service = SubtitleService()
        self.social_uploader = SocialUploader()

    def current_status(self) -> List[AutomationStatus]:
        return [
            AutomationStatus("Email automation", "paused"),
            AutomationStatus("Research", "idle"),
            AutomationStatus("Trending", "idle"),
            AutomationStatus("Content pipeline", "idle"),
            AutomationStatus("Social posting", "awaiting approval"),
        ]
