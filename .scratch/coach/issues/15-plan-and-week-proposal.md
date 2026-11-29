# 15: Plan and the first Week proposal

**What to build:** On the athlete's chosen day, the coach proposes next week in detail. The Plan holds rough Phases built backward from the rank-1 Race, with lower Races fitted inside and each Race's Taper applied, plus the current week's Sessions. The athlete sees friendly text and approves or replies with changes.

**Blocked by:** 07

**Status:** ready-for-agent

- [ ] The Plan is stored as YAML Sessions with our own shape and Garmin's vocabulary (ADR-0005): date, activity type key, Intensity, duration, optional Problem area, reason, and exercises with sets, reps and weight
- [ ] The Week proposal job has its own instructions and the briefing from the spec's table
- [ ] Sessions render as friendly text in Telegram; the athlete never sees YAML
- [ ] The proposal is sent on the Usual week's chosen day (Sunday by default), driven by a scheduler tick
- [ ] The week applies only on approval; replies with changes produce a revised proposal
- [ ] At most one optional line asks how a Problem area feels
- [ ] Substitutes are planned for missing race-specific equipment, with a few Sessions on real equipment before the Race
- [ ] Applying the week writes a Plan change entry to the Log; the finished week is filed next to what was done
