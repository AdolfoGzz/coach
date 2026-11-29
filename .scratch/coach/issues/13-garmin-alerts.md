# 13: Garmin alerts

**What to build:** The watchdog also alerts when Garmin access fails, when no watch sync has arrived for too long, and once before the Garmin key expires.

**Blocked by:** 03, 12

**Status:** ready-for-agent

- [ ] Alert when the recorded last Garmin error shows access failing
- [ ] Alert when the last successful sync is older than a set limit
- [ ] Key-expiry reminder sent once, a set number of days before expiry
- [ ] Tested at the watchdog seam
