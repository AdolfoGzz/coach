## Checks

`uv run pyright && uv run pytest -q`. The pre-commit hook in `scripts/hooks/` runs them and blocks secrets and `private/` data; enable it per clone with `git config core.hooksPath scripts/hooks`.

## Agent skills

### Issue tracker

Issues live as local markdown files under `.scratch/<feature-slug>/`. See `docs/agents/issue-tracker.md`.

### Triage labels

Uses the five default roles: `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`, plus `done` for tickets whose acceptance criteria are met. See `docs/agents/triage-labels.md`.

### Domain docs

Single-context: one `GLOSSARY.md` and `docs/adr/` at the repo root. See `docs/agents/domain.md`.
