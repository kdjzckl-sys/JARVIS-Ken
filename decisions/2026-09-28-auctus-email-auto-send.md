# 2026-09-28 — Auctus cold email may auto-send; the one content rule is "can't read like AI"

**Decided by:** Kenneth, directly (2026-09-28, in session). Not convened at `/board`. It is his call to make, and this file records it.
**Supersedes:** the "NEVER auto-sends / every send waits on approval" rule for **cruise (Auctus cold email) only**.

## The call

Auctus cold email may go out without per-message approval from Kenneth. His words: *"change the rule to auto send is acceptable, it can't read like ai thats the only rule."* The sending mailbox is **kenneth.lionel73@gmail.com**, driven through the browser-use Chrome profile over CDP. There is no app password.

## Why

A census on 2026-09-28 found that automated outbound had produced **397 drafts and 0 sends**. Every one of the 6 send-gate decisions was REFUSED or DENY_ALL. All 3 deals that advanced (Stanton, Brown Harris Stevens, EFK) were moved by Kenneth by hand. The binding constraint was the approval step, not drafting volume or model quality. A learning layer has nothing to learn from until messages go out.

## What still binds (these are law and account safety, not style)

- **CAN-SPAM:** a physical postal address and a working opt-out in every message; opt-outs honored. `gate.config.json → physical_address` is still `null`, so the gate denies everything until Kenneth sets it (a PO box is fine).
- **Provenance and suppression:** send only to verified lead-store addresses, never to guessed patterns or suppressed recipients (`send_gate.py`, unchanged).
- **Daily cap of 25:** protects a personal Gmail account from suspension.
- **Human pacing:** weekdays 08:30–17:30 ET only, with 45–150s jittered gaps (`send_cdp.py`).

## The content rule, made checkable

`bin/outbound/human_voice.py` is Class C and deterministic, wired into `send_gate.py` for the Auctus lane. It denies:
- dash pauses and markdown;
- the vendored slop lexicon's AI-tell families;
- template openers and closers;
- the shared "Auctus builds…" pitch and the vague "Worth 15 minutes" ask;
- bodies over 120 words; subjects over 7 words, in Title Case, or with a colon;
- any message where more than 30% of its 5-word phrases also appear in other messages in the same batch.

Calibration on 2026-09-28: the check **denies all 65 existing cruise drafts**, and a plain hand-written control passes. Cruise's drafting has to change for anything to send, and that is intended.

## Out of scope

- **LinkedIn and other social (apex):** stays manual. There is no API, and the account-ban risk (CLAUDE.md §6) is a different risk from email.
- **Text (spark), referrals (paddock):** unchanged.
- **hermes-mail (inbox triage):** stays draft-only; it never sends.

## Pipeline

cruise writes a structured outbox (no footer) → `bin/outbound/auctus_autosend.py run` adds the compliance footer and drops anyone already emailed, replied or suppressed → `send_gate.py authorize --live` → `send_cdp.py --live` (account check, per-message To and subject check, Sent-folder reconcile) → an `email-sent` row in `areas/auctus/lambo/log.csv`. `auctus_autosend.py replies` logs `replied` rows and suppresses opt-outs.

Still to do: Ultron has not audited `send_cdp.py`. It drives a logged-in Chrome with recipients that came from the web, which is the lethal-trifecta shape, and CLAUDE.md §6 routes that to Ultron.

**Kill condition:** hard-bounce rate above 3%, any spam complaint or Google account warning, or **0 replies after 200 sends**. Any of these puts `bin/outbound/KILLSWITCH` down and the lane goes back to drafts.
**Kill check:** 2026-10-26
