# TODO: #133 — `send_email` refuses an email that breaks the privacy page's promises

> The developer's per-ticket checklist, overwritten by the next ticket.

_2026-12-30_

- [x] `send_email` raises before sending on an `<a` tag (any case) or a missing unsubscribe URL
- [x] Against a stub: a linked template, one without `base.html`, and `test.html`
- [x] One real test email to the operator, Brevo `201`
- [x] ARCHITECTURE § Email, CHANGELOG 1.9.107
