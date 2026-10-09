# 2026-10-09: Alt. Ego's founder reels post on Kenneth's personal account

**Decided by:** Kenneth, directly, in the JARVIS session on 2026-10-09: "personal account for founder reels". He did not convene `/board`, since this can be reversed within a week.

**Supersedes:** one line of `decisions/2026-10-08-altego-unflinching-and-three-lane-daily.md`: "All three lanes post on @altdotego unless Kenneth says otherwise." Kenneth has now said otherwise for the founder lane. The rest of that decision stands: unflinching register, three reels a day, one per lane, slot rotation, fixed-age metrics, Kenneth posts every reel by hand.

## The call

- **Founder-led reels** post on Kenneth's personal Instagram, tagged `?via=kenneth-ep<N>`, where N is the episode number said on camera. The `kenneth` source is already on the site allowlist.
- **D2C and meme reels** stay on @altdotego, tagged `?via=altdotego-ep<N>`.
- `os/altego/cadence/config.json` now carries `lane_accounts` and `lane_via_source`, so `daily.py post --lane founder` files the reel under @kenneth by default. It refuses to run without `--via kenneth-ep<N>`, so the tag always matches the episode on camera.

## Why

- **Founder on camera ran about 3x on person-led accounts.** H12 in the reels lab: 3.09x vs 1.02x, n=113 vs 66, 20 accounts, P=0.017. A face on the cover of a person-led account ran 3.22x vs 1.06x. A brand account with 7 followers isn't a person-led account.
- **This was the recommendation in the 10-08 decision page.** `os/altego/marketing/2026-10-08-DECISION-visual-default-vs-data.md`: founder on camera, on the personal account.
- All of this is external data. Alt. Ego still has 0 posts of its own.

## What it costs

**The founder lane can no longer be compared with the other two as a format.** Founder views vs meme or D2C views now also measure Kenneth's account against @altdotego. So:

- `daily.py readout` labels founder-vs-meme and founder-vs-D2C as CROSS-ACCOUNT. It never counts them toward a verdict, and it skips the three-way Friedman test while the lanes span accounts.
- The format test that survives is D2C vs meme on @altdotego. The founder lane is judged against its own trend and its own `?via=` starts.

## Kill condition, restated (replaces (b) and (c) of the 10-08 decision; (a) is unchanged)

- (a) Unchanged: fewer than 34 of the 42 planned reels posted in the first 14 days. Then the cadence drops to the lanes that were actually kept.
- (b) A lane's 72h views trail **every same-account lane** with P(direction) ≥ 0.90 across at least 10 paired days. Then that lane is cut or reworked. In practice this is D2C vs meme. The founder lane has no same-account rival, so (b) can't cut it.
- (c) On **every** account, median 72h views are flat or falling from week 1 to week 2, with zero `?via=` intake starts across all lanes. Then the cadence is cut back to STRATEGY v2's 7 a week.

Each is read with `python -I os/altego/cadence/daily.py readout`, which now computes (b) and (c) this way.

**Kill condition:** at the 14-day read, (a), the same-account (b) or the every-account (c) above prints HIT in `daily.py readout`.
**Kill check:** 2026-10-25

## Blockers this adds

- **Kenneth's personal Instagram must be a Professional (Creator) account,** or there are no per-reel insights to record. This is the same blocker as @altdotego.
- **The founder lane's `?via=` links count nobody until the web deploy ships** (`integ/gtm-2026-10-08`, fast-forward plus Render Manual Deploy). Same gate as the other two lanes.
