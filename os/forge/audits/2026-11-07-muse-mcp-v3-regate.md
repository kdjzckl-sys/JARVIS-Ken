---
agent: ultron
mode: audit
surface: jarvis
date: 2026-11-07
scope: Re-gate of Muse bridge v3 (os/forge/muse-mcp/server.py) after ANVIL's 2026-11-07 fix pass; diff vs d757a3dd + muse-drafter.agent.md + two routed briefs
status: IN PROGRESS
---

# Muse bridge v3: re-gate after fix pass, 2026-11-07

## Could not resolve
PENDING

## Pins (computed by ultron from disk, sha256sum)
| File | sha256 | Lines | Matches ANVIL's brief |
|---|---|---|---|
| server.py | afbac7babc4feadbc921c4951e581cf2974345f4a4e525003f96136b9f4dc76a | 2007 | yes |
| scope.json | f97e5487965269ca2edfb792a7e11ee6cb22d93b10eac857059395f5cae789a3 | 9 | yes |
| muse-drafter.agent.md | f0c06328b8152a412c15f6eceae8304e55cc25647de87a095491babc120aca3c | 44 | yes |
| test_server.py | 177bb3ff9f4451a9cc462463f634eb1ec7b7b510198e116392e80c6df9ca4d80 | | yes |
| e2e_fake_muse.py | cf07f2768337fbcc74b88e967931285ec614ce480ac5ba1ce1fa55dec3a134c1 | | yes |
| mutants.py | 2e42c2c304602f200087a2174f7002bc8af06c0e37abc9f07309bf03d9ea0596 | | yes |

## Rulings
| Id | Original sev | Ruling | Evidence |
|---|---|---|---|
| D-1 | | PENDING | |
| G-1 | | PENDING | |
| A-1 | | PENDING | |
| A-2 | | PENDING | |
| A-3 | | PENDING | |
| B-1 | P3 | CLOSED | `server.py:1572`: a non-search block now returns the fixed string `blocked by the egress filter`. The rule ids go only to `info["blocked"]`, the audit line (`:1564`). A search block still maps to `No results.` (`:1568`). No other response path carries a rule id. |
| C-1 | P3 | CLOSED | `denied()` `:121-135` now checks every component of the lowercased repo-relative path. All three callers go through it: `resolve_note` (requested and real path, `:300`, `:313`), `iter_scope_files` (`:338`, which feeds list and search) and `load_scope` (`:279`). None of the 4 scope roots has a component that contains a deny part, so nothing in scope today is newly refused. |
| C-2 | P3 | CLOSED | `DENY_EXACT` `:108`, exact match on the normalized path `:124`. `load_scope` refuses a scope that lists either file. Both files are already outside every scope root, so this is defense in depth, as ranked. |
| D-2 | | PENDING | |
| D-3 | | PENDING | |
| E-1 | | PENDING | |
| F-1 | P3 | CLOSED | `audit_args` `:1435-1438`: non-object `arguments` (a string or a list) are audited as `<N chars, not an object>`. `run_channel_tool` still refuses them (`:1490`). For an object, channel tools redact `code` and log lengths. Only `tool` and `method` are logged verbatim, and Muse would have to put relayed text in the tool name for that to matter. |
| F-2 | | PENDING | |
| F-3 | | PENDING | |
| LK (state-lock fix) | n/a | PENDING | |
| New issues | | PENDING | |

## ANVIL's open questions
PENDING

## Test run
PENDING
