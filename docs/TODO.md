# TODO: #125 — the app can send one email: a transactional sender and one test send

> The developer's per-ticket checklist, overwritten by the next ticket.

_2026-12-30_

- [ ] Compare two transactional services in a comment on #125: price at our volume, EU data location, SPF/DKIM, Python API
- [ ] Wait: Paulo approves one, opens the account, creates the API key
- [ ] `app/services/`: one function, template name + context + one address → render Jinja → send; raises on failure, no retry
- [ ] API key from an env var (`app/config.py`); app starts without it, only a send fails; `.env.example`
- [ ] DNS records (SPF, DKIM, return-path) listed in the PR body for the PM to route to infra
- [ ] One test email by hand to the operator only; record whether `spf=pass`/`dkim=pass` was observed
- [ ] ARCHITECTURE (service and why), CHANGELOG with version bump, FILE_TREE for new files
- Measure: app boots and `/` renders, anon and minted cookie, with the key unset
- Unsure: whether the client is an SDK or plain HTTP through an installed dependency (prefer the latter, no new dependency)
