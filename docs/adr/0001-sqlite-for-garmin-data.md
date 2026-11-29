# SQLite for Garmin data, with raw payloads kept

Everything else the coach keeps is plain readable files, but the Garmin data goes in one SQLite file. The coach needs fast date-range queries ("last 14 days of sleep") over a large backfill, which files are bad at. Each row keeps Garmin's raw JSON response next to a few indexed columns (type, date, activity ID), so no field Garmin sends is ever lost even if the coach doesn't use it yet.

## Considered Options

- One JSON file per response: readable, but slow and awkward to query by date range.
- Postgres: more than a single-user bot needs, and another service to run and back up.
