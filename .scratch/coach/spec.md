# Spec: Personal AI coach

Status: ready-for-agent
Date: 2026-11-29

Supersedes the 2026-11-04 spec (in git history). Vocabulary follows `GLOSSARY.md`; decisions follow `docs/adr/0001`–`0005`.

## Problem Statement

The athlete trains for a ranked set of Races while working on known Problem areas, with limited equipment and limited time. Their Garmin watch records a lot (sleep, HRV, resting heart rate, Activities, strength sets), but nothing turns that data into a decision about today's Session. Planning each week, reshuffling it when life gets in the way, and remembering why past choices were made all happen in their head. A generic chatbot can't help much because it has no access to their data, forgets everything between conversations, and can't be trusted to respect their rules about when training load may go up.

## Solution

A private coach for one athlete, delivered over Telegram. It reads Garmin data, a readable Profile, the Plan, and the Log, and uses Claude to confirm or adjust each day's Session. It messages first: a morning message every day, a Week proposal on the athlete's chosen day, an Activity review after each Activity, and alerts when something breaks. The athlete can also ask it anything in chat.

Claude never changes anything directly. It reads through read tools and changes things only by proposing them; code classifies each proposal and either applies it right away (Reductions, Load-neutral changes) or sends it to the athlete with Approve and Reject buttons (anything that Adds load, and every Profile change). Everything that happens is kept in an add-only Log, so the coach's memory survives between conversations and the athlete can see how the Plan evolved and why.

The first target is the athlete's rank-1 Race. It should ship as early as possible.

## User Stories

### Morning message

1. As the athlete, I want a message each morning that confirms or adjusts today's Session with a reason, so that I start training knowing it's still the right call.
2. As the athlete, I want the morning message sent as soon as last night's Garmin data arrives, so that I get it before I train.
3. As the athlete, I want the morning message sent anyway at a cutoff shortly before my usual training time, saying what data is missing, so that a slow watch sync never leaves me without guidance.
4. As the athlete, I want the cutoff derived from the wake and training times in my Usual week, so that I don't have to configure it separately.
5. As the athlete, I want the morning message to compare last night's sleep, HRV, resting heart rate and Body Battery against my own 14-day baseline, so that adjustments reflect my normal, not a population average.
6. As the athlete, I want the morning message to take into account the last few days of Activities and their actual intensity, so that a harder-than-planned day changes what comes next.
7. As the athlete, I want any adjustment in the morning message to follow the same load rules as any other change, so that the coach can ease today by itself but must ask before making it harder.
8. As the athlete, I want the morning message to offer to fit in a Missed Session that mattered for the Phase, so that a key Session like the week's long run isn't silently lost.
9. As the athlete, I want the morning message to be short and focused on today, so that I actually read it.

### Chat

10. As the athlete, I want to ask the coach anything in chat and get an answer that uses my data, Profile, Plan and Log, so that answers are about me and not generic.
11. As the athlete, I want the coach to look up older Garmin data, older Log entries and Summaries when a question needs them, so that old context is reachable without being loaded every time.
12. As the athlete, I want to report a One-off change like "can't train Thursday" and have the coach reshuffle the rest of the week, so that I don't have to redo the week myself.
13. As the athlete, I want the coach to treat a change as a One-off change unless I say "always", "anymore" or similar, and to ask when it's unclear, so that a single busy week doesn't rewrite my Usual week.
14. As the athlete, I want a change to my Usual week to be proposed as a Profile change for my approval, so that my recurring defaults only change when I mean them to.
15. As the athlete, I want the coach to stop a Session and tell me to get checked if I report sudden or sharp pain, without diagnosing, so that it never makes an injury worse or plays doctor.
16. As the athlete, I want the coach to answer in English, always, so that the language is consistent.
17. As the athlete, I want the bot to ignore every chat except mine, so that nobody else can read or change my data.
18. As the athlete, I want every chat message, both mine and the coach's, kept in the Log from the first day chat exists, so that no history is lost.

### Approvals and changes

