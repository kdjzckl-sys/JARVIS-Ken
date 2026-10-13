# Founder launch kit: MUSTER + WARRANT

Owner: forge (ANVIL). Built 2026-10-13 under `decisions/2026-10-13-warrant-muster-distribution-first.md`. Desk work only: no account was created, nothing was posted, sent, followed, DMed or signed up for, and no render was started.

## Start here

1. `14-DAY-PLAN.md`: the one-time setup (about 45 minutes) and the calendar.
2. `X-ACCOUNT-KIT.md`: the X account, handle ranking, bio, banner, pinned thread.
3. `capture/CAPTURE-SPEC.md`: the two Tally forms, the tagged links, the staged founder hub.
4. `days/day-01.md` to `days/day-14.md`: one 20-minute session each.
5. `MEASURE.md`: what to log daily and how 2026-10-28 is read.

## Layout

| Path | What |
|---|---|
| `content.py` | Every postable word, in one place. Edit copy here only. |
| `build_days.py` | Generates `days/`, `links.md`, `14-DAY-PLAN.md`, `X-ACCOUNT-KIT.md`, `REELS.md`, `checks/CHECKS.md`. Refuses to build if the gate fails. |
| `checks/gate.py` | Slop score must be 0.0 on every piece (bin/slop/score.py), X posts within 280, bio within 160, banned-claim scan for both ventures, "Not investment advice." on every company-naming MUSTER piece. Report: `checks/gate-report.md`. |
| `checks/recheck.py`, `checks/recheck_gd.py` | Fresh first-party re-checks of every number not already in `../2026-10-13/VERIFY.md` (USAspending, SEC XBRL, CISA KEV). Results in the `.json` files beside them. |
| `assets/render.py` | Renders every image (X banner and chart, MUSTER cards, WARRANT carousels) with measured layout and containment asserts. Output in `assets/out/`. `assets/proof.py` makes a review sheet (delete it after use). |
| `capture/` | Form spec, `hub/index.html` (static, staged), `set_form_ids.py` (fills the real Tally ids into this folder's files). |
| `reels/` | `queue.json`, `render-queue.ps1` (shares the global reel mutex; queued, not run), `cd-muster.props.json` (R4). |
| `log/` | The five CSVs Kenneth fills (codes only, no names or emails) and `score.py` (the GO/KILL read; `--selftest` passes). |

## Rebuild after a copy edit

```
py -I C:/Users/lionelke/Downloads/JARVIS/os/forge/distribution/founder-launch/checks/gate.py --fails
py -I C:/Users/lionelke/Downloads/JARVIS/os/forge/distribution/founder-launch/build_days.py
```

If an edit changes a number on an image, re-run `assets/render.py` only when C: has at least 2 GB free and RAM at least 1,200 MB.
