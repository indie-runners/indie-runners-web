# Plan: The crew emails — race eve, then the weekly digest

> The PM's plan of record. Rewritten 2026-12-16; amended 2026-12-30 to add
> the race-eve email ahead of the digest, and 2026-12-31 to finish it. The previous arc, the race list
> (2026-11-25), is complete: #85 and #86 shipped. It is in git history.

## Why this arc

Paulo chose it at triage on 2026-12-16, over sign-in without a Google
account and GPX courses. Its input is his idea of 2026-12-15: a crew admin
asked to hear what the other members are doing, and Paulo called it
"crucial". It replaces his "not now" of 2026-11-16. His idea of
2026-12-30 adds a second email, ahead of the digest.

The outcome, when the arc is done:

- **Race eve.** The day before a race starts, every runner marked Going
  on it gets a short good-luck email naming the race. Paulo sees
  tomorrow's races first and can stop any one of them; whatever he does
  not stop goes out on its own.
- **The weekly digest.** Once a week, a crew member gets one email listing
  the races their crew-mates newly marked Going, across all their crews.
  No email goes out in a week with nothing to report.
- Every email can be turned off in one click.

Decided 2026-12-16: a **transactional email service** sends it (not a
Workspace mailbox), and it is **on by default** with an unsubscribe link
and a switch in Settings. Decided 2026-12-30: the race-eve email comes
before the digest; Paulo can cancel it **per race**; **one switch stops
every email** from us; the notice goes at 08:00 and the send at 17:00
Central European time; the operator's Airflow runs the schedules.
Decided 2026-12-31: the notice is a section of Paulo's own morning
newsletter, so it comes earlier than 08:00.

## Order

One at a time, in this order. Each step ships on its own.

| # | Step | Why here |
|---|---|---|
| 1 | **The sender.** Done: #125, 1.9.105 (Brevo). | Everything after needs it. |
| 2 | **The off switch and the privacy page.** One column on `web.users` (migration; applying it waits for Paulo's yes), a Settings switch, an unsubscribe link that works signed out, and the privacy page naming the new use of the address. Settles Brevo's own unsubscribe, its tracking and its data region (ARCHITECTURE § Email). | No email goes to a real user before a person can stop it and the privacy page says why they got it. |
| 3 | **Race eve, dry run.** A script that, for a given date, lists the races starting the next day and, for each, the runners marked Going who would get the email, and renders one. It sends nothing. Done: #137; the first send was by hand, once, for 31 December (#139). | The selection (Going only, confirmed date, switch off) gets checked against real data before anything is sent. |
| 4 | **Race eve, Paulo's notice.** A section of his morning newsletter (the operator's Airflow): tomorrow's races, how many runners each would reach, and a link per race that cancels it. It is recorded only once the newsletter carrying it was sent. The cancellation is kept in `web.*` (migration). Still nothing to runners. #141. | The schedule and the cancel get proven on Paulo's inbox, where a mistake costs nothing. |
| 5 | **Race eve, the send.** A second daily run at 17:00 sends to the runners of every race not cancelled. Safe to repeat: it records each runner it emails. The first live send waits for Paulo's yes. #142; the two Airflow tasks, #143. | The first step that writes to runners' inboxes. |
| 6 | **The digest, dry run.** A script that builds each member's email for the past 7 days and prints who would get what. It sends nothing. | Content and the empty-week skip checked against real data first. |
| 7 | **The weekly send.** A weekly schedule runs step 6 for real. The first live send waits for Paulo's yes. | Reuses step 5's scheduled path. |

Tickets are filed one step ahead; steps 4 and 5 and their Airflow tasks
were filed together on 2026-12-31 to finish race eve. The schedules run on the operator's
Airflow, not Cloud Scheduler, so no step needs infra beyond the key
already routed. A run that cannot start sends nothing, and the rule below
keeps it that way. Decided 2026-12-31: a run that fails or never starts
is reported by Airflow's own alerts, not by a daily email to Paulo.

## Race eve: the rules

- **Going only**, on the edition that starts tomorrow. Interested gets
  nothing. A race whose date is TBC gets nothing.
- **The race's own date, Central European time.** Tomorrow's races are
  those whose start date is tomorrow as the site shows it. Paulo has the
  working day (from his morning newsletter to 17:00) to cancel; after
  17:00 a cancel is refused. A day with nobody to reach gets one line in
  the newsletter, so a quiet day reads apart from a failure. Runners get it the evening
  before, while they pack.
- **Read when it sends.** A mark added or removed before the send counts;
  one added after it misses the email.
- **No notice, no send.** If Paulo's notice did not go out, that day's
  races are not sent: he never had the chance to cancel.
- **One email per runner per edition**, on the eve of its first day,
  never a second one, also when a run is repeated. It names the runner
  (first name, else no name) and the race. Decided 2026-12-30 (#137): it
  also says who else is going, crew-mates by first name under the crew
  visibility rule, else a count of public runners.
- **The text** started from Paulo's of 2026-12-30 and was set on the
  dry run (#137). Wording is a copy change, not a new decision.

## What this arc excludes

- **Switches from Interested to Going** in the digest. `web.attendance`
  keeps only `created_at` and changes `status` in place, so "this week"
  can read new Going rows only. A later step, if the dry run shows it
  matters.
- **Interested marks, removals, and an email on every Going.** That last
  one was one user's ask in the 2026-11-16 feedback.
- **Separate switches**, per crew or per kind of email. One switch.
- **Any rhythm but weekly** for the digest, a send day a user can choose,
  and an after-race email.
- **Sign-in without Google.** It can reuse step 1's sender later, as its
  own arc.
- **GPX courses, a shareable season page, a race map, a featured-races
  page:** raw on the board, each with what would settle it.

## Standing rules this arc keeps

- **A crew sees its members' attendance** (Crews v1 rule 2), so the digest
  names crew-mates by the same rule as the crew hub. It never names
  someone to a reader outside that crew.
- **Nothing is sent to a real user, and nothing is written to the
  database, before Paulo says yes.** A test send goes to Paulo only.
  Decided 2026-12-31: his yes on the first scheduled run of a command
  covers its later daily runs.
- **One connection budget, two repos.** Each scheduled run is one batch
  read, not a query per runner.
- **`deploy: batched`** unless Paulo says otherwise on a ticket.
- **No test suite.** Each step is verified by running it. Emails are
  read in a real inbox, on a phone and on a desktop.
- **Close-out:** the changelog carries the wrong belief, its cost, the new
  belief and the evidence; ARCHITECTURE for the new data and the sender.
