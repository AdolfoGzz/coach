# 04: Garmin backfill

**What to build:** The coach starts with the athlete's existing history: everything the Personal API can reach is backfilled into the store, or a one-time Garmin export is imported if the API's reach is limited.

**Blocked by:** 03

**Human prerequisite:** Request the Garmin data export if the API reach is limited.

**Status:** ready-for-agent

- [ ] How far back the API reaches is recorded in the spec
- [ ] Backfill fills the same store and shape as the regular sync
- [ ] If the API is limited, a one-time export import fills the gap
- [ ] Backfill can be re-run safely without duplicates
- [ ] All real athlete data written by this ticket lives under the git-ignored `private/` folder (ADR-0002 pre-deploy exception); `git status` shows nothing new after a local run.
