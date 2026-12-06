# TODO: #45 — the event page's back link keeps the filters across a race pick

> The developer's per-ticket checklist, overwritten by the next ticket.

_2026-12-06_

- [x] `event_detail`: when the referrer is this event page, take the filters from a `back` parameter; an index referrer still wins
- [x] `event.html`: race-table links carry `back` when there are filters
- [x] Rewrite the `shortcut:` line to the new limit; ARCHITECTURE paragraph; CHANGELOG
- Measure: back href and race-link hrefs over two race picks (must not grow), no referrer, unfiltered index, crafted `back` values; anon and signed in.
- Disproved: the ticket says the race table renders in both tiers. Signed out, the page shows the locked panel and no table; told the PM in the PR.
- Limit kept: `back` counts only with this event page as referrer. A browser reload was not run.
