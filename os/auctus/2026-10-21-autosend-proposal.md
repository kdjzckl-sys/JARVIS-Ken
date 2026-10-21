# Proposal: extend "draft-only" to scheduled auto-send — email channel ONLY

**Date:** 2026-10-21
**From:** TORQUE (on Kenneth's instruction in chat: "i want to change the rule of draft only to draft and send automatically")
**Status:** STAGED — needs Kenneth's ratification (hard-rule change → /board or a filed decision; JARVIS files it)

## What Kenneth asked

Change the standing rule "every channel agent drafts; the send verb is Kenneth's" to draft-and-auto-send.

## TORQUE's position: split by channel

### 1. Email — YES, and most of it is already ratified

- decisions/2026-09-28-auctus-email-auto-send.md already ratified auto-send through the send gate.
- Infrastructure is live as of 10-20: SPF + DKIM + DMARC verified, kenneth-auctus profile signed in, send_gate provenance fixed (ANVIL), physical_address set, first 7 live sends confirmed in Gmail Sent.
- The only remaining manual step is Kenneth running `auctus_autosend.py run --live`.
- **The actual change requested:** a scheduled task runs `auctus_autosend.py run --live` daily (weekdays, inside warm-up cap).
- Guardrails that stay regardless:
  - daily_cap 10 until the 10-29 deliverability review; raises are Kenneth's.
  - send_gate provenance (verified addresses only), human_voice pass, DO-NOT-SEND holds respected.
  - lambo owns replies; a reply freezes the lead out of the outbound window.
  - Reconcile against Gmail Sent is the receipt (the ConnectionClosedError false-fail is known).
  - Kill switch: any bounce rate >5% in a day or a blacklist hit pauses the task; Kenneth restarts it.
- Needs before install: ANVIL installs the scheduled task (bin/loops is operational surface; TORQUE drafts, ANVIL installs); ultron should eyeball the task definition since it holds a send verb.

### 2. LinkedIn — NO, and TORQUE recommends it stays NO permanently

- No API exists for invites, DMs, or comments. "Auto-send" = scripting the logged-in session = account-ban risk.
- This is the kernel's standing rule (CLAUDE.md §6) and the brief wall on every apex/extro task. Losing the LinkedIn account kills the highest-performing opener channel (LinkedIn-opened 89/213 vs cold email 0/66).
- Not an approval question — a survival question. TORQUE will keep refusing LinkedIn automation even if a blanket auto-send is ratified; an explicit carve-out would need its own board decision over TORQUE's written dissent.

### 3. SMS (spark) — NO

- TCPA consent gate; spark is follow-up-only with logged consent. Auto-send is legal exposure, not convenience.

## Decision asked of Kenneth

Ratify ONLY: "The ratified 2026-09-28 email auto-send may run on a schedule (daily weekday run of auctus_autosend.py --live inside the warm-up cap), installed by ANVIL after ultron review."

LinkedIn and SMS stay draft-only / manual-send. If Kenneth wants those changed anyway, that goes to /board with this file as TORQUE's dissent.
