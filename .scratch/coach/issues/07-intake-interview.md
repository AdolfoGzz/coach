# 07: Intake interview

**What to build:** A one-time interview in chat fills the athlete's Profile: athletic background, past sports and Injuries; Problem areas; goals; Races with Rank and Taper; the Usual week (training days, hours, wake and training times, week-proposal day); equipment and race-specific access; how they like to be coached, including training approaches they trust, methods they follow, how much explanation they want, and what they won't do. The athlete reviews and approves the result.

**Blocked by:** 06

**Status:** ready-for-agent

- [ ] The interview runs as its own job with its own instructions file
- [ ] It produces the eight Profile files; Coaching principles starts empty
- [ ] Every Race has a unique Rank and a Taper (full, short or none)
- [ ] The Profile is saved only through approved Profile changes
- [ ] The interview can be resumed if the athlete stops partway
- [ ] All real athlete data written by this ticket lives under the git-ignored `private/` folder (ADR-0002 pre-deploy exception); `git status` shows nothing new after a local run.
