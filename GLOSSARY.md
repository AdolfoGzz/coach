# Coach

A private training coach for one athlete. It plans training with the athlete and confirms or adjusts each day's work using their watch data.

## Language

### Training

**Session**:
A unit of training planned for a specific day, naming the exact Garmin activity type to record it under.
_Avoid_: Workout, training

**Activity**:
A piece of exercise the watch recorded. It matches a Session on the same day with the same activity type, regardless of time of day.
_Avoid_: Workout, session

**Unplanned Activity**:
An Activity that matches no Session. Still counts toward actual load.

**Missed Session**:
A Session with no matching Activity by the end of its day. Logged and dropped, unless it mattered for the Phase.
_Avoid_: Skipped workout

**Intensity**:
A Session's planned effort level: easy, moderate, or hard. Every Session has one, including strength and Problem area Sessions.
_Avoid_: Effort, difficulty

**Actual intensity**:
The effort level the coach reads from an Activity's Garmin data. A two-level gap from the Session's Intensity makes the coach recheck the rest of the week.

**Week proposal**:
The coach's detailed plan for the coming week, sent on the athlete's chosen day for approval.
_Avoid_: Sunday plan, weekly plan

**Activity review**:
The coach's feedback on an Activity once it arrives, compared against its Session when there is one.
_Avoid_: Post-workout review

### Races

**Race**:
An event the athlete has entered into the coach, with a date, a Rank, and a Taper.
_Avoid_: Event, competition

**Rank**:
A race's unique position in priority order. The higher-ranked race always wins a training conflict. A race the athlete is unsure about simply gets a low Rank.
_Avoid_: Priority race, A/B/C race, tentative race, unconfirmed race

**Taper**:
How much a race's preceding days are lightened: full, short, or none.

**Phase**:
A stretch of the Plan with one training focus. Phases are built backward from the rank-1 race; lower-ranked races fit inside them.
_Avoid_: Block, cycle

### Load

**Adds load**:
A change that raises the week's total planned time (Problem area Sessions included), raises any Session's Intensity, or puts two hard Sessions on consecutive days that weren't before. Needs the athlete's approval.
_Avoid_: Increase, harder

**Load-neutral**:
A change that neither adds load nor reduces it, such as swapping one easy Session for another of the same length. Applies right away.

**Reduction**:
A change that lowers time or intensity without adding load anywhere else. Applies right away.

### Body

**Problem area**:
A body part the coach actively strengthens and occasionally asks about.
_Avoid_: Imbalance, weakness, injury area

**Injury**:
A past event that damaged part of the body. It may be the origin of a Problem area.
_Avoid_: Problem, issue

### Athlete context

Information is grouped by how it changes, then by topic.

**Profile**:
What is true about the athlete, and the Coaching principles they've approved, until they say otherwise. Changes rarely, and only with the athlete's approval.
_Avoid_: Settings, preferences (as the umbrella term)

**Usual week**:
The athlete's recurring default week: which days they train, roughly what kind of Session goes on each, wake and training times, and available hours. Part of the Profile.
_Avoid_: Schedule, template, routine

**Plan**:
The training the athlete intends to do: rough Phases through the races, and the current week in detail, built from the Usual week.
_Avoid_: Schedule, program

**Log**:
The add-only record of what happened: daily entries, finished weeks, Plan changes, and major decisions. Never edited.
_Avoid_: History, notes, journal

**Plan change**:
A Log entry for any change to the Plan: what changed, why, who started it, its load class, and whether the athlete approved it.

**Profile change**:
A Log entry for an approved change to the Profile: what changed, why, and who started it.

**Race result**:
A Log entry written after a race: the result, how it felt, and what the athlete would change. Writing it removes the race from the Profile and moves lower races up one Rank.

**Summary**:
A condensed version of an older stretch of the Log, loaded instead of the full detail. The only part of the Log that is regenerated; the entries it condenses are kept.

**Context review**:
A monthly pass, inside a Week proposal, that asks about stale Profile entries, flags where the Profile contradicts the Log, and regenerates Summaries. Changes nothing in the Profile without approval.
_Avoid_: Profile review, cleanup, cleanse

**Coaching principle**:
A training rule the athlete has approved, recorded with its reason or source. Part of the Profile. It guides the coach's judgement; it is not one of the load rules.
_Avoid_: Guideline, protocol, rule (alone)

**Garmin data**:
What the watch recorded, kept apart from the Profile, Plan, and Log.

**One-off change**:
A change to a single week ("can't train Thursday"). Touches only the Plan.
_Avoid_: Exception, override
