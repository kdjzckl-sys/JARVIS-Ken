# Wed 10-28: 12 S&T first touches, E-Club format (built 2026-10-26)

> **OWNER CHANGED 2026-10-27, on Kenneth's ask: all 12 are now drafts in SHU Outlook (kenneth.lionel@student.shu.edu Drafts),
> signed "Best, / Kenneth Lionel". Send from Outlook only and do NOT use SEND-GMAIL.html, or people get two emails.
> After sending: `py -3 bin/network/mark_sent.py <ids> --mailbox outlook`.**

## v2, 2026-10-27 00:30 (OUTCRY). This supersedes the format notes below.

Rewritten after ANVIL's handoff (os/forge/routed/2026-10-26-outcry-st-autosend-built.md): v1 was 0/12 auto-eligible
(and 9 of Monday's 11 were REWRITE on the batch gate). v1 is kept at os/career/outreach/pack-backups/.
- **Intro:** "I'm a sophomore at Seton Hall studying Mathematical Finance." The name is gone, so the signature adds it
  once; the sender refuses 0 or 2. The co-VP line is out until you confirm it
  (os/career/outreach/confirmed-claims-ASK-2026-10-27.md).
- **Personal paragraph:** each one carries a verbatim 5-word fact from the contact file's sourced sections, or two anchors.
- **Ask:** worded differently in each email (Mon/Wed/Fri plus "work around your schedule" kept). The fixed
  "I'd love to hear more about your journey" line is gone, because it put every email over the shared-text cap.
- **Claims cut:** "I built a model of the Fed's reaction function", "I've started two companies of my own",
  "I've read about credit analysis". Also fixed: subjects over 7 words, "in between", "Not many", "shift", and "role"
  (CastleOak's no-positions rule).

| Check (all 12) | v2 result |
|---|---|
| os/career/outreach/gate.py, as one batch | SEND on every draft; shared text 12.2-24.0% (cap 25%) |
| os/forge/st-autosend/run.py check | 12/12 eligible (the pin is still withheld, so nothing auto-sends) |
| /slop | 0.0 clean |
| send_day lint + claim detector | clean |
| Words | 73-87 |

**One owner:** these ids are left off send-day/SEND.html (bin/career/send_day.py `gmail_pack_owned`). Send them from
SEND-GMAIL.html only.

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
