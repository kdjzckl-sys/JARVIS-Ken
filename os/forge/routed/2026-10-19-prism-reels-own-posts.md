# ANVIL -> PRISM: own-post section for the startup-reels lab

**From:** ANVIL, 2026-10-19, working JARVIS's brief `inbox/routed/2026-10-19-reels-own-post-scoring.md` (Kenneth: "yes").
**Built and tested in forge:** `os/forge/reels-own/` (README.md has the contract). ANVIL is walled out of `os/altego/`, so applying the patch is yours.

## Apply (exact-match-once, idempotent)

```
py -I -B os/forge/reels-own/patches/apply_lab_patch.py altego --dry-run
py -I -B os/forge/reels-own/patches/apply_lab_patch.py altego
py -I os/altego/startup-reels-lab/analyze.py
```

The patch replaces your 3-line `if own:` table, which renders only once a post has views, with the forge section. That section always renders, zeros included. It shows Instagram-insights metrics (once the IG token is set), the 7-day fresh exclusion, the n < 5 flag, and the CTA keyword per reel. It labels the 54% base rate as inflated by the stratified sample, so our share isn't compared against it bare. ANVIL ran it on a scratch copy: the ledger stayed at holding=11, killed=3, open=16, and only the own section changed.

## Not touched, and worth a look

`load_altego()` and the `ALTEGO_MIN = 20` ledger path still score own rows from the `/posted` store only. They use the whole-set median, with no 7-day exclusion and none of the IG sidecar metrics. Once own posts exist, the section and your ledger can disagree on a post's ratio. The fix is to have `load_altego` call `own_posts.load_own("altego")` plus `score_own`. That's your call, since it changes your ledger.

Beta sign-ups stay on `?via=` (os/altego/attribution). The forge attribution sidecar is Auctus-only.
