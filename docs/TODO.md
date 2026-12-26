# TODO: #117 — local work uses the database socket, and .env is rebuilt from Secret Manager

> The developer's per-ticket checklist, overwritten by the next ticket.

_2026-12-19_

- [x] `scripts/sync_env_from_secrets.sh`: DATABASE_URL and Google ID/secret from secrets; redirect URI and DEBUG=true as config; SECRET_KEY made locally; `--print`; `.env.bak`; no Strava
- [x] Re-run keeps the local SECRET_KEY only from a generated `.env` (a hand-copied key may be production's); UNSPLASH_ACCESS_KEY kept; any other dropped key warned by name
- [x] `dev.sh`: no TCP proxy; no socket → message naming the start command, before uvicorn; never stops a proxy
- [x] `db_proxy.sh`: socket form, binary to repo root from any cwd, refuses beside a running `/cloudsql` proxy (v1 takes the socket, #120)
- [x] `.env.example`, ARCHITECTURE § Local development, FILE_TREE, CHANGELOG; #120's `/cloudsql` sentences true as written
- Measured: `--print` vs the file; service up, nothing on 5432: `/` anon, minted cookie, and a real Google sign-in (2026-12-26, SSH tunnel); count with no app. dev.sh with no socket: tested on a copy, accepted 2026-12-26 instead of stopping the shared service.
- Not done here: rewriting the main checkout's `.env`, left to after the merge (`sync_env_from_secrets.sh --print` first).
