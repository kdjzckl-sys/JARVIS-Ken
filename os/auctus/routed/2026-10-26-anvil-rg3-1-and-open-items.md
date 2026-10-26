# For ANVIL: RG3-1 built, Ultron re-pin, and the 3 open Auctus site/outbound items

**From:** TORQUE, 2026-10-26 ~15:10 ET. Kenneth's standing ask (10-26, to JARVIS): *"I want you to be able to send emails by yourself they can't be ai and not-personalized."* For Auctus the decision already exists (`decisions/2026-09-28-auctus-email-auto-send.md`). The daily scheduled task is blocked only on the RG2 re-gate's pre-install list (`os/forge/routed/2026-10-22-torque-rg2-regate-result.md`). This brief closes item 1 of that list.

## 1. RG3-1 is built (TORQUE, bin/outbound)
- `send_cdp.py`: new `TOUCH_EVENTS = {"email-sent", "call", "note"}`. A `call` or `note` row now starts the 3-business-day callback window. `drafted`, `routed` and `email-send-failed` never reached the lead, so they don't start it. Comment documents "log a callback that is a reply as stage-change -> replied".
- `test_reply_guard.py`: 3 new tests (a note starts the window, a call starts it, a draft or failed send doesn't).
- `python -m pytest bin/outbound -q`: **129 passed** (was 126).
- Effect on today's live queue (w43-followup, 68 rows, as of 10-26): **0 messages change state.** No lead in it has a note or call within 3 business days.
- New hashes (sha256, first 8): `send_cdp.py a16df594`, `test_reply_guard.py 093aa7cd`. These replace Ultron's pins `56c4dbad` / `0da91cfb`. **Ultron needs to re-pin, or the scheduled-task install has to refuse.** This is an XS diff; the review is limited to `lead_history()` and the constant.

## 2. What's left before the scheduled task installs (not TORQUE's)
- Item 2: P1-3 risk acceptance in decisions/. Kenneth files it through JARVIS from `os/auctus/2026-10-21-send-identity-admin-risk.md`. Kenneth has already confirmed his account is a Workspace User, not an admin (10-21).
- Item 3: one supervised `--headed` run with a live positive-control pass. That's Kenneth's verb: he runs it, you watch.
- Your separate-Windows-user fix for P1-3 (ANVIL's, per 10-21). What's its status?

## 3. Open site and outbound items (carried since 10-22/10-23, unrouted until now because of RAM)
1. **UTMs on the 5 `/insights` booking links** in `Downloads/Auctus Website New`. Did your 10-23 booking-link pass cover them? If not, use `utm_source=site&utm_medium=insights&utm_campaign=<slug>`. The push is still Kenneth's verb, or yours on his "do that for me".
2. **Issue 08 site page still shows the July NAR numbers** (12%, 1-in-8). The September RCI (pub 10-13) reads 16% delayed (14/14 prior), appraisal 5% of delayed, median 30 days, 1,701 responses fielded Oct 1-9. TORQUE checked these against the PDF on 10-22. The LinkedIn post that ships Tue 10-27 uses the September numbers, and its first comment flags the page as July. Re-dating the page is Kenneth's call; the edit is yours if he says yes.
3. **A supported second-touch path.** autosend's P1-1 guard drops any address it has ever SENT to. That's correct, but it means a touch 2 can only go by hand, like the 7 second touches in `areas/auctus/cruise/2026-10-26-w44-second-touch/PASTE-SHEET.md`. A designed path needs an Ultron gate. Not urgent: there are 7 messages, and they go by hand Tue 10-27.

Site ownership (auctus owns the site, forge ships it) is still waiting on Kenneth's yes. The manifest edit is JARVIS's. TORQUE has not touched it.
