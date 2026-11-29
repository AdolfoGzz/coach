# 08: Chat with full context

**What to build:** Chat answers use everything the coach knows: the chat briefing loads coaching rules, Coaching principles, the full Profile, this week's Plan once it exists, the last 3 days of Log and the recent chat. Older Log, Summaries and Garmin data are read on demand. Rules the athlete and coach settle on in chat can be proposed as Coaching principles.

**Blocked by:** 03, 07

**Status:** ready-for-agent

- [ ] The chat briefing matches the spec's table; coaching rules and Coaching principles come first so they are prompt-cached
- [ ] Read tools added for Profile files and the Plan
- [ ] A rule agreed in chat becomes a proposed Profile change to Coaching principles, saved only on approval, with its reason or source
- [ ] Sudden or sharp pain reported in chat: the coach says to stop the Session and get it checked, and doesn't diagnose (verified with a scripted model as a briefing/instructions check, not a quality eval)
- [ ] Replies are always in English
