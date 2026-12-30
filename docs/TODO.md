# TODO: #137 — a dry run of the race-eve email: who it would reach, and what it says

> The developer's per-ticket checklist, overwritten by the next ticket.

_2026-12-30_

- [x] `render_email` split out of `send_email`, so the dry run meets the same two checks
- [x] `race_eve.html`, and the first name from `display_name`
- [x] `scripts/race_eve_dry_run.py`: one read for the day, read-only, no Brevo key
- [x] Measure: occurrence statuses found, Going marks with no edition, start date against the event page
- [x] Run for a day with Going marks and a day with none; output to `evidence #137`
- [x] ARCHITECTURE § Email, FILE_TREE, CHANGELOG 1.9.108
