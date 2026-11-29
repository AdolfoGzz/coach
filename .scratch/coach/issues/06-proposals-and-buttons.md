# 06: Proposals and approval buttons

**What to build:** The model can propose a Profile change, and the athlete approves or rejects it with Telegram buttons. Code applies it only on approval. This is the first slice of ADR-0003: the model proposes, code applies.

**Blocked by:** 05

**Status:** ready-for-agent

- [ ] A propose-Profile-change tool and a write-Log-entry tool exist; the model has no other way to change anything
- [ ] A Profile change proposal sends the athlete a message with Approve and Reject buttons
- [ ] Approve applies the change to the Profile file; Reject leaves it untouched
- [ ] Either way a Profile change entry goes to the Log: what changed, why, who started it, whether approved
- [ ] Pressing a button twice, or on a stale proposal, does nothing harmful
- [ ] Button presses arrive as events through the Coach event interface and are tested with the fake Telegram
