# TODO: #130 — runners can turn email off: one switch, an unsubscribe link, the privacy page

> The developer's per-ticket checklist, overwritten by the next ticket.

_2026-12-30_

- [x] Migration 017: one boolean on `web.users`, on by default; applied 2026-12-30 after a yes
- [x] Settings: the switch, saved across a reload
- [x] `/unsubscribe/<token>`: GET shows one button and changes nothing; POST (button or one-click) turns email off; bad token changes nothing
- [x] Email base template with the link in the footer; `send_email` sends our `List-Unsubscribe` headers
- [x] Test email: raw headers show only our URL
- [x] Tracking: clicks off, by writing addresses out in the templates; the open pixel cannot be removed on this plan, so it is set to anonymous and named on the privacy page
- [x] Privacy page: email section, Brevo's data location from its own terms, date
- [x] ARCHITECTURE § Email, CHANGELOG 1.9.106, FILE_TREE
- Disproved: that Brevo keeps its own unsubscribe header on this plan; ours replaces it
