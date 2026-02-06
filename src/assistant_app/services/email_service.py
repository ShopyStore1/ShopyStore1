from dataclasses import dataclass
from typing import Iterable


@dataclass
class EmailMessage:
    sender: str
    subject: str
    body: str


class EmailAutomationService:
    """Handles email ingestion, classification, and reply generation."""

    def fetch_unread(self) -> Iterable[EmailMessage]:
        return []

    def classify(self, message: EmailMessage) -> str:
        return "general"

    def draft_reply(self, message: EmailMessage) -> str:
        return """Hello,\n\nThank you for your message. I will review and respond shortly.\n"""
