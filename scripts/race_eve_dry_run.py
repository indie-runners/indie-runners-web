"""Read-only: prints who the race-eve email would reach, and one rendered email (#137, docs/PLAN.md).

One connection, a READ ONLY transaction, SELECTs only; sends nothing and needs no Brevo key.
Output goes to stdout; it carries names and addresses, so it belongs in exports/evidence/, never
in a tracked file (docs/roles/README.md § Boundaries).

--date is the day the run happens; the editions are those that start the day after. Marks, names
and switches are read as they are now, also for a past date. The unsubscribe link is signed with
the local SECRET_KEY, so it does not work in production.

    python3 scripts/race_eve_dry_run.py [--date YYYY-MM-DD]
"""

from __future__ import annotations

import argparse
import sys
from datetime import date, datetime, timedelta
from itertools import groupby
from pathlib import Path
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from sqlalchemy import text

from app.db import SessionLocal
from app.services.email_service import render_email
from app.services.user_service import first_name

# start_date is what the event page prints. 'upcoming' and 'past' are the confirmed statuses; a new
# one stays out until someone adds it. An inactive event has no page.
EDITIONS = text("""
    SELECT o.id, o.start_date, COALESCE(e.event_display_name, e.event_name) AS race,
           u.id AS user_id, u.display_name, u.email, u.email_enabled
    FROM core.event_occurrences o
    JOIN core.events e ON e.id = o.event_id
    LEFT JOIN web.attendance a ON a.occurrence_id = o.id AND a.status = 'going'
    LEFT JOIN web.users u ON u.id = a.user_id
    WHERE o.start_date = :day AND o.status IN ('upcoming', 'past') AND e.status = 'active'
    ORDER BY race, o.id, u.id
""")

NO_EDITION = text("SELECT count(*) FROM web.attendance WHERE status = 'going' AND occurrence_id IS NULL")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--date", type=date.fromisoformat, default=datetime.now(ZoneInfo("Europe/Berlin")).date())
    run_day = parser.parse_args().date
    race_day = run_day + timedelta(days=1)

    db = SessionLocal()
    try:
        db.execute(text("SET TRANSACTION READ ONLY"))
        rows = db.execute(EDITIONS, {"day": race_day}).all()
        no_edition = db.execute(NO_EDITION).scalar_one()
    finally:
        db.close()

    print(f"Run day {run_day}: editions that start {race_day}")
    first_email = None
    for _, edition in groupby(rows, key=lambda r: r.id):
        edition = list(edition)
        race = edition[0].race
        runners = [r for r in edition if r.user_id is not None]
        print(f"\n{race}, starts {edition[0].start_date}: {len(runners)} going")
        for r in runners:
            if not (r.email or "").strip():
                print(f"  left out  user {r.user_id} {r.display_name}: no address")
            elif not r.email_enabled:
                print(f"  left out  user {r.user_id} {r.display_name}: email off")
            else:
                name = first_name(r.display_name)
                greeting = f"hey {name}," if name else "hey,"
                # Every email is rendered, so render_email's checks run for each runner.
                email = render_email("race_eve.html", {"greeting": greeting, "race": race}, r.user_id)
                first_email = first_email or (r.email, *email)
                print(f"  email     user {r.user_id} <{r.email}>: {greeting}")

    print(f"\nGoing marks with no edition, left out: {no_edition}")
    if first_email is None:
        print("Nothing to send.")
        return 0
    to, subject, html = first_email
    print(f"\nThe first email\nTo: {to}\nSubject: {subject}\n\n{html}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
