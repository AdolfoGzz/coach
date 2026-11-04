# Spec: Personal AI coach

Status: needs-triage
Date: 2026-11-04

## Summary

A private coach for one athlete, delivered over Telegram. It combines Garmin data, a readable athlete profile, and Claude to confirm or adjust each day's training. It messages first instead of waiting to be asked.

The first target is the athlete's priority race. It should ship as early as possible.

## Athlete context

This repo is public, so it holds no personal athlete details. Race names and dates, injury details, equipment, and training data live only in the private profile files (see "Context and history").

The coach assumes the athlete has:

- One priority race, which wins any training conflict.
- Possibly a tentative second race, with a decision date set in `goals.md`.
- Known injury or imbalance areas, recorded in `injuries.md`.
- Limited equipment, recorded in `preferences.md`.
- Existing training history on Garmin.

## Goals

- Give a useful, data-informed training decision every morning.
- Build and maintain the training plan with the athlete, one week at a time.
- Work on known injury and imbalance areas while preparing for the priority race.
- Keep all context and history separate, readable, and available to the coach.

## Success checks

Review after 4 weeks of use:

- The athlete reads the morning message on most days.
- The athlete can point to a few times it changed a session for a good reason.

If these fail, change or drop the coach instead of adding features.

## Non-goals

- Other users, accounts, or a sign-up flow.
- MCP or chatting through the Claude app. Keep the Garmin and profile code separate from the Telegram code so MCP can be added later.
- WhatsApp.
- Pushing workouts to the watch. Sessions are sent as text.
- Unofficial Garmin libraries.
- Medical diagnosis.

## Behavior

### Morning message

- Send once overnight data arrives, or at a cutoff shortly before the usual training time.
- If data is missing at the cutoff, send anyway and say what's missing.
- Confirm or adjust today's session and give the reason.

### Questions

The athlete can ask the coach anything in chat. It answers using their data, profile, plan, and history.

### Sunday plan

- Keep rough phases through the priority race in the plan, and detail only one week at a time.
- Each Sunday, propose the next week. The athlete replies with changes or approval.
- Include at most one optional line asking how a known problem area feels.

### Midweek changes

The athlete reports a change in chat, such as "can't train Thursday", and the coach reshuffles the rest of the week.

- Reductions and load-neutral swaps apply right away.
- Anything that adds load needs approval first.

### Post-workout review

Comes immediately after the first version. A plain script checks for new activities every 5-15 minutes, which uses no Claude tokens, and calls Claude only when a new one appears. Reviews can only arrive after the watch syncs.

### Failure alerts

Send a Telegram alert when:

- Garmin access fails.
- API credits run out, or Claude calls otherwise fail. This alert must not depend on Claude.
- No watch sync has arrived.

Also send a reminder before the Garmin key expires.

## Coaching rules

- **Authority:** the coach can reduce load by itself. Increases need approval.
- **Second race:** if one is tentative, train for what both races need, with the priority race winning any conflict until the decision date.
- **Problem areas:** include strengthening work and adjust it by feel. No tests or measurements.
- **Sharp pain:** if the athlete reports sudden or sharp pain, that session stops and the coach tells them to get it checked. It doesn't diagnose.
- **Questions to the athlete:** only when really necessary. Use Garmin's effort rating where available. For strength sessions, ask for a one-line note only if Garmin doesn't capture enough and it really matters.
- **Equipment gaps:** use substitutes for missing race-specific equipment, and schedule a few sessions on real equipment before the race.
- **Language:** always English.

## Context and history

All context is in plain, readable files, separated by purpose.

| Path | Contents | Who changes it |
|---|---|---|
| `athlete.md` | Athletic background, past sports | Athlete approves changes |
| `injuries.md` | Injury history and known problem areas | Athlete approves changes |
| `goals.md` | Races, dates, short and long-term goals | Athlete approves changes |
| `preferences.md` | Schedule, equipment, coaching preferences | Athlete approves changes |
| `plan.md` | Rough phases and the current week | Athlete approves the Sunday plan; the coach applies load-neutral or lighter changes |
| `notes/` | Daily coach notes, one file per day | Coach saves automatically |
| `history/` | See below | Added to automatically, never rewritten |

`history/` holds:

- The full chat log.
- Each past weekly plan, alongside what was actually done.
- Race results and major decisions, with the reasons behind them.

The coach loads recent history and short summaries of older periods, then looks up details when needed. This keeps old context available without sending all of it with every message.