19. As the athlete, I want Reductions and Load-neutral changes to apply right away and be logged, so that easing off never waits on me.
20. As the athlete, I want any change that Adds load to come to me with Approve and Reject buttons before it applies, so that training never gets harder without my say.
21. As the athlete, I want "Adds load" decided by code from the structured Plan, not by the model, so that the rule holds even when the model is wrong.
22. As the athlete, I want moving two hard Sessions onto consecutive days to count as Adds load, so that reshuffles can't stack hard days without my approval.
23. As the athlete, I want Problem area Sessions counted in the week's total planned time, so that strength work can't quietly push my load up.
24. As the athlete, I want every change to the Plan written to the Log as a Plan change with before and after, reason, who started it, load class and whether I approved it, so that I can see how my training evolved.
25. As the athlete, I want every approved Profile change written to the Log as a Profile change, so that my picture of myself has a history too.
26. As the athlete, I want a rejected proposal to leave the Plan or Profile untouched and be logged as rejected, so that the coach learns what I said no to.
27. As the athlete, I want the coach to propose Profile changes in chat and save them only after I approve, so that a wrong assumption never becomes permanent.

### Week proposal

28. As the athlete, I want the coach to propose next week in detail on my chosen day (Sunday by default, set in my Usual week), so that I approve the week before it starts.
29. As the athlete, I want the Week proposal built from my Usual week, the current Phase, my Races and how last week actually went, so that each week follows on from the last.
30. As the athlete, I want to reply to a Week proposal with changes or approval, so that the final week is one I've agreed to.
31. As the athlete, I want the Plan to keep rough Phases through my Races but detail only one week at a time, so that the plan stays flexible.
32. As the athlete, I want Phases built backward from my rank-1 Race, with lower-ranked Races fitted inside them, so that the most important Race always wins a conflict.
33. As the athlete, I want each Race's Taper (full, short or none) applied in the days before it, so that each Race gets the lightening I agreed to.
34. As the athlete, I want the Week proposal to include at most one optional line asking how a Problem area feels, so that I'm not quizzed every week.
35. As the athlete, I want the coach to check a Race's Rank with me before its Taper or build starts changing the Plan, so that a Race I've lost interest in doesn't reshape my training.
36. As the athlete, I want substitutes planned for missing race-specific equipment, plus a few Sessions on real equipment before the Race, so that I'm ready despite limited equipment.
37. As the athlete, I want each Session in the Week proposal to name the exact Garmin activity type to record it under and, for strength work, each exercise with sets, reps and weight in Garmin's own names, so that what I record lines up with what was planned.
38. As the athlete, I want Sessions shown to me as friendly text in Telegram, so that I never have to read the stored format.

### Context review

