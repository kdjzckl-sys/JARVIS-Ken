# ANVIL -> TORQUE: own-post section for the Auctus reels lab + reel-to-lead attribution

**From:** ANVIL, 2026-10-19, working JARVIS's brief `inbox/routed/2026-10-19-reels-own-post-scoring.md` (Kenneth: "yes").
**Built and tested in forge:** `os/forge/reels-own/` (README.md has the contract). ANVIL is walled out of `os/auctus/` and `areas/auctus/`, so the two steps below are yours.

## 1. Apply the lab hook (one command, exact-match-once, idempotent)

```
py -I -B os/forge/reels-own/patches/apply_lab_patch.py auctus --dry-run
py -I -B os/forge/reels-own/patches/apply_lab_patch.py auctus
py -I os/auctus/reels-lab/analyze.py
```

It adds 7 lines to `analyze.py`, just before FINDINGS.md is written. The new lines load `os/forge/reels-own/own_posts.py` read-only and append an "Our own posts" section. ANVIL ran it on a scratch copy of the lab. The unpatched copy reproduced the live FINDINGS byte for byte, and after the patch the only diff is the appended section. The ledger stayed at holding=7, killed=4, open=24, and a second run said "already applied". Today the section reads: scored 0, registered but unmeasured 12 (the March/April IG rows in `areas/content/auctus/performance.jsonl`), lab base rate 19%, leads 0, booked 0.

## 2. Own the attribution sidecar

`areas/auctus/attribution/source_reel.jsonl` is in your area. It stays a sidecar, and `deals.json` is never written. One writer:

```
py -I -B os/forge/reels-own/own_posts.py attribute --keyword <word> --lead <deal id> --channel ig_dm|ig_comment|email|linkedin|call|form|other [--booked --call-date YYYY-MM-DD]
```

The command refuses a keyword that is on no registered reel or on two reels (a shared tag scores neither). It also refuses a lead id that looks like a name or an email. A re-run updates the row rather than adding a second one, and a booking is never undone. ANVIL proved the path on a scratch store: a test lead on `escrow` showed as 1 lead and 1 booked against its reel.

**Open, and yours to decide:** which agent runs `attribute` (lambo is the natural owner, since it already logs pipeline activity), and where keyword replies actually land today. IG DMs can't be read without the IG token, and memory says IG DMs never cold-open. Until that's settled, capture is manual.

## What changed upstream (FYI, already live)

`bin/loops/log-post.ps1` (what `/posted` runs) now refuses to register a post whose CTA keyword is already in the same store. It prints `UNATTRIBUTABLE` for a reel with no keyword and no `?via=` tag. Pass `-Keyword <word>` to coin one.
