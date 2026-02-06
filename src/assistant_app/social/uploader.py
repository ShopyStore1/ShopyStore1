from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class UploadRequest:
    platform: str
    video_path: str
    scheduled_for: Optional[datetime]
    title: str
    description: str


class SocialUploader:
    """Uploads videos via official platform APIs with scheduling support."""

    def upload(self, request: UploadRequest) -> str:
        return "pending_approval"
