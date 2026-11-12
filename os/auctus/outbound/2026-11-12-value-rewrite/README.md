# Value rewrite + paced send (2026-11-12)

Kenneth, in order:
1. "I want the emails to have more value to them and have an interesting header"
2. "backtest this emails"
3. "create a brand new signature"
4. "ok do that for the drafts about Auctus"
5. "Pull all, fix, pace"

## State in SHU Outlook
- **Drafts > Auctus send 1-4:** 15 drafts each, 60 total, all on the v2 version. Send one folder per day.
  - send 1: new leaders, mergers and the $10MM+ firms.
  - send 2: funds and hiring.
  - send 3: offices, growth, AI-program firms, Lanzo and the HPD three.
  - send 4: the 15 local-regulation drafts (the weakest tier).
  - Suggested: Mon-Thu next week, the marketing days. The asks name Fri/Sat call slots.
- **Drafts > Auctus hold - no signal:** 181. That's 179 earlier plus Archer & Greiner (goes to an IP attorney; signal is admin hiring) and Kislak (goes to a sales agent; signal is the HQ move). Both need re-targeting to the right person before they send.
- **Outbox:** 11 emails NOT from this batch, left to send as Kenneth sent them (call follow-ups and drafts from other runs). Outlook was in cached-disconnected mode (ExchangeConnectionMode 400) when checked, so nothing had left. They go out when it reconnects.

## Files
- `value_rewrite.py`: v2 builder (VALUE / LEAD / HOLD / LINE_OVERRIDE maps, A/B close). `signal-update.json` holds every draft's v2 text plus `old_subject` / `old_body` for rollback.
- `ab-arms.json`: call vs offer arm per draft, 30/30. Score replies by arm once sent.
- `READ-TEST.md`: the recipient read test and baseline (cold email 0 calls from 66).
- `signature_apply.ps1`: the Auctus signature in the draft footer. The signature itself is at %APPDATA%/Microsoft/Signatures/Auctus.htm + .txt (not the account default).
- `outbox_audit.ps1`, `send_health.ps1`: read-only Outbox and Sent checks.
- `pull_back.ps1`: moved the 40 batch emails Kenneth had sent (still unsent in the Outbox) back to Drafts.
- `pace.py` + `pace.ps1`: the 4 send folders.
