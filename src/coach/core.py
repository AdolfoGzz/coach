"""The Coach: the single entry point. Events go in; Telegram messages and store changes come out."""

from pathlib import Path

from coach.events import ChatMessage, Event
from coach.log import Log
from coach.ports import Clock, Telegram


class Coach:
    def __init__(
        self,
        *,
        telegram: Telegram,
        clock: Clock,
        data_dir: Path,
        athlete_chat_id: int,
    ) -> None:
        self._telegram = telegram
        self._clock = clock
        self._log = Log(data_dir)
        self._athlete_chat_id = athlete_chat_id

    def handle(self, event: Event) -> None:
        match event:
            case ChatMessage():
                self._on_chat(event)
            case _:
                pass  # Button presses, scheduler ticks and Garmin data arrive in later tickets.

    def _on_chat(self, message: ChatMessage) -> None:
        if message.chat_id != self._athlete_chat_id:
            return  # Only the athlete's chat is answered or recorded.
        self._log.append_chat(self._clock.now(), "athlete", message.text)
        reply = "Got it. I'm not thinking yet, but I've logged your message."
        self._telegram.send(self._athlete_chat_id, reply)
        self._log.append_chat(self._clock.now(), "coach", reply)
