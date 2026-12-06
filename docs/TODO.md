# TODO: #108 — an Unsplash round can shortlist the newest events

> The developer's per-ticket checklist, overwritten by the next ticket.

_2026-12-06_

- [ ] `scripts/photo_candidates.py --recent`: order by `web.event_images.created_at`, newest first; print that date; refuse with `--by-collision`
- [ ] `.claude/skills/unsplash-round/SKILL.md` step 2 lists `--recent`
- [ ] IMAGING, FILE_TREE line, CHANGELOG
- Measure: one run from this worktree, `--recent --limit 10`; also with `--country`, and the refusal.
- Unsure: a candidate with no `web.event_images` row has no date; it sorts last.
- Owned path: `.claude/` needs the code owner's review as well as the PM's line.
