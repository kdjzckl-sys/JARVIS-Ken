# Startup reels lab: sources and data lineage

Collected 2026-10-07 by ferrari. Every number in `corpus.jsonl` comes from public platform metadata pulled with yt-dlp. None of it is estimated. A null means the metadata didn't carry the field.

## Method

1. **Listing.** For each account, `yt-dlp --flat-playlist` lists its 35 most recent posts with view counts (TikTok profile, or the YouTube `/@handle/shorts` tab). `account_median_views_listed` is the median of those 35 posts and is the account's true baseline.
2. **Sample.** From the 35, six posts are picked as a stratified sample: the top 3 by views, the bottom 2 and the median one. This is a contrast design (breakouts against duds inside the same account), not a random sample. See the bias note in `notes.md`.
3. **Per-post metadata.** `yt-dlp -J --skip-download <url>` returns views, likes, comments, duration, upload date, caption (YouTube uses the title), audio track and artist, and the thumbnail URL. TikTok follower counts are read from `"followerCount"` in the public profile HTML. YouTube subscriber counts come from yt-dlp's `channel_follower_count`.
4. **Labels.** Each post's cover frame (thumbnail) was viewed on a six-up contact sheet and labeled by hand, together with its caption. Fields: `face_in_first_second`, `hook_type`, `hook_text`, `format`, `on_screen_text`, `shows_product_ui`, `cta`, `notes`. **Labels describe the cover frame and caption, not a full watch of the video.** `face_in_first_second` really means "face on the cover frame."
5. **Derived fields.**
   - `trend_audio`: false when the track is the account's own "original sound" (in any language), true for any named or borrowed track, null on YouTube.
   - `founder_on_camera`: true only where the account is the founder's own (`founder_personal` / `founder_creator`) and the founder is visibly on the cover. False on faceless brands. **Null where the founder can't be confirmed from the cover** (Cluely skits, Umax presenters, Clara interview hosts). Nulls are deliberate.
6. **Pipeline.** `collect.py` writes raw JSON. `build_corpus.py` merges raw JSON and `labels/*.json` into `corpus.jsonl` and is idempotent. Run `analyze.py` afterwards.

## Accounts in the corpus (12 accounts, 69 rows)

| account | platform | followers | 35-post median views | type | why it's here |
|---|---|---|---|---|---|
| finchcare | YouTube Shorts | 22,300 subs | 12,000 | faceless_brand | self-care pet app, mascot content |
| zachyadegari | TikTok | 10,500 | 25,300 | founder_personal | Cal AI founder, personal account |
| claraforcreators | TikTok | 28,300 | 625 | founder_led_brand | creator pay-transparency app |
| cluely | TikTok | 126,500 | 247,300 | founder_led_brand | episodic office-skit series |
| gizmo.ai | TikTok | 100,500 | 3,831 | faceless_brand | AI study app, study-aesthetic B-roll |
| GregIsenberg | YouTube Shorts | 725,000 subs | 19,000 | founder_creator | startup/AI education |
| rileybrownai | YouTube Shorts | 296,000 subs | 11,000 | founder_creator | vibecoding build demos |
| costarastrology | TikTok | 352,000 | 26,700 | faceless_brand | **closest analog to Alt. Ego Astra** (identity/astrology) |
| umax.app | TikTok | 44,100 | 465,500 | founder_led_brand | AI face-rating app. **Dormant:** newest post 2024-03-16, only 9 posts listed |
| opal | TikTok | 10,900 | 2,323 | faceless_brand | screen-time blocker |
| structured.app | TikTok | 10,700 | 1,629 | faceless_brand | day planner; 5 rows (one per-post fetch failed) |
| hevyapp | TikTok | 25,400 | 2,621 | faceless_brand | workout tracker; 4 rows (2 per-post fetches failed) |

## Excluded or failed

- **stoic.app (TikTok).** The handle resolves to a 12-follower account ("Stoik", 0 to 996 views), not the Stoic journaling app. Collected but **excluded from the corpus** because the handle doesn't match the company. Find the real handle before adding it.
- **structured.app.** One of the six per-post fetches failed (`META FAIL`), so it has 5 rows.
- **NO LIST (listing call returned nothing):** jayhoovy, isobellorna_, thedankoe, sabrina_ramonov, rizz.app, replika, calai, superpower. All eight failed in a burst, which looks like a rate limit or soft block, and some handles are unverified. Rerun `collect.py tiktok <handles>`, label, then run `build_corpus.py`.
- **Instagram:** not attempted. IG view counts are login-walled, so collection went to TikTok and YouTube Shorts per the coordinator.
- One YouTube thumbnail download failed on a DNS blip (`ovLAIhbk3ek`). Its metadata is intact and it was labeled from a later thumbnail fetch.

## v2 additions (2026-10-07, later run): 20 accounts, 153 rows, corpus now 222 rows / 32 accounts

