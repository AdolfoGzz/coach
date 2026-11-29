# Idea: Improvement loop

Not yet grilled. Next step: `/grill-with-docs`, then `/to-spec`.
Depends on: the coach shipping and about 4 weeks of real Log and run-record data. If the coach's success checks fail, fix or drop the coach first.

## Sketch

A separate system that watches how the coach behaves and suggests changes. It never changes the coach.

- **Reads (read-only):** the coach's run records (job, tokens, cost) and the Log. Signals: rejected proposals, morning messages with no reply, questions the coach couldn't answer, alerts fired, cost per job, One-off changes that keep repeating.
- **Produces:** a periodic digest of suggestions: features, changes to a job's instructions, model choice per job.
- **Separation:** its own process and schedule, its own instructions and Claude calls, its own read-only IAM role on the bucket, no access to the coach's proposal tools.

## Open questions

- Where do suggestions land? Issues in this public repo would feed `/triage` but must carry no health details; keeping them in AWS keeps them private but outside the tracker.
- How often does it run, and on which model?
- How is the athlete told: Telegram digest, a file, or a separate bot?
- Does it read Garmin data, or only the Log and run records?
