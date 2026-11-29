# 02: Garmin live checks and fixtures

**What to build:** Answer, against the real Personal API, the open questions the rest of the build depends on, and capture real responses as test fixtures. The answers are written into the spec so later tickets build on facts, not guesses.

**Blocked by:** 01

**Human prerequisite:** Get the Garmin Personal API key and authorise it.

**Status:** ready-for-agent

- [ ] Answers recorded in the spec for: which fields are available (sleep, HRV, resting HR, Body Battery, training readiness, training load, VO2max), whether effort ratings come back, whether strength Activities return set details (exercise, reps, weight), Garmin's list of activity type keys and exercise identifiers, whether workouts can be pushed, observed watch-sync lag
- [ ] Raw captures stay under `private/`; fixtures committed to the repo are scrubbed of anything personal (IDs, locations, names, exact timestamps shifted)
- [ ] A fake Garmin adapter serves the fixtures for tests
- [ ] A hand-run contract check compares the live API's response shapes against the fixtures
- [ ] If set details or effort ratings are missing, the spec notes the effect on the coaching rules
