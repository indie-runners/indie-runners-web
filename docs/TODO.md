# TODO: #139 — send the race-eve email by hand for 31 December 2026

> The developer's per-ticket checklist, overwritten by the next ticket.

_2026-12-30_

- [ ] `--send` on `scripts/race_eve_dry_run.py`, off by default: today only, stops at the first error
- [ ] Refuse to send with a key production does not sign with: its unsubscribe links would be dead
- [ ] Test against a stub: a good run, an error half way, the wrong key, another day
- [ ] #134's two checks, on one test email to the operator
- [ ] Dry run for 2026-12-30 shown, the operator's yes, then one send; result in `evidence #139`
- [ ] CHANGELOG, ARCHITECTURE § Email, FILE_TREE
