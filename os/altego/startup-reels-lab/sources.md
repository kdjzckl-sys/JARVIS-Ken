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

## Reproduce

```
python collect.py tiktok <handle> [<handle> ...]      # writes raw/tiktok_<handle>.json and thumbs/
python collect.py youtube <handle> ...
# label: labels/<handle>.json  {account_type, category, rows:{id:[face, hook_type, hook_text, format, on_screen_text, shows_product_ui, cta, notes]}}
python build_corpus.py corpus.jsonl
python analyze.py
```

`collect.py` expects `bin/yt-dlp.exe` next to it and redirects yt-dlp's PyInstaller extraction to `./mei`. **C: was at 140 to 300 MB free during this run.** Each yt-dlp call unpacks about 10 MB, and orphaned `_MEI*` folders in `%TEMP%` had piled up to 0.31 GB earlier.
