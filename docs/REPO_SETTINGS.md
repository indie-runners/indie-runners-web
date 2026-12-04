# Repo settings

Settings that live on GitHub, not in the tree. Paulo sets them; no session
does (`docs/roles/README.md` § Boundaries). This file records what they
should be and how to read them back.

## Ruleset `protect master` (id 26872041)

All seven rules. The first four are as read back on 2026-12-04; the last
three are what #104 sets.

| Setting | Target |
|---|---|
| Restrict deletions | on |
| Block force pushes | on |
| Allowed merge methods | merge commits only |
| Require status check `build`, branch up to date with `master` | on |
| Require a pull request before merging | on |
| Require review from Code Owners | on (`require_code_owner_review: true`) |
| Bypass list | empty |

The owned paths are in `.github/CODEOWNERS`.

Read it back:

```bash
gh api repos/indie-runners/indie-runners-web/rulesets/26872041 \
  --jq '{bypass_actors, pull_request: (.rules[] | select(.type=="pull_request") | .parameters | {require_code_owner_review, required_approving_review_count})}'
```

**Which token.** With push access but not admin (`gh api
repos/indie-runners/indie-runners-web --jq .permissions`), the rules read
back but `bypass_actors` is `null`, which does not show the list is empty.
Run it with an account that can administer the ruleset to see the list.
