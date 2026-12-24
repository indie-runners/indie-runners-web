# TODO: #120 — the local database proxy runs as a service, not by hand

> The developer's per-ticket checklist, overwritten by the next ticket.

_2026-12-18_

- [x] `scripts/cloud-sql-proxy.service`: systemd user unit, v1 flags exactly `-dir=/cloudsql -instances=…`, `Restart=always`, no start limit, binary at `%h/.local/bin/`
- [x] `systemd-analyze --user verify`; restart and stale-socket behaviour in a throwaway `-dir` before touching `/cloudsql`
- [x] ARCHITECTURE § Local development (service paragraph only; TCP/`dev.sh` text is #117's), FILE_TREE, CHANGELOG
- [x] Switch-over with Paulo: lingering (sudo, his), install, no live socket clients, his yes to stop the hand-started proxy, start
- Measure: `systemctl --user status` before/after a kill (to evidence #120); auditor recipe row count through the socket; which credential source the proxy names in `journalctl`.
- Unsure: what an expired ADC looks like in the journal (reproduce in a throwaway, or say not observed); boot start is unverified until a real reboot.
- Disproved: the ticket expected `systemctl --user status` output in the PR; it carries home paths and PIDs, so it is in evidence #120.
- Open: a real reboot; a real credential expiry, or one mid-run.
