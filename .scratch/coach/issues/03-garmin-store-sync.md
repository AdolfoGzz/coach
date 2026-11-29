# 03: Garmin store and regular sync

**What to build:** The coach keeps the athlete's Garmin data current: sleep, HRV, resting HR, Body Battery and Activities are synced regularly into one SQLite file, each row keeping Garmin's raw JSON next to a few indexed columns (ADR-0001). The time of the last successful sync is recorded so alerts can use it later.

**Blocked by:** 02

**Status:** ready-for-agent

- [ ] New Garmin data arrives in the store as a "new Garmin data" event through the Coach event interface
- [ ] Every row keeps the full raw response; nothing Garmin sends is dropped
- [ ] Date-range queries by type (for example last 14 days of sleep) are fast and covered by tests against fixtures
- [ ] Re-syncing the same day does not create duplicates
- [ ] The last successful sync time and the last Garmin error are recorded where a separate process can read them
- [ ] Polling rate respects what ticket 02 found about safe rates
- [ ] All real athlete data written by this ticket lives under the git-ignored `private/` folder (ADR-0002 pre-deploy exception); `git status` shows nothing new after a local run.
