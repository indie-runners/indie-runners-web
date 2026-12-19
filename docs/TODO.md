# TODO: #117 — local work uses the database socket, and .env is rebuilt from Secret Manager

> The developer's per-ticket checklist, overwritten by the next ticket.

_2026-12-19_

- [ ] `scripts/sync_env_from_secrets.sh`: DATABASE_URL and Google ID/secret from secrets; redirect URI and DEBUG=true as config; SECRET_KEY made locally; `--print`; `.env.bak`; no Strava
- [ ] Re-run keeps the local SECRET_KEY only from a generated `.env` (a hand-copied key may be production's); UNSPLASH_ACCESS_KEY kept; any other dropped key warned by name
- [ ] `dev.sh`: no TCP proxy; no socket → message naming the start command, before uvicorn; never stops a proxy
- [ ] `db_proxy.sh`: socket form, binary to repo root from any cwd, refuses beside a running `/cloudsql` proxy (v1 takes the socket, #120)
- [ ] `.env.example`, ARCHITECTURE § Local development, FILE_TREE, CHANGELOG; #120's `/cloudsql` sentences true as written
- Measure: `--print` vs the file; with the service up and nothing on 5432, `/` anon and a real Google sign-in; growth_numbers.py with no app; dev.sh with the service stopped (Paulo's yes: it is shared).
- Unsure: the first real write over Paulo's only `.env` — back it up and ask first.
