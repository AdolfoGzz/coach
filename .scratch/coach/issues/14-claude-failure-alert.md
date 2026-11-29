# 14: Claude-failure alert

**What to build:** The watchdog alerts when API credits run out or Claude calls keep failing, without depending on Claude.

**Blocked by:** 05, 12

**Status:** ready-for-agent

- [ ] Alert when the recorded last Claude error is an out-of-credits error
- [ ] Alert when Claude calls have failed repeatedly
- [ ] Never uses Claude to send or word the alert
- [ ] Tested at the watchdog seam
