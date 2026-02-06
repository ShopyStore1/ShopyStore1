from dataclasses import dataclass
from typing import List


@dataclass
class VideoScript:
    topic: str
    sections: List[str]


@dataclass
class VideoAsset:
    path: str
    description: str


class VideoScriptService:
    """Generates structured scripts for short and long-form videos."""

    def generate(self, topic: str) -> VideoScript:
        return VideoScript(topic=topic, sections=["Intro", "Main points", "Call to action"])


class VideoProductionService:
    """Coordinates text-to-video or image-to-video APIs when configured."""

    def generate_assets(self, script: VideoScript) -> List[VideoAsset]:
        return []

    def assemble_video(self, assets: List[VideoAsset]) -> str:
        return "videos/final_output.mp4"


class SubtitleService:
    """Produces subtitles and translations for the final video."""

    def generate_subtitles(self, video_path: str, language: str) -> str:
        return "subtitles/output.srt"
