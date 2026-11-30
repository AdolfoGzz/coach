# 01: Walking skeleton: a local bot that answers only you

**What to build:** The athlete messages the Telegram bot from their own chat and gets a reply; messages from any other chat are ignored. Every message, in and out, is written to that day's Log file. Underneath, this sets up the Coach event interface (chat message, button press, scheduler tick, new Garmin data) and the test harness with fake Telegram and a controllable clock, so every later ticket tests through the same seam.

**Blocked by:** None (can start immediately)

**Human prerequisite:** Create the bot with BotFather and provide the token and your chat ID (a `/wizard` script can capture them into `.env`).

**Status:** done

- [x] A message from the athlete's chat ID gets a reply; a message from any other chat gets none and is not logged
- [x] Both messages of each exchange are appended to the day's Log file, never edited
- [x] Tests send events through the Coach event interface and assert on fake-Telegram output and the Log, with no real network
- [x] The clock is injectable, and day boundaries in the Log follow it
- [x] Bot token and chat ID come from the environment, never the repo
- [x] All real athlete data written by this ticket lives under the git-ignored `private/` folder (ADR-0002 pre-deploy exception); `git status` shows nothing new after a local run.
- [x] Live check, recorded in the spec's "Verify during the build": the bot can send a message first after the athlete has messaged it once

## Comments

- 2026-11-30: Implemented. Run with `uv run --env-file .env coach`; send first with `uv run --env-file .env coach-send "text"`. Tests drive `Coach.handle(event)` through the harness in `tests/harness.py` (fake Telegram, controllable clock, temp data dir). Live send-first check passed. The full round trip was also seen live: the athlete's "Hello" got a reply, and both lines landed in `private/log/2026-11-30.md`.
- 2026-11-30: Left for later tickets: `SystemClock` uses the host timezone, so set the athlete's timezone on EC2 or Log day boundaries fall at UTC midnight (ticket 09/10). `REPO_ROOT` from `__file__` only works with uv's editable install; the deploy should set `COACH_DATA_DIR` explicitly. `allowed_updates` must add `callback_query` when buttons arrive (ticket 06).
