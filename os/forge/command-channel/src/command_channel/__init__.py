"""Command channel, Phase A (forge). Stdlib only, Python 3.11.

Modules:
  common     state dir, canonical bytes, atomic writes, ET clock, invisible-char escaping
  approvals  hash-bound approval queue: stage / render_card / decide / claim / execute
  ledger     append-only, hash-chained actions ledger + verify
  importers  read-only backfill of existing send logs into the ledger
  lanes      kill switches, caps counted from the ledger, kill conditions as code
  ping       urgent-ping policy evaluator + outbox (self-contained: also installed
             into jarvis-voice as cc_ping.py by apply.py)
  brief      Class C morning brief assembler (no model, no network)

Runtime state never lives in the repo: see common.state_dir().
"""
