# TODO: #108 — an Unsplash round can shortlist the newest events

> The developer's per-ticket checklist, overwritten by the next ticket.

_2026-12-06_

- [x] `scripts/photo_candidates.py --recent`: order by `web.event_images.created_at`, newest first; print that date; refuse with `--by-collision`
- [x] `.claude/skills/unsplash-round/SKILL.md` step 2 lists `--recent`
- [x] IMAGING, FILE_TREE line, CHANGELOG
- Measure: one run from this worktree, `--recent --limit 10`; also with `--country`, and the refusal.
- Found: every candidate had a date on 2026-12-06, so the no-row branch (sorts last, prints `never`) did not run on data.
- Owned path: `.claude/` needs the code owner's review as well as the PM's line.
