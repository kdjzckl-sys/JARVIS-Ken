# 2026-10-26: S&T outreach email may auto-send, if it reads human and is personal

**Status:** active
**Decided by:** Kenneth, directly (2026-10-26, in session): *"I want you to be able to send emails by yourself they can't be ai and not-personalized"*. He didn't convene `/board`; it's his call. Same form as `2026-09-28-auctus-email-auto-send.md` and `2026-10-05-st-outlook-backup-auto-send.md`.
**Supersedes:** the "Gmail stays draft-only for S&T" line of `decisions/2026-10-05-st-outlook-backup-auto-send.md`. The SHU backup terms in that decision still stand. Auctus keeps its own 09-28 path. E-Club, Unity, personal and every other lane stay manual; they need their own call.

## The call

S&T and fixed-income networking emails (first touches and follow-ups that extro/OUTCRY draft) send without a click from Kenneth, from kenneth.lionel73@gmail.com, with the 10-05 SHU failover behind it. An email auto-sends only if it clears both of Kenneth's conditions:

1. **It can't read as AI.** It must pass `bin/outbound/human_voice.py` (the cruise gate) and `/slop` with zero hits on the clarity and evidence tells. A fail never auto-sends; it drops back to the manual send pack.
2. **It can't be generic.** Every email names something specific to that recipient, taken from their contact file (their desk, a move they made, something they wrote or said), so the paragraph couldn't be pasted into another recipient's email unchanged. The gate rejects any email whose opening hook appears in another live draft.

## What still binds (carried over from 10-05, plus new terms)

- **Verified addresses only.** A pattern-tier or guessed address never auto-sends.
- **Claims must be true.** Any email holding an unconfirmed claim (`hold_claim` in `send-day/supply.json`) never auto-sends until Kenneth confirms the claim.
- **`os/career/outreach/gate.py` runs on every send**, unchanged.
- **Caps:** Gmail at most 10 auto-sends a day for the first 14 days. The 10-05 throttle hit at ~60/day in bursts, and this stays well under it. SHU keeps its own 15/day cap.
- **Human pacing:** weekdays 09:00–16:00 ET, at least 20 minutes apart, at irregular minutes. Never a burst.
- **One ledger, no double first touch** across both mailboxes. Every send writes a receipt before the click and reconciles against Sent afterwards.
- **Replies go to Kenneth.** There is no automated reply to a reply. A reply asking for a call gets drafted, not sent, until auto-reply (10-21 override) passes its own audit.
- **The morning brief lists every email that went out as Kenneth**: recipient, subject, and the full text.
- **No third-party model** drafts or reads these. Contact data is Class A (§8).
- **Ultron audits the Gmail send path before the first live auto-send** (§6).

## The risk he accepted, stated so it isn't lost

Cold email has so far underperformed LinkedIn by a wide margin (0/66 cold email vs 89/213 LinkedIn opens, per the connect-path layer). On 10-05, Google throttled this same Gmail account for everything, including personal mail, after a burst of templated sends. The caps and pacing exist because of that. Recruiting season is the worst time to lose the mailbox.

## Kill condition

**Kill condition:** any Google or Microsoft sending restriction or warning, a bounce rate above 5% over the first 40 auto-sends, any auto-sent email later found to fail either of Kenneth's two conditions, or 0 replies after 60 auto-sends to verified addresses. Any one of these reverts S&T to the manual send pack the same day.
**Kill check:** 2026-11-09

## Implementation

OUTCRY owns the lane, and ANVIL builds the send path and its gate checks. Ultron audits before go-live. Nothing auto-sends until that audit lands; until then the manual send pack (`areas/network/outbox/send-day/SEND.html`) stays the path.
