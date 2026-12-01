# Coding standards

Judgement calls for the reviewer. Mechanical rules live in `scripts/hooks/pre-commit` (secrets, athlete data, typecheck, tests), so they are not repeated here.

## Tests go through the Coach

Behaviour tests send an event to `Coach.handle(event)` through the harness in `tests/harness.py`, then assert on what fake Telegram sent and what the stores hold. A new adapter (Garmin, Claude) gets a fake in the harness, not a mock inside a test. Expected values come from the spec or a worked example, never recomputed the way the code computes them. (Spec, "Testing Decisions".)

## Every Telegram message is logged

Any code path that sends a Telegram message writes it to the day's Log, including manual tools like `coach-send`. The Log is only appended to, never edited.

## Secrets stay out of output

The bot token is part of every Telegram request URL. Report HTTP failures by method, status and exception type name only. Never print or log a URL, a request, or an HTTP client's exception message, and never write an exception into the Log.

## Athlete data paths

Code writes athlete data only under the configured data dir (`COACH_DATA_DIR`, which defaults to the repo's git-ignored `private/`). Fixtures in `tests/` are scrubbed of anything personal before they are committed (ADR-0002).
