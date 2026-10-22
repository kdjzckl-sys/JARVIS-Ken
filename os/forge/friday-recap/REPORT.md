# FRIDAY recap seam (recap.json for TORQUE): build report

**Build:** ANVIL, 2026-10-22, from TORQUE's brief os/auctus/routed/2026-10-21-friday-web-vercel.md ("the seam TORQUE needs back").
**State:** STAGED. jarvis-friday is unmodified; apply.py has only been dry-run against it. `jarvis-friday/` is outside forge's write walls (forge owns the FRIDAY *venture* but not the code root), so Kenneth or JARVIS applies it.

## What it does
When a session ends, FRIDAY already writes `<base>.transcript.md`, `<base>.meta.json` and `<base>.recap.md` in `jarvis-friday/sessions/` (gitignored). This adds `<base>.recap.json` beside them:
- **Parsing:** it's parsed deterministically from the same recap text. No extra model call, no network, nothing invented. A missing section or a "- none" section comes back empty or null.
- **Writing:** atomic (temp file, then replace). If the JSON write fails, the markdown recap is already saved and the HUD says so.
- **Two new recap sections** in the prompt: "Objections raised" and "Callback time — only if a specific time was actually agreed". The existing "Do not invent commitments" rule stays.
- **Schema v1:**
  - `date`, `started_at`, `title`
  - `lead_slug`: set only from an explicit `#slug` in the meeting title, e.g. arm "Call #acme-roofing"; otherwise null
  - `company`: always null in v1, because a guessed company would let a follow-up through on the wrong lead
  - `summary`, `objections[]`, `commitments[]`, `decisions[]`, `open_questions[]`, `next_step`, `callback_time`
  - `hearing_other_side`, `minutes`, `turns`, `sections_found[]`
  - `transcript`, `recap_md` (sibling filenames)

## Files and pins
| File | sha256 |
|---|---|
| MANIFEST.sha256 | 84e625f427a47e82beb0da154ca4d4500c4b30d6be4bf4dc5b4ee8825e38a7b8 |
| apply.py (not in manifest) | fb48deab778ec26acf656ac226267c1f55cdec60f1c8c88aed67b46204a8b553 |
| src/recap_json.py → jarvis-friday/friday/recap_json.py | 0f3ea4d0227dd59b5726d1167d40c41b7ceff54d297ce0cd121aaffe3a9d967a |
| patches/brain.py.hunks, patches/session.py.hunks | in MANIFEST |
| tests/test_recap_seam.py | 47f979eed8e3072d16704b529e356e5609bb0a13d5a45a6cc04777e258da183f |

## Verification
- `(cd os/forge/friday-recap && ../../../jarvis-voice/.venv/Scripts/python.exe -I -B -m unittest discover -s tests)` gives **8 OK**. The suite applies the build into a temp copy and covers:
  - schema and values; empty sections stay empty; `- none` callback becomes null; no slug without `#`; mic-only flag and item caps;
  - the prompt names both new sections and keeps "Do not invent";
  - a stubbed `Session._write_closeout` writes recap.json beside recap.md with no `.tmp` left behind;
  - **FRIDAY's own selftest.py on the patched copy: all pass.** On the real tree the baseline is 239 passed, 0 failed.
- Real-tree dry-run: both hunks match once and the patched files compile.

## Install (Kenneth or JARVIS)
1. `python -I -B os/forge/friday-recap/apply.py` (dry-run), then `--apply`. Backups are written as `*.pre-friday-recap.bak`.
2. Restart FRIDAY (`run-friday.ps1`), then run `run-friday.ps1` in selftest mode or `selftest.py`.
3. To bind a call to a lead, arm it with a `#lead-slug` in the title.

## Not in this build (the rest of TORQUE's brief)
The hosted/any-device FRIDAY (a web/PWA client on Vercel) is a separate build. Prospect audio and transcripts leaving the box is new Class A egress, so it needs, before anything is designed to ship:
- an ultron audit;
- Kenneth ratifying the STT/LLM providers;
- a recording-consent rule for all-party-consent states.

It isn't started. This seam is the part that unblocks TORQUE's "no context-free follow-ups" rule, and it runs entirely on the box.
