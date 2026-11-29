# 21: Morning message

**What to build:** Every morning the athlete gets a short message that confirms or adjusts today's Session with a reason. It goes out when last night's data arrives, or at a cutoff before the usual training time, saying what's missing.

**Blocked by:** 10, 15, 19

**Status:** ready-for-agent

- [ ] Sent when overnight Garmin data arrives, or at the cutoff derived from the Usual week's wake and training times, whichever is first
- [ ] At the cutoff with missing data, it still sends and names what's missing
- [ ] The briefing matches the spec's table: today's and tomorrow's Sessions, last night's sleep, HRV, resting HR and Body Battery against the 14-day baseline, the last 3 days of Activities with actual intensity, the last 3 days of Log, Problem areas
- [ ] Any adjustment goes through the change gate
- [ ] Exactly one morning message per day, tested with the controllable clock
- [ ] The decision and its reasons are written to the day's Log
