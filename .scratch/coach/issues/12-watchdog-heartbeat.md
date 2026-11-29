# 12: Watchdog: heartbeat alert

**What to build:** A tiny separate process on a systemd timer tells the athlete on Telegram when the coach is down, even if the main process has crashed.

**Blocked by:** 10

**Status:** ready-for-agent

- [ ] Runs independently of the main process and never calls Claude
- [ ] Sends a "coach is down" alert when the heartbeat is older than a set limit
- [ ] Doesn't repeat the same alert on every tick; sends a recovery note when the heartbeat returns
- [ ] Tested at the watchdog seam: given state on disk, the right alert is sent
