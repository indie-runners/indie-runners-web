# Plan: The weekly crew email

> The PM's plan of record. Rewritten 2026-12-16. The previous arc, the
> race list (2026-11-25), is complete: #85 and #86 shipped. It is in git
> history.

## Why this arc

Paulo chose it at triage on 2026-12-16, over sign-in without a Google
account and GPX courses. Its input is his idea of 2026-12-15: a crew admin
asked to hear what the other members are doing, and Paulo called it
"crucial". It replaces his "not now" of 2026-11-16.

The outcome, when the arc is done: once a week, a crew member gets one
email listing the races their crew-mates newly marked Going, across all
their crews. No email goes out in a week with nothing to report. Every
email can be turned off in one click.

Decided by Paulo, 2026-12-16: a **transactional email service** sends it
(not a Workspace mailbox), and it is **on by default** with an unsubscribe
link and a switch in Settings.

## Order

One at a time, in this order. Each step ships on its own.

| # | Step | Why here |
|---|---|---|
| 1 | **The sender.** Pick a transactional service (two compared, Paulo approves), one function that sends a rendered template to one address, and a test email to Paulo. The DNS records (SPF, DKIM) go to infra. | The app sends no email today. Everything after needs this, and so would a magic-link sign-in. |
| 2 | **The off switch and the privacy page.** One column on `web.users` (migration; applying it waits for Paulo's yes), a Settings switch, an unsubscribe link that works signed out, and the privacy page naming the new use of the address. | No email goes to a real user before a person can stop it and the privacy page says why they got it. |
| 3 | **The digest, dry run.** A script that builds each member's email for the past 7 days and prints who would get what. It sends nothing. | The content and the empty-week skip get checked against real data before anything is sent. |
| 4 | **The weekly send.** A schedule (Cloud Scheduler, from infra) runs step 3 for real. The first live send waits for Paulo's yes. | It is the only step that writes to inboxes, so it comes last. |

Tickets are filed one step ahead. Steps 1 and 4 each carry an Inbox infra
item.

## What this arc excludes

- **Switches from Interested to Going.** `web.attendance` keeps only
  `created_at` and changes `status` in place, so "this week" can read
  new Going rows only. Catching switches needs another migration. It is
  a later step, if the dry run shows it matters.
- **Interested marks, removals, and an email on every Going.** That last
  one was one user's ask in the 2026-11-16 feedback.
- **An off switch per crew.** One switch covers all crew mail.
- **Any rhythm but weekly**, and a send day a user can choose.
- **Sign-in without Google.** It can reuse step 1's sender later, as its
  own arc.
- **GPX courses, a shareable season page, a race map, a featured-races
  page:** raw on the board, each with what would settle it.

## Standing rules this arc keeps

- **A crew sees its members' attendance** (Crews v1 rule 2), so the email
  names crew-mates by the same rule as the crew hub. It never names
  someone to a reader outside that crew.
- **Nothing is sent to a real user, and nothing is written to the
  database, before Paulo says yes.** A test send goes to Paulo only.
- **One connection budget, two repos.** The digest is one batch read a
  week, not a query per member.
- **`deploy: batched`** unless Paulo says otherwise on a ticket.
- **No test suite.** Each step is verified by running it. Emails are
  read in a real inbox, on a phone and on a desktop.
- **Close-out:** the changelog carries the wrong belief, its cost, the new
  belief and the evidence; ARCHITECTURE for the new data and the sender.
