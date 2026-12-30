# TODO: #130 — runners can turn email off: one switch, an unsubscribe link, the privacy page

> The developer's per-ticket checklist, overwritten by the next ticket.

_2026-12-30_

- [ ] Migration 017: one boolean on `web.users`, on by default (file only; the apply waits for a yes)
- [ ] Settings: the switch, saved across a reload
- [ ] `/unsubscribe/<token>`: GET shows one button and changes nothing; POST (button or one-click) turns email off; bad token changes nothing
- [ ] Email base template with the link in the footer; `send_email` sends our `List-Unsubscribe` headers
- [ ] Test email to the operator: raw headers show only our URL, links are direct, no pixel
- [ ] Privacy page: email section, Brevo's data location from its own terms, date
- [ ] ARCHITECTURE § Email, CHANGELOG with version bump, FILE_TREE
- Unsure: whether Brevo's plan lets our header replace its own. Its API reference says "standard email headers are not supported"
- Unsure: whether tracking can be turned off. Brevo's forum says on request, Enterprise plans only; the free setting is "anonymous"
- If the header cannot be replaced: stop and say so on #130
