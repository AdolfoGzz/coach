# 19: Activity matching

**What to build:** Each Activity is matched to its Session: same day, same Garmin activity type, time of day ignored. Ties go to the closer duration. Unmatched Activities are Unplanned Activities and count toward actual load; Sessions with no Activity by day end are Missed Sessions, logged and dropped. When an Activity can't be matched to any Session, the coach asks the athlete to fix it.

**Blocked by:** 03, 15

**Status:** ready-for-agent

- [ ] Matching rules covered by tests using Garmin fixtures and a controllable clock
- [ ] Two possible matches on one day: the closer duration wins; the athlete is asked only if the choice would change a decision
- [ ] Unplanned Activities count toward actual load
- [ ] Missed Sessions are logged at day end and dropped (a Reduction, applied without approval)
- [ ] An Activity under the wrong activity type triggers one message asking for a fix; the coach re-reads it after the next sync
- [ ] Actual intensity is derived for each Activity from its Garmin data (using effort ratings if ticket 02 found them)
