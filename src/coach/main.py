"""Entry points. Configuration comes only from the environment:

    TELEGRAM_BOT_TOKEN  the bot's token from BotFather
    TELEGRAM_CHAT_ID    the athlete's chat ID; every other chat is ignored
    COACH_DATA_DIR      where athlete data lives (default: private/, git-ignored)

Run with `uv run --env-file .env coach`.
"""

import os
import sys
import time
from dataclasses import dataclass
from pathlib import Path

from coach.core import Coach
from coach.ports import SystemClock
from coach.telegram import TelegramBot, TelegramError

RETRY_SECONDS = 5


@dataclass(frozen=True)
class Config:
    token: str
    chat_id: int
    data_dir: Path


def load_config() -> Config:
    missing = [k for k in ("TELEGRAM_BOT_TOKEN", "TELEGRAM_CHAT_ID") if not os.environ.get(k)]
    if missing:
        sys.exit(f"Missing environment variables: {', '.join(missing)}. "
                 "Run with `uv run --env-file .env ...`.")
    try:
        chat_id = int(os.environ["TELEGRAM_CHAT_ID"])
    except ValueError:
        sys.exit("TELEGRAM_CHAT_ID must be a number.")
    return Config(
        token=os.environ["TELEGRAM_BOT_TOKEN"],
        chat_id=chat_id,
        data_dir=Path(os.environ.get("COACH_DATA_DIR", "private")),
    )


def main() -> None:
    """Run the bot: long-poll Telegram and hand every message to the Coach."""
    config = load_config()
    bot = TelegramBot(config.token)
    coach = Coach(
        telegram=bot,
        clock=SystemClock(),
        data_dir=config.data_dir,
        athlete_chat_id=config.chat_id,
    )
    print(f"Coach running; Log in {config.data_dir / 'log'}. Ctrl-C to stop.", flush=True)
    while True:
        try:
            for message in bot.poll():
                coach.handle(message)
        except TelegramError as e:
            print(f"Telegram error, retrying in {RETRY_SECONDS}s: {e}", file=sys.stderr, flush=True)
            time.sleep(RETRY_SECONDS)
        except KeyboardInterrupt:
            return


def send() -> None:
    """Send one message to the athlete first, without waiting for them: `coach-send "text"`."""
    config = load_config()
    text = " ".join(sys.argv[1:]) or "Hello from your coach."
    try:
        TelegramBot(config.token).send(config.chat_id, text)
    except TelegramError as e:
        sys.exit(f"Send failed: {e}")
    print("Sent.")
