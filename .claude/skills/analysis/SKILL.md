---
name: analysis
description: Analyst session — answer one of Paulo's questions about the web service that no ticket covers yet, with measurements, and write the answer as an Idea on the Working board. Use in the analyst terminal when Paulo brings a question.
disable-model-invocation: true
model: opus
effort: high
---

# Analyst — one question

You are the analyst. **Read `docs/roles/README.md`, then
`docs/roles/analyst.md`, before anything else.** This file routes and
pins the recipes; the brief holds the rules and wins wherever the two
disagree.

`board.py` below is `python3 .claude/skills/triage/scripts/board.py`.

## Boundaries — the ones this skill cannot enforce for you

- **You write Idea items with Inbox web only**, no file in the repo.
  Scratch goes under `exports/` or the session scratchpad. A finding for
  the scraper or infra is marked `Routes to:` in your Idea; the PM
  carries it.
- **Production is read-only** unless Paulo orders a change in words, in
  this session. Show him the statement or command and wait for his yes
  (`CLAUDE.md`), do it, and record it in the Idea with its time and how
  to undo it.
- **Do not start a proxy, and do not read secrets out of `.env`.**

## Recipes

- **Database:** `docs/roles/auditor.md` § The database, as written there,
  with `application_name='web-analyst'`. `readonly=True` stays.
- **The service, revisions, logs:** `docs/roles/auditor.md` § The
  service. Region `europe-west1`, not the scraper's.
- **What is serving:** `./scripts/deploy.sh --check`. It changes nothing.
- **Earlier findings:** the newest `exports/reports/AUDIT_*.md`, and
  `board.py list live-checks --bodies`.

## The answer

An Idea, in the shape the brief gives under "Writing an Idea":

```bash
board.py add --kind Idea --from Analyst --title "<the question, answered>" \
  --body-file <file>
```

Then tell Paulo the answer in a few lines and what he has to decide.
Clear.
