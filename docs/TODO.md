# TODO: #110 — an invite sign-up starts as Crews only

> The developer's per-ticket checklist, overwritten by the next ticket.

_2026-12-06_

- [x] `UserService.get_or_create_user_from_google`: a new row from an invite sign-in gets `visibility='crews_only'`; the returning-user branch is untouched
- [x] ARCHITECTURE users-table line, CHANGELOG
- Measure: `/settings` for a first sign-in from an invite link (Crews only), a first sign-in from the home page (All indie runners), a returning account from an invite link (unchanged).
- Found: `source: invite` alone can be typed into a link, so the check reads `crew_id`. Paulo ran the three sign-ins; the two test accounts are his to delete.
- No migration: the column default stays `public`.
