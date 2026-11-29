# Sessions use our own shape with Garmin's vocabulary

The Plan stores Sessions as YAML in a shape built for coaching: date, Intensity, duration, the Problem area served, the reason, and exercises with sets, reps and weight. The values inside are Garmin's own identifiers (activity type keys, and Garmin's category-plus-name for strength exercises), so matching an Activity to a Session is an exact comparison. A single translator at the Garmin boundary turns a Session into a Garmin workout when pushing to the watch is added; it is the only code that knows Garmin's workout structure.

## Considered Options

- Copy Garmin's workout format: it is a watch-executable list of steps and repeat groups with no place for Intensity, Problem areas or reasons, and it would tie the Plan to a format Garmin controls.
- Our own vocabulary (free-text exercise names): readable, but matching Activities and pushing workouts would need fuzzy guessing.
