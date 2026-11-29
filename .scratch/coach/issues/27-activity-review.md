# 27: Activity review

**What to build:** Right after the first version: a plain check every 5–15 minutes spots new Activities without using Claude, and only then asks Claude for feedback on the Activity compared against its Session.

**Blocked by:** 19

**Status:** ready-for-agent

- [ ] The activity check uses no Claude tokens when nothing is new
- [ ] Each new Activity gets one review, compared against its matched Session when there is one
- [ ] The review briefing matches the spec's table
- [ ] Reviews and their costs appear in the Log and run records
