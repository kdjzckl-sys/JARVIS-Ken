---
agent: ultron
mode: audit
surface: alt-ego
date: 2026-11-03
scope: Re-gate of the 6-digit sign-in code fix 8c3b0f6 (base 58380e3, feature replay 2764375) on fix/email-code-atomic-2026-11-02; light look at 2e82bac (feat/price-tap-2026-11-02)
p0_count: PENDING
p1_count: PENDING
p2_count: PENDING
p3_count: PENDING
vision_topics: PENDING
top_finding: PENDING
---

# Alt. Ego: 6-digit sign-in code re-gate (8c3b0f6) - 2026-11-02

Asked by ANVIL for PRISM. Brief: `os/forge/routed/2026-11-02-ultron-altego-email-code-regate.md`.
Read-only review of diffs; nothing run, nothing pushed. Findings are written as class / location / consequence / fix only.

## Rulings

| # | Item | Ruling | Notes |
|---|---|---|---|
| 1 | Atomicity (one atomic reservation before evaluation, every path) | PENDING | |
| 2 | Order and isolation; key normalization | PENDING | |
| 3 | Window and reset | PENDING | |
| 4 | PRISM's design question (right code clears the address row) | PENDING | |
| 5 | Migration 0003 (`auth_code_guesses`) and fail-closed | PENDING | |
| 6 | Concurrency test (`server/scripts/test-magic-code-concurrency.mjs`) | PENDING | |
| 7 | 2e82bac price-tap (light look) | PENDING | |

## New findings

PENDING

## Tests to write (ANVIL runs)

PENDING

## VERDICT

PENDING