The coach proposes profile changes in chat, and they're saved only after approval. This keeps a wrong assumption from quietly becoming permanent.

Garmin data is kept in its own separate store, not mixed into these files.

### Intake interview

A one-time interview fills the profile. It must collect:

- Athletic background, past sports, and past injuries.
- Short and long-term goals.
- Race details and goals.
- Training days and hours per week.
- Usual wake and training times, which set the morning cutoff.
- Available equipment, and access to race-specific equipment.
- The current routine and how the athlete likes to be coached.

## Architecture

| Layer | Decision |
|---|---|
| Channel | Telegram bot, using long polling so no public endpoint is needed |
| Hosting | Small, locked-down, always-on cloud server |
| Garmin | Official Personal API key only |
| Claude | Sonnet through the Claude API, paid from the API credits included with the Max plan |
| Scheduling | Always-on process for the morning message, Sunday plan, and activity checks |

### Billing

- Max includes $100 a month in API credits. They can be claimed after 7 days on the plan and don't roll over. Requests stop when they run out.
- Don't power the bot with `claude -p` or a subscription login. Anthropic's documents are unclear on this use, and it would share limits with the athlete's own Claude use.
- Estimated Sonnet cost is $1.50-$12 a month, and about $19 in the worst modeled case, before post-workout reviews. This fits within the credits. Revisit the model once real costs are known.

### Privacy and security

The athlete has accepted storing health data on a rented server and sending it to Anthropic's API, with these protections:

- The server is locked down and holds only this athlete's data.
- There is a way to delete all of it.
- The bot responds only to the athlete's own Telegram chat.
- Keys and tokens never go in the repo.
- Profile files, `notes/`, `history/`, and Garmin data never go in this public repo. They live on the server or in a separate private location.

Messages also pass through Telegram. Telegram bot chats aren't end-to-end encrypted, so coaching messages containing health details are visible to Telegram's systems. The athlete has accepted this and chosen to stay on Telegram.

## Delivery order

1. Set up the server, Telegram bot, and failure alerts.
2. Read Garmin data and store it separately, including a backfill of existing history.
3. Run the intake interview and create the profile files.
4. Add chat answers, then the morning message.
5. Add the Sunday plan and midweek changes.
6. Add history summaries and loading. Chat logging starts with step 4 so no history is lost.
7. Right after the first version: add the post-workout review.

## Open items

### Accepted risks

- **Garmin key terms:** the athlete considers the key suitable for this project because it's meant for hobbyist use, and has accepted the risk. A commenter quotes a ban on AI use, but it wasn't in the agreements checked, and §15.10 of the March 2026 agreement allows AI processing with a transparency statement and consent. If Garmin's terms turn out to prohibit sending data to an outside AI service, this design would need to change.

### Verify during the build

- How much history the Personal API can reach. If it's limited, use a one-time Garmin export for the backfill.
- Whether the API includes Garmin's effort ratings. If not, effort must come from the athlete, which affects the "only ask when necessary" rule.
- Which fields are really available. Community reports say training readiness, training load, and VO2max are missing, and one source lists VO2max under profile settings.
- How long watch sync takes, and what polling rate is safe. Garmin publishes no rate limit.
- That a Telegram bot can message first once the athlete has messaged it. The docs read so far show no service window, but the full API reference wasn't read.

Nothing has been tested live. These findings come from documentation and community sources, as of 2026-11-04.

### Not yet decided

- Programming language and framework. The official Garmin client is in Python, which makes Python the natural starting point.
- Cloud provider.
- Format of the Garmin data store.
- Where profile and history files are backed up.

## Sources

- [Garmin Personal API FAQ](https://developer.garmin.com/gc-developer-program/personal/personal-faq/)
- [Garmin Developer Program overview](https://developer.garmin.com/gc-developer-program/overview/)
- [Garmin Developer Program agreement, March 2026](https://www8.garmin.com/en-US/GARMINCONNECTDEVELOPERPROGRAMAGREEMENT/GARMINCONNECTDEVELOPERPROGRAMAGREEMENT_EN.pdf)
- [Official Garmin Personal API Python client](https://github.com/garmin/connect-personal-api-python)
- [Telegram Bot API](https://core.telegram.org/bots/api)
- [API credits for subscribers](https://platform.claude.com/docs/en/about-claude/api-credits-for-subscribers)
- [Claude pricing](https://platform.claude.com/docs/en/about-claude/pricing)