39. As the athlete, I want a monthly Context review inside the first Week proposal of the month, so that my Profile doesn't drift out of date.
40. As the athlete, I want the Context review to ask only about Profile entries that look stale, so that it's short.
41. As the athlete, I want the Context review to flag where my Profile contradicts the Log (for example, my Usual week says Tuesday but I've trained Wednesday four weeks running) and propose a Profile change, so that the Profile follows reality with my approval.
42. As the athlete, I want the Context review to regenerate Summaries of older Log periods, so that what the coach loads each day stays small and current.
43. As the athlete, I want nothing in the Profile to change if I ignore the Context review, so that silence never counts as approval.

### Coaching principles

44. As the athlete, I want a rule we settle on in chat (for example "keep the long run easy for 3 days after a bad HRV night") proposed as a Coaching principle and saved only after I approve it, so that the coach's judgement grows in a direction I agree with.
45. As the athlete, I want the monthly Context review to propose a new Coaching principle when the Log shows a pattern, so that lessons from my own training aren't lost.
46. As the athlete, I want every job to follow my Coaching principles, each with its reason or source, so that the coach is consistent and I can see why it decides what it does.
47. As the athlete, I want the coach to start with no Coaching principles, relying on the model's own knowledge plus my intake answers, so that it can launch without me writing sports science up front.

### Activities

48. As the athlete, I want each Activity matched to the Session on the same day with the same Garmin activity type, regardless of time of day, so that split Sessions (like a separate strength Session) are tracked correctly.
49. As the athlete, I want the coach to pick the closer fit by duration when two Sessions on one day could match, and ask me only if the choice would change a decision, so that matching rarely needs me.
50. As the athlete, I want an Activity with no matching Session counted as an Unplanned Activity toward actual load, so that extra training isn't ignored.
51. As the athlete, I want a Session with no matching Activity by the end of its day logged as a Missed Session and dropped, so that I'm not nagged about every skipped day.
52. As the athlete, I want the coach to ask me to fix an Activity only when it can't be matched to any Session (for example, recorded under the wrong activity type), so that questions stay rare.
53. As the athlete, I want a two-level gap between an Activity's actual intensity and its Session's Intensity to make the coach recheck the rest of the week, so that an easy day that turned hard doesn't stack with tomorrow's hard Session.
54. As the athlete, I want a one-level gap simply noted, so that small differences don't cause churn.

### Activity review (right after the first version)

55. As the athlete, I want feedback on each Activity soon after the watch syncs, compared against its Session when there is one, so that I learn from each Session while it's fresh.
56. As the athlete, I want new Activities detected by a plain check every 5–15 minutes that calls Claude only when one appears, so that reviews cost almost nothing on quiet days.

### Races

57. As the athlete, I want every Race to have a unique Rank, so that conflicts always have a clear winner.
58. As the athlete, I want a Race I'm unsure about entered with a low Rank, so that I don't need a separate "tentative" state.
59. As the athlete, I want the coach to ask how a Race went the day after, read its Activity, and write a Race result to the Log, so that results and lessons are kept.
60. As the athlete, I want a finished Race removed from the Profile and the Races below it moved up one Rank, so that the Plan refocuses on what's next.
61. As the athlete, I want new Phases proposed for my approval when a new Race becomes rank 1, so that the next build is one I've agreed to.

### Intake

62. As the athlete, I want a one-time intake interview in chat that fills my Profile, so that the coach starts with real context.
63. As the athlete, I want the intake to collect my athletic background, past sports and Injuries; Problem areas; goals; Races with Rank and Taper; my Usual week (training days, hours, wake and training times, week-proposal day); equipment and access to race-specific equipment; and how I like to be coached, so that nothing the coach relies on is missing.
64. As the athlete, I want the intake to ask which training approaches I like or trust (for example mostly easy volume or more threshold work), which coaches, books or methods I already follow, how much explanation I want behind each decision, and anything I won't do, so that the coach trains me the way I believe in.
65. As the athlete, I want to review and approve the Profile the intake produces, so that it starts out correct.

### Garmin data

66. As the athlete, I want my existing Garmin history backfilled, so that the coach has a baseline from day one.
67. As the athlete, I want a one-time Garmin export used for the backfill if the Personal API can't reach far enough back, so that history isn't limited by the API.
68. As the athlete, I want every Garmin response kept in full, so that fields the coach doesn't use yet are never lost.
69. As the athlete, I want only Garmin's official Personal API used, so that I stay within Garmin's terms.

### Failure alerts

70. As the athlete, I want a Telegram alert when Garmin access fails, so that I know the morning message is running blind.
71. As the athlete, I want a Telegram alert when API credits run out or Claude calls fail, sent without depending on Claude, so that I hear about it even when Claude is the problem.
72. As the athlete, I want a Telegram alert when no watch sync has arrived for too long, so that I know to sync my watch.
73. As the athlete, I want an alert when the coach process itself is down, so that a crash doesn't go unnoticed.
74. As the athlete, I want a reminder before the Garmin key expires, sent once rather than every check, so that I can renew it in time.

### Privacy and operations

75. As the athlete, I want all my data kept only on the server and in one private, encrypted, versioned S3 bucket, never in the public repo or any git host, so that my health data stays private.
76. As the athlete, I want one script that deletes all my data, including every S3 object version and the instance volume, so that "delete everything" really means everything.
77. As the athlete, I want the server to have no inbound ports and be reached only through SSM Session Manager, so that it presents nothing to attack.
78. As the athlete, I want keys and tokens kept out of the repo, so that publishing the code never leaks access.
79. As the athlete, I want the coach to run on API credits and not on a subscription login, so that it doesn't share limits with my own Claude use.
80. As the athlete, I want to see what the coach costs per month, so that the model choice can be revisited once real costs are known.

## Implementation Decisions

### Platform

- Python, managed with `uv`.
- One always-on process under systemd with auto-restart: Telegram long polling, the scheduler (morning message, Week proposal, activity checks) and the change gate share one process so the poller and the sender share state.
- A separate tiny watchdog, run by a systemd timer, sends the alerts that must work when the main process or Claude fails. It reads state the main process writes (heartbeat, last Claude error, last watch sync, Garmin key expiry) and talks to Telegram directly, never to Claude.
- AWS EC2, a small Graviton (t4g) instance, no inbound ports, access through SSM Session Manager. Its IAM role grants access to the one S3 bucket.
- Telegram bot with long polling, so no public endpoint is needed. The bot responds only to the athlete's chat ID.
- Claude through the API, using Sonnet (`claude-sonnet-5-5`), paid from the Max plan's API credits. Summary generation may use Haiku (`claude-haiku-5-5`). Never `claude -p` or a subscription login.
- Garmin through the official Personal API and its official Python client only.

### Storage (ADR-0001, ADR-0002)

- **Profile**: eight markdown files: athlete background; body (Injuries and Problem areas); Races (Rank, Taper); non-race goals; Usual week; equipment; coaching preferences (including training approaches the athlete trusts, methods they follow, how much explanation they want, and what they won't do); Coaching principles. Rewritten in place, only after approval.
- **Coaching principles** start empty at launch. A principle is added only as an approved Profile change, proposed from chat or from the Context review, and records its reason or source. Principles guide the model's judgement only; the change gate enforces nothing but the load classes, and a principle becomes a code-enforced rule only through a spec change and a ticket.
- **Plan**: YAML (ADR-0005). Rough Phases through the Races plus the current week's Sessions in detail.
- **Log**: add-only. One file per day (morning decision and reasons, Activity reviews, anything the athlete reported, the chat), one file per finished week (Plan next to what was done), Plan changes, Profile changes, Race results and major decisions. Summaries are the only regenerated part; the entries they condense are never deleted.
- **Garmin data**: one SQLite file. Each row holds Garmin's raw JSON next to a few indexed columns (type, date, activity ID).
- All of it lives on the instance and is mirrored to one S3 bucket: versioning on, SSE-S3 encryption, public access blocked, reachable only through the instance role. Files upload after every change; the SQLite file uploads nightly. S3 versioning is the backup and the history of past file versions; there is no git history of athlete files.
- A delete-everything script removes every object version in the bucket and the instance volume.

### Session shape (ADR-0005)

- A Session has: date, Garmin activity type key, Intensity (easy, moderate, hard), duration in minutes, optional Problem area it serves, reason, and for strength work a list of exercises (Garmin exercise identifier, sets, reps, weight).
- Values use Garmin's identifiers so Activity matching is an exact comparison. A translator at the Garmin boundary is the only code that will know Garmin's workout structure, when pushing workouts is added.
- Telegram always shows Sessions rendered as friendly text.

### Coach core and its modules

- **Coach (event interface)**: the single entry point. It accepts four kinds of event: a chat message from the athlete, an Approve/Reject button press, a scheduler tick at a given time, and new Garmin data. It produces outgoing Telegram messages and changes to the stores. Everything below sits behind it.
- **Jobs**: morning message, chat reply, Week proposal (with the monthly Context review inside the first one of the month), Activity review, Race result follow-up, intake interview. Code knows which job is running; each job has its own instructions file and its own briefing.
- **Briefings** (starting point, to be tuned once real costs and quality are visible). Coaching rules and Coaching principles come first in every job, in that order, so they are prompt-cached; they are part of every briefing below even where not listed.

  | Job | Briefing (loaded up front) | Typical on-demand reads |
  |---|---|---|
  | Morning message | Coaching rules; today's and tomorrow's Sessions; last night's sleep, HRV, resting HR and Body Battery against the 14-day baseline; last 3 days of Activities with actual intensity; last 3 days of Log; Problem areas | Older Garmin trends |
  | Chat reply | Coaching rules; full Profile; this week's Plan; last 3 days of Log; recent chat | Garmin data, older Log, Summaries |
  | Activity review | Coaching rules; the matched Session; the Activity's full Garmin detail; Problem areas | The last similar Activity |
  | Week proposal | Coaching rules; full Profile; Phases; last week's Sessions against its Activities; 4-week Garmin load trend; latest Summary | Specific older weeks |
  | Context review | Profile (including Coaching principles); last month's Log; existing Summaries | Older Log periods |

- **Claude runner (ADR-0004)**: the Anthropic Python SDK's Tool Runner, with every tool hand-written. No Agent SDK, no Managed Agents, no API Skills, no subagents. If the beta Tool Runner becomes a problem, a hand-written loop over the same tools replaces it.
- **Read tools**: query Garmin data by type and date range; read the Log by date range; read a Summary by period; read Profile files and the Plan.
- **Proposal tools (ADR-0003)**: propose a Plan change; propose a Profile change; write a Log entry. These are the only way the model changes anything.
- **Change gate**: classifies each proposed Plan change from the structured Plan as Adds load, Load-neutral or Reduction, using the glossary definitions (Adds load = week's total planned time goes up, any Session's Intensity goes up, or two hard Sessions newly land on consecutive days; Problem area Sessions count toward time). Reductions and Load-neutral changes apply immediately. Adds load changes and every Profile change go to the athlete with Approve/Reject buttons and wait. Every outcome writes a Plan change or Profile change entry. Race removal after a Race result is a fact, not a judgement, and applies without approval; it moves lower Races up one Rank.
- **Activity matcher**: same day and same activity type, time of day ignored; ties broken by closer duration; unmatched Activities become Unplanned Activities; Sessions unmatched at day end become Missed Sessions. A two-level gap between actual intensity and Intensity triggers a recheck of the rest of the week, whose result is a Reduction.
- **Garmin adapter**: fetch, backfill, and a plain activity check every 5–15 minutes that calls Claude only when a new Activity appears. Writes to the Garmin store and records the last sync time for the watchdog.
- **Telegram adapter**: long polling, chat-ID allowlist, inline Approve/Reject buttons, Session rendering.
- **Scheduler**: morning cutoff from the Usual week; Week proposal on the Usual week's chosen day; first-of-month Context review; Race follow-up the day after a Race.
- **Run records**: each Claude call records job, tokens and cost, so monthly cost is visible and the model choice can be revisited.

### Coaching rules (in the instructions every job loads)

- Authority: the coach can reduce load by itself; increases need approval (enforced by the change gate, not just stated).
- Races: the higher Rank wins any conflict; Phases are built backward from rank 1; each Race gets its Taper.
- Problem areas: include strengthening work and adjust it by feel; no tests or measurements.
- Sharp pain: if the athlete reports sudden or sharp pain, that Session stops and the coach tells them to get it checked. It doesn't diagnose.
- Questions to the athlete: only when really necessary. Use Garmin's effort rating where available. The one standing exception: ask for a fix when an Activity can't be matched to any Session.
- Equipment gaps: use substitutes, and schedule a few Sessions on real equipment before the Race.
- Language: always English.

### Delivery order

The coach runs locally until chat works, then moves to AWS. Before deploy, all real athlete data lives only under the git-ignored `private/` folder (ADR-0002's pre-deploy exception). The tickets in `issues/` hold the exact order and blocking edges.

1. Walking skeleton: a local bot that answers only the athlete's chat and logs every message.
2. Read Garmin data and store it, including the backfill.
3. Claude runner, proposals with approval buttons, the intake interview, then chat with full context.
4. Deploy to AWS: infrastructure, systemd with the S3 mirror (moving local data and deleting the local copy), the delete-everything script, the watchdog and its alerts.
5. Plan, Week proposal, change gate and One-off changes (can run alongside step 4).
6. Activity matching, then the morning message (needs the always-on deploy).
7. Race lifecycle, Summaries and the Context review.
8. Right after the first version: the Activity review.

## Testing Decisions

- **What makes a good test**: it exercises external behaviour (an event goes in; Telegram messages and store changes come out) and never asserts on internals, so refactoring doesn't break it.
- **Main seam: the Coach event interface.** Tests set up a state, send one event, and assert on outgoing messages and on the Profile, Plan, Log and Garmin data afterwards. Four adapters are faked at the boundary:
  - Garmin: serves recorded real responses (fixtures).
  - Claude: a scripted fake model that returns chosen tool calls. Tests check what code does with any proposal; this is how ADR-0003's promise is verified.
  - Telegram: records what was sent, and can inject messages and button presses.
  - Clock: controllable, for cutoffs, week-proposal day and day-end.
  - Storage is real: a temporary directory and a real SQLite file. S3 upload sits behind one small adapter.
- **Load classification** is tested through the main seam, as a table of before/after Plans with the expected class, one line per case.
- **Garmin fixtures**: the first Garmin ticket captures real responses (sleep, HRV, Activities, strength sets), scrubbed of anything personal because the repo is public. A contract check, run by hand, compares the live API's shapes against the fixtures.
- **Watchdog seam**: given state on disk (heartbeat age, last Claude error, last watch sync, Garmin key expiry), it sends the right alert, without Claude, and sends the key-expiry reminder once.
- **Live checks** for "Verify during the build" items are acceptance criteria on the first Garmin and Telegram tickets, with the answers recorded in this spec. They are not part of the automated suite.
- **Not tested automatically in the first version**: the quality of the model's coaching judgement. The 4-week success checks cover that. Evals (saved scenarios run against real Claude) are added later, when prompts or the model change.
- **Prior art**: none; the repo has no code yet. The first ticket sets the pattern.

## Out of Scope

- Other users, accounts or a sign-up flow.
- MCP or chatting through the Claude app. Garmin and athlete-context code stays separate from Telegram code so MCP can be added later.
- WhatsApp.
- Pushing workouts to the watch in this version. It is a later feature (`.scratch/push-workouts/idea.md`): code would push approved Sessions through the translator (ADR-0005), never the model.
- Unofficial Garmin libraries.
- Medical diagnosis.
- Evals of coaching quality.
- Live web search or fetch for the coach (ADR-0004): web pages can carry hidden instructions, vary in quality, and queries could leak health details.
- A sports-science library. It is a later feature (`.scratch/sports-science-library/idea.md`).
- An improvement or monitoring agent that suggests features. It is a separate effort with its own design (`.scratch/improvement-loop/idea.md`); the run records and the Log are what it would read.

## Further Notes

### Success checks

Review after 4 weeks of use:

- The athlete reads the morning message on most days. (Telegram doesn't tell bots whether a message was read; replies and button presses are the available signal.)
- The athlete can point to a few times it changed a Session for a good reason.

If these fail, change or drop the coach instead of adding features.

### Billing

- Max includes $100 a month in API credits, claimable after 7 days on the plan, not rolled over. Requests stop when they run out, which the watchdog alerts on.
- The earlier estimate was $1.50–$12 a month for Sonnet (about $19 worst case) before Activity reviews. Current Sonnet pricing ($2/$10 per million tokens) is lower than that estimate assumed. Revisit once run records show real costs.

### Privacy

The athlete has accepted storing health data on a rented server and sending it to Anthropic's API under the protections above. Telegram bot chats aren't end-to-end encrypted, so coaching messages are visible to Telegram's systems; the athlete has accepted this.

### Accepted risk: Garmin key terms

The athlete considers the Personal API key suitable for this project because it's meant for hobbyist use, and has accepted the risk. A commenter quotes a ban on AI use, but it wasn't in the agreements checked, and §15.10 of the March 2026 agreement allows AI processing with a transparency statement and consent. If Garmin's terms turn out to prohibit sending data to an outside AI service, this design would need to change.

### Verify during the build

Nothing has been tested live; these come from documentation and community sources as of 2026-11-04.

- How far back the Personal API reaches. If limited, use a one-time Garmin export for the backfill.
- Whether the API includes Garmin's effort ratings. If not, effort must come from the athlete, which affects the "only ask when necessary" rule.
- Which fields are really available. Community reports say training readiness, training load and VO2max are missing; one source lists VO2max under profile settings.
- Whether strength Activities return set details (exercise, reps, weight).
- Garmin's exact list of activity type keys and exercise identifiers.
- Whether the Personal API can push workouts to the watch.
- How long watch sync takes, and what polling rate is safe. Garmin publishes no rate limit.
- That a Telegram bot can message first once the athlete has messaged it. **Confirmed 2026-11-30**: `coach-send` delivered a message to the athlete's chat with no incoming message pending (ticket 01).


### Sources

- [Garmin Personal API FAQ](https://developer.garmin.com/gc-developer-program/personal/personal-faq/)
- [Garmin Developer Program overview](https://developer.garmin.com/gc-developer-program/overview/)
- [Garmin Developer Program agreement, March 2026](https://www8.garmin.com/en-US/GARMINCONNECTDEVELOPERPROGRAMAGREEMENT/GARMINCONNECTDEVELOPERPROGRAMAGREEMENT_EN.pdf)
- [Official Garmin Personal API Python client](https://github.com/garmin/connect-personal-api-python)
- [Telegram Bot API](https://core.telegram.org/bots/api)
- [API credits for subscribers](https://platform.claude.com/docs/en/about-claude/api-credits-for-subscribers)
- [Claude pricing](https://platform.claude.com/docs/en/about-claude/pricing)
