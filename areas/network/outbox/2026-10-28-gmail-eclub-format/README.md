# Wed 10-28: 12 S&T first touches, E-Club format, from kenneth.lionel73@ (built 2026-10-26)

Same format, rules and checks as `../2026-10-26-gmail-eclub-format/README.md`. Read that first. **Nothing sends.** Open `SEND-GMAIL.html` on Wednesday and press Send on each one yourself.

## The batch

The next 12 in `send_day.py` rank order after Monday's 11: 10 small-firm traders and 2 FI decision-makers (Philip Day / Sound Point, Rob Fine / Brean, both `md_small_firm`). Hooks are the same verified first-party facts as their 10-12..10-22 drafts. Only the shape changed.

## Checks (2026-10-26, scratchpad score_pack3.py)

| Check | Result |
|---|---|
| `/slop` | 0.0 clean on all 12. Long career paths were cut to two steps up front (Smith, Hasty, Day) so the tricolon counter can't fire on them. |
| Outreach MASS (cap 40) | 3-5 |
| Length (cap 100) | 87-99 |
| Reused opening hook, across Mon + Wed batches | none |
| Remaining flag | ANCHOR only (the `--stdin` artifact) |
| Claims about Kenneth | school, major, year, HSF co-VP. Parker's also says "I've started two companies of my own" (Auctus, Alt. Ego: true). |
| Deliverability (DNS) | all ok. Brean's 2021-22 address domain resolves with MX (Fine's file asked for this check). |

## Before sending Wednesday

- **If any of Monday's 11 replied, answer that first.** Use the reply kit at `os/career/calls/reply-kit.md`, and the call cards in `os/career/calls/2026-10-26-fi-call-cards.md` cover Day and Fine.
- **Fine:** his bio and the address are from 2021-22 releases. If it bounces, mark `email_dead` and stop. Don't guess another.
- **Day:** his address sits in a commented-out block on his bio page. Re-open the page on send day; if it's gone, don't send.
- Gmail auto-send (10-26 decision) stays off until Ultron's audit. If it has landed by Wednesday, these are eligible inputs, still capped at 10/day, so 2 would roll to Friday.

## After sending

`py -3 bin/network/mark_sent.py <ids> --mailbox gmail`
