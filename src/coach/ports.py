"""The boundaries the Coach talks through. Real adapters and test fakes both satisfy these."""

from datetime import datetime
from typing import Protocol


class Telegram(Protocol):
    def send(self, chat_id: int, text: str) -> None: ...


class Clock(Protocol):
    def now(self) -> datetime:
        """The current time, timezone-aware. The Log's day boundaries follow it."""
        ...


class SystemClock:
    def now(self) -> datetime:
        return datetime.now().astimezone()
