"""The four kinds of event the Coach accepts."""

from dataclasses import dataclass
from datetime import datetime
from typing import Any


@dataclass(frozen=True)
class ChatMessage:
    """A text message arriving from a Telegram chat."""

    chat_id: int
    text: str


@dataclass(frozen=True)
class ButtonPress:
    """An Approve/Reject button pressed under a proposal."""

    chat_id: int
    proposal_id: str
    approved: bool


@dataclass(frozen=True)
class SchedulerTick:
    """The scheduler waking the Coach at a given time."""

    at: datetime


@dataclass(frozen=True)
class GarminData:
    """New data fetched from Garmin."""

    records: list[dict[str, Any]]


Event = ChatMessage | ButtonPress | SchedulerTick | GarminData