Collected one account at a time with `collect.py` (90s cap per yt-dlp call, 20s between accounts, one retry after a 60s cooldown, then logged to `collect_log.jsonl` and skipped). Public metadata and thumbnails only; no video files, no login, no cookies. `repost_count` now kept (TikTok only; yt-dlp returns none for YouTube Shorts). The 8 v1 rate-limited accounts all returned lists this time.

| account | platform | followers | 35-post median | type | note |
|---|---|---|---|---|---|
| jayhoovy | TikTok | 207,400 | 3,030 | founder_personal | Jay Hu, Stan |
| isobellorna_ | TikTok | 1.5M | 85,900 | founder_creator | creator who launched the Agende planner |
| thedankoe | TikTok | 455,600 | 80,300 | founder_creator | self-improvement |
| sabrina_ramonov | TikTok | 847,400 | 8,601 | founder_creator | AI education, Blotato |
| rizz.app | TikTok | 180,200 | 739,600 | faceless_brand | **dormant** (~Sep 2023), 7 posts listed |
| replika | TikTok | 46,600 | 50,000 | creator_brand | **dormant** (~Oct 2022), 17 listed |
| superpower | TikTok | 5,097 | 45,900 | brand_ugc | views far above likes (~0.1%): looks paid-amplified |
| aliabdaal | TikTok | 394,500 | 3,944 | founder_creator | |
| sahilbloom | TikTok | 57,500 | 569 | founder_creator | weak account |
| chriswillx | TikTok | 534,600 | 4,490 | founder_creator | podcast clips; host/guest per row |
| melrobbins | TikTok | 6.1M | 86,700 | founder_creator | podcast clips; host/guest per row |
| garyvee | TikTok | 15.5M | 16,700 | founder_creator | |
| AliAbdaal (as `AliAbdaal@yt`) | YouTube | n/a | 23,000 | founder_creator | |
| AlexHormozi | YouTube | n/a | 13,000 | founder_creator | |
| CodieSanchezCT | YouTube | n/a | 19,000 | founder_creator | |
| NoahKagan | YouTube | n/a | 912,000 | founder_creator | guests on screen; per-row founder flag |
| DanKoeTalks | YouTube | n/a | 71,000 | founder_creator | same person as TikTok thedankoe |
| MattDAvella | YouTube | n/a | 169,500 | founder_creator | |
| ThomasFrank | YouTube | n/a | 212,500 | founder_creator | only 4 shorts listed |
| levelsio | YouTube | n/a | 2,350 | founder_personal | 6 shorts listed, mixed old posts |

Labeling: cover frames viewed on contact sheets (`sheets.py`), labeled by hand. YouTube covers are 16:9 pillarboxed, so face/overlay labels there are coarser. `founder_on_camera` is derived from the cover for founder accounts, with a per-row override where a guest is on screen (Noah Kagan, Chris Williamson, Mel Robbins).

### Excluded (raw kept, not in corpus; `excluded.json`)

- **tiktok calai**: 959 followers, median 505. Not the Cal AI company account (handle mismatch).
- **tiktok levelsio**: 2,635 followers, "unofficial parody" in a caption. Not verifiable as Pieter Levels.
- **tiktok imangadzhi**: podcast-clip / skit account, not founder content.
- **tiktok mattdavella**: 24 followers, 3 posts. Wrong account.
- **youtube AlexFinn**: 1 video. Wrong channel.

### Failed twice (logged `blocked_twice`, no list returned, moved on)

tiktok: alexhormozi, codiesanchez, marclou, justinwelsh, jaymshetty, thomasfrank. youtube: MarcLou, ImanGadzhi, ZachYadegari, SahilBloom. Cause unknown: could be a rate limit or a wrong handle. Not retried a third time.

### Still not covered

Instagram (login-walled, skipped). The real Stoic handle. Founder-personal cell is only 3 accounts (jayhoovy, zachyadegari, YouTube levelsio, n=20).

## Reproduce

```
python collect.py tiktok <handle> [<handle> ...]      # writes raw/tiktok_<handle>.json and thumbs/
python collect.py youtube <handle> ...
# label: labels/<platform>_<handle>.json (use mklabel.py; view sheets.py contact sheets first)  {account_type, category, rows:{id:[face, hook_type, hook_text, format, on_screen_text, shows_product_ui, cta, notes]}}
python build_corpus.py corpus.jsonl
python -I analyze.py          # also writes hypotheses.json / hypotheses.md (the ledger)
```

`bin/`, `raw/`, `thumbs/`, `sheets/`, `mei/` are gitignored. `bin/yt-dlp.exe` was re-downloaded from the official yt-dlp GitHub release (2026.08.19) because the original was gone.

`collect.py` expects `bin/yt-dlp.exe` next to it and redirects yt-dlp's PyInstaller extraction to `./mei`. **C: was at 140 to 300 MB free during this run.** Each yt-dlp call unpacks about 10 MB, and orphaned `_MEI*` folders in `%TEMP%` had piled up to 0.31 GB earlier.
