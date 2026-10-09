# Alt. Ego three-lane daily cadence

Decision: `decisions/2026-10-08-altego-unflinching-and-three-lane-daily.md`, with the founder lane moved to Kenneth's personal account by `decisions/2026-10-09-altego-founder-lane-personal-account.md`. Kill check 2026-10-25.

Every day, three reels go out, one per lane: D2C and meme on @altdotego, founder on Kenneth's personal account (@kenneth in the store):

- **d2c:** product-forward. It shows what the read or the app gives you, and ends on a direct CTA to take the free read.
- **meme:** archetype or identity humour, built to be sent to someone.
- **founder:** Kenneth on camera, real voice, face on the cover.

Kenneth posts each one by hand. `daily.py` is Class C: stdlib only, no model call, nothing leaves the box.

## Why the design looks like this

- **One reel per lane per day.** Each day becomes a block, and lanes are compared against the same day's other lanes (paired log-views). The day's algorithm mood, day of week and news cancel out.
- **The slot rotates daily.** The lane order shifts by one each day, so over any 3 days every lane has sat in morning, midday and evening once. Time of day can't pose as a lane effect.
- **Snapshots at fixed ages: 24h, 72h, 7d. 72h is the score.** Reels keep accruing views, so a reel read at 30h and one read at 90h aren't comparable. A snapshot more than ±6h / ±12h / ±24h off target is kept and flagged.
- **Same bars as the reels lab.** Below 5 paired days a lane comparison is "not evidence". It's a lean only at bootstrap P(direction) ≥ 0.90. The Friedman test across all three lanes is reported once there are 5 or more full days.
- **It feeds the lab.** The 72h numbers land on the reel's row in `areas/content/altego/performance.jsonl`. Lane and face labels go to `startup-reels-lab/altego-labels.json`. After 20 measured reels (day 7 at full cadence), `analyze.py` judges every claim on our own posts instead of the external corpus.

## The routine (about 2 minutes per reel, plus a daily metrics pass)

```
python -I os/altego/cadence/daily.py plan                      # which lane goes in which slot today
# post the reel by hand, then:
python -I os/altego/cadence/daily.py post --lane meme --hook "41 hours of research. 0 days started." --duration 17
#   -> prints its tag, e.g. altdotego-ep7: point the bio link and/or a Story link sticker at
#      https://www.alt-ego.org/?via=altdotego-ep7
python -I os/altego/cadence/daily.py due                       # which snapshots are due, with the command filled in
python -I os/altego/cadence/daily.py metrics --id <id> --age 72h --views 1200 --reach 900 --likes 80 --comments 6 --shares 14 --saves 9 --avg-watch 7.2 --follows 3
python -I os/altego/cadence/daily.py metrics --id <id> --age 7d  --views 1500 ... --starts 4
python -I os/altego/cadence/daily.py readout                   # the statistics, plus the kill condition from day 14
```

- **Numbers come from IG insights** on each reel. They need @altdotego to be a Professional (Creator or Business) account. That switch is still open in `areas/alt-ego/state.md`.
- **Starts come from the `?via=` readout:** `node os/altego/attribution/via-readout.mjs`. That only counts once the web deploy is live.
- Leave out any metric you don't have. It's stored as null, never guessed.

## Rules

- **Register every reel through `post` and nothing else.** Don't also use `/posted` or the cockpit's mark-posted for the same reel, or it lands twice in the store.
- **One reel per lane per day.** A second one needs `--allow-second`, because it breaks the pairing.
- **Founder reels are logged as on camera, face on cover.** For a meme or d2c reel with Kenneth's face in it, pass `--face` and/or `--on-camera`.
- **Rows carry `resolver: auto`.** `due` is the reminder for these rows, so `gt-status` doesn't nag with the Auctus `-Calls` command. Instead, the 7d snapshot's `--starts` value becomes the row's `outcome_value`.
- **Accounts per lane (2026-10-09).** `config.json` `lane_accounts` / `lane_via_source` put the founder lane on @kenneth. `post --lane founder` refuses to run without `--via kenneth-ep<N>`, so the tag always matches the episode number said on camera. The readout labels founder-vs-meme and founder-vs-d2c CROSS-ACCOUNT and never counts them toward a verdict. Kill (b) compares only lanes on the same account; (c) reads each account. `--account` still overrides a single post.

## Not built (yet)

- **Pulling insights automatically.** The read-only `instagram_media_insights` tool exists, but `INSTAGRAM_ACCESS_TOKEN` is unset and the connector isn't Ultron-cleared. Until both are done, metrics are entered by hand.
- **A daily-brief line for snapshots that are due.**
