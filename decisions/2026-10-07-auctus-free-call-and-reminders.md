# 2026-10-07: A free 20-minute call goes in front of the Diagnostic, and Calendly reminders may auto-send

**Decided by:** Kenneth, directly ("yes for both", in the TORQUE session on 2026-10-07). He didn't convene `/board`. The call is cheap to reverse, and this file records it. TORQUE staged the text in `os/auctus/2026-10-07-free-call-and-reminders.md` because it can't write `decisions/`. JARVIS appended it.
**Supersedes:** (1) the paid $2,500 Diagnostic as the *first* public step for Auctus. It stays the paid first step, but it's now sold on the call. (2) "Nothing auto-sends", **for Calendly's native booking reminders only**, within the scope below. Every other send rule is unchanged, including `2026-09-28-auctus-email-auto-send.md`.

## The call

1. **The free 20-minute call becomes Auctus's front door.** The $2,500 Diagnostic, credited to the Build, is sold on that call instead of being the first contact.
   - Why: in the 2026-10-07 market corpus (`os/auctus/inbound/market/`), 5 of 8 buyer-audience AI firms open with a free audit or consult call. Auctus was the only one gating first contact behind a paid step. Endeavors AI sells the same $2,500 audit behind a free call.
2. **Calendly's native reminder emails may send without a click.** The scope is narrow:
   - They go to the invitee only, after that invitee has booked.
   - Only confirmations and reminders, at 24h and 1h before the call.
   - No follow-up sequences, no no-show chasers, no marketing.
   - Every other reply is still drafted by lambo and sent by Kenneth.
   - Why: a meta-analysis of healthcare reminders shows no-shows falling from 21% to 15% (Robotham et al., BMJ Open 2016). The recipient asked for the meeting, which isn't a cold auto-send.

## What it doesn't change

- No IG keyword auto-DM, no live site chatbot, no AI voice.
- No LinkedIn automation.
- lambo owns every reply. The qualifier is `bin/auctus/qualify.py`, and its reply is a draft.

## Execution

Setup steps (Calendly event, site CTA, closing-leak calculator, LinkedIn closers) are in `os/auctus/inbound/market/2026-10-07-free-call-rollout.md`. The call script is `os/auctus/inbound/market/free-call-script.md`. The Calendly API token 401s, so bookings are logged by hand through `qualify.py` until it's fixed.

**Kill condition:** after 10 held free calls, fewer than 2 buy the Diagnostic. In that case the free door is only adding calls that don't convert, and it gets reverted. Separately, if no-shows are still above 30% after 10 bookings, the reminders haven't earned their exception, and they're turned off.
**Kill check:** 2026-12-01
