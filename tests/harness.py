"""Test harness: a Coach wired to fake Telegram, a controllable clock and a temp data dir.

Every test drives the Coach through its event interface and asserts on what
fake Telegram sent and what landed in the stores.
"""

from dataclasses import dataclass
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import pytest

from coach.core import Coach

ATHLETE_CHAT_ID = 1111
STRANGER_CHAT_ID = 2222
TZ = ZoneInfo("America/Chicago")


@dataclass(frozen=True)
class Sent:
    chat_id: int
    text: str


class FakeTelegram:
    def __init__(self) -> None:
        self.sent: list[Sent] = []

    def send(self, chat_id: int, text: str) -> None:
        self.sent.append(Sent(chat_id, text))


class FakeClock:
    def __init__(self, start: datetime) -> None:
        self._now = start

    def now(self) -> datetime:
        return self._now

    def set(self, when: datetime) -> None:
        self._now = when

    def advance(self, delta: timedelta) -> None:
        self._now += delta


@dataclass
class Harness:
    coach: Coach
    telegram: FakeTelegram
    clock: FakeClock
    data_dir: Path

    def log_file(self, day: str) -> Path:
        return self.data_dir / "log" / f"{day}.md"

    def log_text(self, day: str) -> str:
        return self.log_file(day).read_text()


@pytest.fixture
def harness(tmp_path: Path) -> Harness:
    telegram = FakeTelegram()
    clock = FakeClock(datetime(2026, 12, 1, 9, 30, tzinfo=TZ))
    coach = Coach(
        telegram=telegram,
        clock=clock,
        data_dir=tmp_path,
        athlete_chat_id=ATHLETE_CHAT_ID,
    )
    return Harness(coach, telegram, clock, tmp_path)
