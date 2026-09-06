---
description: Run the outreach SOP end to end — instrument first, then send under the gate; Kenneth's only decision is which presentation fits a booked prospect.
---

# /outreach [run | status | fit <deal> | unblock]

The daily execution of `docs/outreach-sop.md`. It does the whole motion — measure, top up drafts, authorize a capped batch, capture replies, card the booked deals — and stops at exactly one human decision: which presentation fits. Everything upstream of the send verb is ungated by design; the send verb itself is gated structurally by `bin/outbound/send_gate.py`, not by asking an agent nicely. If the argument is empty, default to `run`. Never ask Kenneth which leads to work — the queue already ranks them.

## Read

1. `compass.md` then `memory.md` then today's daily note.
2. `docs/outreach-sop.md` — the doctrine. §3 (the five preconditions) and §9 (failure modes) before changing anything.
3. `areas/auctus/state.md` — the north star is qualified calls booked/week, and the ramp it is measured against.
4. `bin/outbound/README.md` — what the gate enforces and what it refuses. Do not re-derive it here.
5. `bin/sop/presentations.json` — the library. Its `_source` line names the page it was lifted from; if the site has changed, the library is stale.

## Steps

1. **Instrument before anything else.** This is Class C, free, and it decides whether the rest of the run is even possible:

   ```bash
   python bin/sop/measure.py outreach-to-booked-appointment
   ```

   Exit 1 means BLOCKED or BREAK. Report the failing preconditions with their unblock commands and **stop** — do not draft into a blocked gate. A run that cannot send must not report success.

2. **Top up the draft queue only if it is short.** Below 25 live drafts in `areas/auctus/cruise/drafts/`, **dispatch the `cruise` subagent** to draft against the top of the queue. State the bar in the dispatch: verified mailboxes only, the dated entry signal as the opener, the CAN-SPAM postal address and an opt-out line in every body. Above 25, skip — more drafts is not the constraint and has not been since June.

3. **Authorize a capped batch.** Build the outbox, then run the gate. It authorizes; it does not transmit:

   ```bash
   python bin/outbound/send_gate.py authorize --outbox <batch.json> --live
   python bin/outbound/send_gmail.py --authorized <batch.authorized.json> --live
   ```

   The daily cap is 25 and it is a behavioural ceiling, not a quota — 25/day of real personalization reads as a person working a list; 200/day reads as a tool, on a consumer Gmail account with no throwaway domain to absorb the damage.

4. **Capture replies.** Poll the sending mailbox, match each reply to the verified lead store, and log it. **Dispatch the `lambo` subagent** to triage — a reply moves the lead out of the outbound window and lambo owns it from there. A reply is the only tier-1 intent signal that is not an inference; if it does not reach the log, the intent layer stays 100% inference.

5. **Card every booked deal.** Class C, no model:

   ```bash
   python bin/sop/fit.py --stage meeting
   ```

   Present the ranked card. Do not editorialize it and do not pick for him — surface `LOW CONFIDENCE` and `NO FIT COMPUTABLE` verbatim when they fire, because both are findings about the record, not tool failures.

6. **Record the choice** once Kenneth names one: `python bin/sop/fit.py "<deal>" --choose <id>`. An override against the ranking is the most valuable row in the file — a pattern of them means the triggers in `presentations.json` are wrong, and that is the only learning signal this SOP produces that is not starved.

7. **Log the outcome, not the booking.** After the call, append held / no-show / rescheduled to `areas/auctus/lambo/appointments.jsonl`. Report the count of held appointments — never the count booked. Then hand off: tell Kenneth the new instrument line and what moved.

## Rules

- HARD: nothing auto-sends outside the gate. `send_gate.py` decides and `send_gmail.py` transmits only what the gate wrote; the Gmail and Outlook send verbs are denied project-wide in `.claude/settings.json`. Never route around either. Never wire an auto-send.
- **Report held, not booked.** SDR-booked outbound holds at 55–65%, so "booked" overstates the funnel by ~40%. The north star is a call that happened.
- **Never cite a proof block marked unavailable.** Auctus has one closed deal and its record is currently contested. Run the mechanism demo — the live pipeline, the verification gate, what the gate throws away. An unresolved win is a fabrication risk, not a proof point.
- **Only `verified` sends.** A pattern-matched address is not a cheap verified one. 28% of the store was inferred patterns at last count; a batch across them bounces past cruise's own 3% at-risk threshold and kills the sending mailbox before a single reply.
- No headless-scheduled LinkedIn actions — account risk. apex drafts; Kenneth sends in-session via extro.
- **Fix the record, don't work around it.** If `measure.py` reports a store disagreement or a self-contradicting record, resolve it before sending. Two stores agreeing on a wrong value is not agreement.
- This command does not hold task state or chase follow-ups — that's `/front-door` and `/pipeline-rollup`. JARVIS is not a task manager.
