# TODO: #97 — an Unsplash round shows each event's date

> The developer's per-ticket checklist, overwritten by the next ticket.

_2026-12-05_

- [x] `scripts/photo_candidates.py`: print the tile's date (`race_date_display`) on each candidate, from the `list_races` call it already makes
- [x] `.claude/skills/unsplash-round/SKILL.md` step 2: read the date, flag winter at the location (Dec–Feb north, Jun–Aug south), propose a winter query; a line with no month says so
- [x] IMAGING, CHANGELOG
- Measure: one run against the database from this worktree; one winter event flagged by step 2, one summer event not. Full output to `evidence #97`.
- Unsure: the flag is the session's (acceptance 2), not the script's, so the run shows dates and the PR shows step 2 applied to them.
- Found: some shortlisted events have no home-page tile (Drive-by filed); no southern-hemisphere candidate to test June–August on.
- Owned path: `.claude/` needs code owner review as well as the PM's line.
