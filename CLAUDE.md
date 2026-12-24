# indie-runners-web

FastAPI + server-rendered Jinja app behind indierunners.co (Cloud Run,
europe-west1). Reads race data from `core.*` (owned by indie-runners-scraper,
read-only here); owns `web.*`.

## Before anything else

1. Read `docs/roles/README.md` — roles, boundaries, the two-repo split.
2. If this terminal has a role (auditor, PM, developer, chief of staff,
   analyst), read `docs/roles/<role>.md`. It overrides general habits.
3. No role given? Ask which one, or work as the developer.

## Standing rules

- Nothing writes to the database before Paulo has seen it and said
  yes (Paulo, 2026-11-06; both repos, 2026-11-11). That covers a typed
  statement, a migration apply (writing the file is fine), and a script
  that writes (`scripts/backfill_event_image_*.py`). Show the exact SQL,
  or the command plus the tables and rows it touches, from a dry run or
  a `SELECT count(*)`, then wait for his yes. One exception: production
  is broken and the write is the fix. Apply it, show him straight after,
  and say so in the handoff. Not covered: the app's own writes when
  someone uses it, `dev.sh` sign-ins included.
- `core.*` is read-only. Wrong data becomes an Idea on the Working board
  with Inbox scraper (README § The other repo).
- `docs/IDEAS.md`, `DEV_NOTES.md`, `ROUTED_CHECKS.md` and `handoffs/`
  are frozen since 2026-11-13; their entries go to the private Working
  board through `.claude/skills/triage/scripts/board.py`.
- One DB-touching session at a time, across both repos (45 shared
  connections).
- No test suite. Verify by running it (`bash scripts/dev.sh`), both anon
  and signed-in tiers.
- The environment is `.venv`, built with `uv venv --python 3.11` and
  `uv pip install -r requirements.lock`. Use it; don't create another.
- Once per clone: `git config core.hooksPath .githooks`, the private-term
  hook (`docs/ARCHITECTURE.md`, W-111). A new machine starts without it.
- Default branch is `master`. Nothing reaches it except by a merged pull
  request (merge commits only, check `build` green, branch up to date;
  README § Boundaries). Merging does not deploy: `scripts/deploy.sh`
  builds from local `master`, so `git pull --ff-only` first. claude.ai
  reads this repo from GitHub. Deploy only when the ticket says
  `deploy: immediate`.
- At most 100 added lines under `docs/` per ticket.

## Ideas from claude.ai

Paulo shapes ideas in claude.ai and brings them back. When asked to add
one, add it verbatim with `board.py add --kind Idea` — don't reorganise,
rank or ticket it. claude.ai cannot see the board, which is private.

## Ponytail

The ponytail plugin is installed. Use it for the developer role:
the smallest change that fully solves the ticket. It does not
override the role briefs. Changelog entries still carry the full
reasoning (wrong belief, cost, new belief, evidence), and
`shortcut:` comments are drive-bys, so they also go to the
Working board as a Drive-by. PM, auditor and chief of staff work don't use it.
