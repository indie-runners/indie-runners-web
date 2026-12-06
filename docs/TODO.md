# TODO: #45 — the event page's back link keeps the filters across a race pick

> The developer's per-ticket checklist, overwritten by the next ticket.

_2026-12-06_

- [ ] `event_detail`: when the referrer is this event page, take the filters from a `back` parameter; an index referrer still wins
- [ ] `event.html`: race-table links carry `back` when there are filters
- [ ] Rewrite the `shortcut:` line to the new limit; ARCHITECTURE paragraph; CHANGELOG
- Measure: back href and race-link hrefs over two race picks (must not grow), no referrer, unfiltered index, crafted `back` values; anon and signed in.
- Unsure: whether a sign-in round trip from the event page should keep the filters (it will not; Drive-by).
