"""Real Telegram adapter: Bot API over HTTPS with long polling.

The bot token is part of every request URL, so nothing here prints a URL,
a request, or an exception message from httpx; only exception type names.
"""

from collections.abc import Iterator
from typing import Any, cast

import httpx

from coach.events import ChatMessage

POLL_SECONDS = 30


class TelegramError(Exception):
    """A Bot API call failed. The message never contains the token."""


class TelegramBot:
    def __init__(self, token: str) -> None:
        self._client = httpx.Client(
            base_url=f"https://api.telegram.org/bot{token}/",
            # Must outlast the long-poll wait, or every quiet poll ends in ReadTimeout.
            timeout=httpx.Timeout(POLL_SECONDS + 15),
        )
        self._offset: int | None = None

    def send(self, chat_id: int, text: str) -> None:
        self._call("sendMessage", {"chat_id": chat_id, "text": text})

    def poll(self) -> Iterator[ChatMessage]:
        """Wait up to POLL_SECONDS for updates and yield the text messages among them."""
        params: dict[str, Any] = {"timeout": POLL_SECONDS, "allowed_updates": ["message"]}
        if self._offset is not None:
            params["offset"] = self._offset
        updates = cast(list[dict[str, Any]], self._call("getUpdates", params))
        for update in updates:
            self._offset = int(update["update_id"]) + 1
            message: dict[str, Any] = update.get("message") or {}
            text = message.get("text")
            if text is None:
                continue  # stickers, photos, joins: nothing to answer yet
            yield ChatMessage(chat_id=int(message["chat"]["id"]), text=str(text))

    def _call(self, method: str, payload: dict[str, Any]) -> Any:
        try:
            response = self._client.post(method, json=payload)
        except httpx.HTTPError as e:
            raise TelegramError(f"{method}: {type(e).__name__}") from None
        try:
            body = cast(dict[str, Any], response.json())
        except ValueError:
            raise TelegramError(f"{method}: HTTP {response.status_code}: response was not JSON") from None
        if not body.get("ok"):
            raise TelegramError(
                f"{method}: HTTP {response.status_code}: {body.get('description', 'no description')}"
            )
        return body["result"]
