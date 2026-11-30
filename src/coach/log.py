"""The Log: add-only, one markdown file per day. Files are only ever appended to."""

from datetime import datetime
from pathlib import Path
from typing import Literal

Speaker = Literal["athlete", "coach"]


class Log:
    def __init__(self, data_dir: Path) -> None:
        self._dir = data_dir / "log"

    def append_chat(self, at: datetime, speaker: Speaker, text: str) -> None:
        self._dir.mkdir(parents=True, exist_ok=True)
        day_file = self._dir / f"{at.date().isoformat()}.md"
        with day_file.open("a", encoding="utf-8") as f:
            body = text.replace("\n", "\n  ")  # continuation lines stay inside the entry
            f.write(f"- {at:%H:%M} {speaker}: {body}\n")
