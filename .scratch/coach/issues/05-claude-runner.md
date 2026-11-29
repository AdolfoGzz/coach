# 05: Claude runner with a first chat reply

**What to build:** The athlete's chat messages get answered by Claude instead of a fixed reply. The answer can use the Log and Garmin data through read tools. Every Claude call writes a run record (job, tokens, cost).

**Blocked by:** 01

**Human prerequisite:** Claim the Max plan's API credits and create an API key.

**Status:** ready-for-agent

- [ ] Chat replies go through the Anthropic SDK's Tool Runner with hand-written tools only (ADR-0004); no built-in file, bash or web tools
- [ ] Read tools: query Garmin data by type and date range; read the Log by date range
- [ ] Tests use a scripted fake model that returns chosen tool calls and text; no real API calls in the test suite
- [ ] Each call records job, input and output tokens, and cost
- [ ] A failed Claude call is recorded where a separate process can read it, and the athlete gets a plain fallback reply that doesn't use Claude
- [ ] Uses the API key from the environment, never `claude -p` or a subscription login
