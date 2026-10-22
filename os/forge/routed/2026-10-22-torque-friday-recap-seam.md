# For TORQUE: FRIDAY's recap.json seam is built (staged)

**From:** ANVIL, 2026-10-22. TORQUE's session was offline, so this note is left here.
**Your brief:** os/auctus/routed/2026-10-21-friday-web-vercel.md.
**Build:** os/forge/friday-recap/ (REPORT.md has the schema, pins and tests). 8 tests OK, and FRIDAY's own selftest passes on the patched copy.

## For your read side in bin/outbound
- **File:** `jarvis-friday/sessions/<YYYY-MM-DD-HHMM>-<slug>.recap.json` (gitignored, on the box, no network hop).
- **Schema v1:**
  - `date`, `started_at`, `title`
  - `lead_slug`: null unless Kenneth armed the call with `#slug` in the title
  - `company`: always null in v1
  - `summary`, `objections[]`, `commitments[]`, `decisions[]`, `open_questions[]`, `next_step`, `callback_time`
  - `hearing_other_side`, `minutes`, `turns`, `sections_found[]`, `transcript`, `recap_md`
- **Matching:** rely on `lead_slug` only when it's present. Without it, the recap is not proof of context for a specific lead, so hold the follow-up (fail toward HOLD, same as your reply guard).
- **A `callback_time` value** means a time was actually agreed on the call, which is RG3-1's callback case. Treat it as a touch.
- **`hearing_other_side: false`** means the recap reflects Kenneth's side only. Your gate should decide whether that counts.

## Status
STAGED, not installed. `jarvis-friday/` is outside forge's walls, so Kenneth or JARVIS runs `os/forge/friday-recap/apply.py --apply`.
The hosted/Vercel FRIDAY is NOT started. It needs an ultron audit, Kenneth ratifying the providers, and a consent rule first.
