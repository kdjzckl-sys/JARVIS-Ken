# Auctus reels lab: sources and data lineage

Collected 2026-10-13 by aston. Every number in `corpus.jsonl` comes from public platform metadata pulled with yt-dlp 2026.08.19 (the binary in `os/altego/startup-reels-lab/bin/`, called by path, not copied or changed). Nothing is estimated. A null means the metadata didn't carry the field. No login, no cookies, no browser, no video downloads, no contact with any account. Collection ran one process at a time.

## Method

1. **Handle check.** `probe.py` reads the public profile page (TikTok `followerCount`, `videoCount`, bio; YouTube channel title and subscriber text) before a yt-dlp call is spent. Every probe is in `probe_log.jsonl`.
2. **Listing.** TikTok: `yt-dlp --flat-playlist -I 1:60 -J` on the profile returns views, likes, comments, reposts, saves, duration, caption, timestamp and cover for each post in one call. Posts are sorted by timestamp, posts under 7 days old are set aside (`fresh_excluded` in the raw file), and the 35 most recent of the rest are kept. YouTube: the `/@handle/shorts` tab is listed (45), then one batched `yt-dlp -j` call per account fills duration, likes, comments, upload date and the `en-orig` / `en` caption track.
3. **Baseline.** `median_views_listed` = median views of the kept posts. Every kept post is labelled and scored against it.
4. **Inclusion rule** (set before looking at any outcome): at least 20 kept posts, newest kept post no more than 120 days old, and the account's content teaches operators (or sells AI ops to them). Accounts that fail are logged below and kept out of the corpus via `excluded.json`.
5. **Labels.** Cover frames on 12-up blind contact sheets (`sheets.py`, no view counts shown) plus caption, plus the first spoken words on YouTube. Definitions in `notes.md`.
6. **Pipeline.** `collect.py` -> `captions.py` (TikTok photo-mode flag) -> `retry_thumbs.py` if a cover failed -> label (`labels_in/*.tsv|json` -> `tsv2label.py` -> `mklabel.py` -> `labels/`) -> `build_corpus.py corpus.jsonl` -> `analyze.py`.

ACCOUNT_TABLES_PLACEHOLDER
