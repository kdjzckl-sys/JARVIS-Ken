---
agent: ultron
mode: audit
surface: alt-ego
date: 2026-11-04
scope: Alt.-Ego- branch fix/code-issuance-2026-11-04 (02c639d, d8b6043, 6bd07d2 on base bf11507), worktree altego-wt/otp, unpushed, read-only
p0_count: PENDING
p1_count: PENDING
p2_count: PENDING
p3_count: PENDING
vision_topics: PENDING
top_finding: PENDING
---

# Alt. Ego: code-issuance gate (02c639d / d8b6043 / 6bd07d2) — 2026-11-04 (written 11-05)

Requested by PRISM (os/altego/routed/2026-11-04-code-issuance-cap-for-gate.md) via ANVIL (os/forge/routed/2026-11-04-ultron-altego-code-issuance-gate.md).
Builds on os/forge/audits/2026-11-04-altego-p3-3-ruling.md and os/forge/audits/2026-11-02-altego-email-code-regate.md.

## Verdict

- (a) push 02c639d alone: PENDING
- (b) push through d8b6043: PENDING
- 90-day purge deviation: PENDING
- 6bd07d2 read: PENDING
- P3-3 closes with path A: PENDING

## Gate rows

| # | Item | Status | Ruling |
|---|---|---|---|
| 1.1 | 02c639d: `canDeliver` == `/config` email condition | PENDING | |
| 1.2 | 02c639d: fails closed when NODE_ENV unset on Render | PENDING | |
| 1.3 | 02c639d: expire-on-send-failure race vs in-flight verify | PENDING | |
| 1.4 | 02c639d: housekeeping + mint ordering leave no live row | PENDING | |
| 1.5 | 02c639d: path A SQL (`lower($1)` reserve + refund) | PENDING | |
| 1.6 | 02c639d: T9a/T9b exercise the real route SQL | PENDING | |
| 1.7 | P3-3 closes with path A in (prod C.UTF-8 builtin facts) | PENDING | |
| 2.1 | d8b6043: `'fail ' \|\| lower(address)` key cannot collide with address key or `'*'` | PENDING | |
| 2.2 | d8b6043: upsert atomic, reserved before evaluation | PENDING | |
| 2.3 | d8b6043: hourly-refused attempt adds nothing | PENDING | |
| 2.4 | d8b6043: past 100, byte-identical to wrong-code 401 (no oracle) | PENDING | |
| 2.5 | d8b6043: every success path resets (code, link, Google) | PENDING | |
| 2.6 | d8b6043: failed clear leaves count standing | PENDING | |
| 2.7 | d8b6043: account deletion removes the row | PENDING | |
| 2.8 | d8b6043: warn line holds no address or code | PENDING | |
| 2.9 | d8b6043: 90-day quiet purge deviation ruling | PENDING | |
| 3.1 | 6bd07d2: render.yaml NODE_VERSION 20 -> 24 | PENDING | |
| 4.1 | Tests: run on loopback / read harness | PENDING | |

## Findings

PENDING

## Not checked

PENDING

## Ledger lines (for areas/learning/security-ledger.md — parent appends; outside this seat's walls if so)

PENDING

## For Vision

PENDING
