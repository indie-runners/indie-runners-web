# TODO: #125 — the app can send one email: a transactional sender and one test send

> The developer's per-ticket checklist, overwritten by the next ticket.

_2026-12-30_

- [x] Compare two transactional services in a comment on #125: price at our volume, EU data location, SPF/DKIM, Python API
- [x] Brevo approved, account opened, domain authenticated (2026-12-30)
- [x] `app/services/`: one function, template name + context + one address → render Jinja → send; raises on failure, no retry
- [x] API key from an env var (`app/config.py`); app starts without it, only a send fails; `.env.example`, `sync_env_from_secrets.sh`
- [x] DNS records listed in the PR body. Disproved: that infra applies them; the zone is at WordPress.com and all four were added there 2026-12-30
- [x] Two test emails, operator only: the first was forwarded and hid Brevo's SPF; the direct one shows both in Gmail's security details
- [x] ARCHITECTURE (service and why), CHANGELOG with version bump, FILE_TREE for new files
- Measured: app boots and `/` renders, anon and minted cookie, with the key unset
- Settled: plain HTTPS through `httpx`, already locked
- Settled: SPF passes for Brevo's bounce domain, no record of ours needed
- Found: Gmail shows an Unsubscribe button we did not add (Working board, for step 2)
- After the merge: re-run `sync_env_from_secrets.sh` in the main checkout. Not before: `Settings` on `master` refuses the undeclared key
