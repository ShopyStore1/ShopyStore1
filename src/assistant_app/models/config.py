from dataclasses import dataclass, field
from typing import Dict, List


@dataclass
class AISettings:
    model: str = "gpt-4.1-mini"
    creativity: str = "Balanced"
    output_language: str = "English"
    prompt_templates: Dict[str, str] = field(default_factory=dict)


@dataclass
class AutomationSettings:
    enable_gmail: bool = False
    enable_outlook: bool = False
    auto_classify: bool = True
    approval_required: bool = True
    research_enabled: bool = True
    trending_enabled: bool = True
    topic_sources: List[str] = field(default_factory=list)


@dataclass
class ContentSettings:
    generate_scripts: bool = True
    enable_text_to_video: bool = False
    enable_subtitles: bool = True
    language: str = "English"
    auto_intro: bool = True
    auto_music: bool = True


@dataclass
class SocialSettings:
    youtube: bool = False
    tiktok: bool = False
    instagram: bool = False
    facebook: bool = False
    scheduling_enabled: bool = True
    manual_validation: bool = True


@dataclass
class AppConfig:
    ai: AISettings = field(default_factory=AISettings)
    automation: AutomationSettings = field(default_factory=AutomationSettings)
    content: ContentSettings = field(default_factory=ContentSettings)
    social: SocialSettings = field(default_factory=SocialSettings)
