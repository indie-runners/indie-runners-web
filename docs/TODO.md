# TODO: #110 — an invite sign-up starts as Crews only

> The developer's per-ticket checklist, overwritten by the next ticket.

_2026-12-06_

- [ ] `UserService.get_or_create_user_from_google`: a new row from an invite sign-in gets `visibility='crews_only'`; the returning-user branch is untouched
- [ ] ARCHITECTURE users-table line, CHANGELOG
- Measure: `/settings` for a first sign-in from an invite link (Crews only), a first sign-in from the home page (All indie runners), a returning account from an invite link (unchanged).
- Unsure: how to get two first-time sign-ins without leaving accounts behind; asked Paulo.
- No migration: the column default stays `public`.
