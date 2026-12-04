# TODO: #104 — owner review on role and agent config files

> The developer's per-ticket checklist, overwritten by the next ticket.

_2026-12-04_

- [x] `.github/CODEOWNERS`: `docs/roles/`, `.claude/`, `CLAUDE.md`, itself
- [x] `docs/REPO_SETTINGS.md`: the ruleset Paulo will set, and the read-back command
- [x] FILE_TREE, CHANGELOG
- Measure: GitHub's own check of the CODEOWNERS file on this branch; the read-back, run once, quoted in the PR.
- Found: with push access the bypass list reads `null`; the admin read was not run (Paulo, 2026-12-04). Drive-by filed for what the setting does to PRs the owner opens.
- No setting is changed by this ticket.
