# Idea: Push Sessions to the watch

Not yet grilled. Next step: `/grill-with-docs`, then `/to-spec`.
Depends on: the coach (`.scratch/coach/spec.md`) shipping, and the "can the Personal API push workouts?" live check from its first Garmin ticket.

## What's already decided

- Code pushes Sessions only after they're approved; the model never triggers a push (ADR-0003).
- A single translator turns a Session into a Garmin workout. It is the only code that knows Garmin's workout structure (ADR-0005).
- Sessions already use Garmin's activity type keys and exercise identifiers, so translation is mechanical.

## Open questions

- Does the Personal API accept pushed workouts at all? If not, this idea is dead or needs another route.
- When does a push happen: on Week proposal approval, each morning, or both?
- What happens to a pushed workout when the Plan changes midweek (update, delete, re-push)?
- How do cardio Sessions translate (targets by time, distance, heart rate, pace)?
