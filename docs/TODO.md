# TODO: #139 — send the race-eve email by hand for 31 December 2026

> The developer's per-ticket checklist, overwritten by the next ticket.

_2026-12-30_

- [x] `--send` on `scripts/race_eve_dry_run.py`, off by default: today only, stops at the first error
- [x] Refuse to send with a key production does not sign with: its unsubscribe links would be dead
- [x] Test against a stub: a good run, an error half way, the wrong key, another day
- [x] #134's two checks, on one test email to the operator
- [x] Dry run for 2026-12-30 shown, the operator's yes, then one send; result in `evidence #139`
- [x] CHANGELOG, ARCHITECTURE § Email, FILE_TREE

Disproved: that production had the unsubscribe page. It was merged but not deployed, so every link
would have been a 404. `deploy:none` on the ticket became one deploy of `master`, before the send.
