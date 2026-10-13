# Auctus reels lab: sources and data lineage

Collected 2026-10-13 by aston. Every number in `corpus.jsonl` comes from public platform metadata pulled with yt-dlp 2026.08.19 (the binary in `os/altego/startup-reels-lab/bin/`, called by path, not copied or changed). Nothing is estimated. A null means the metadata didn't carry the field. No login, no cookies, no browser, no video downloads, no contact with any account. Collection ran one process at a time.

## Method

1. **Handle check.** `probe.py` reads the public profile page (TikTok `followerCount`, `videoCount`, bio; YouTube channel title and subscriber text) before a yt-dlp call is spent. Every probe is in `probe_log.jsonl`.
2. **Listing.** TikTok: `yt-dlp --flat-playlist -I 1:60 -J` on the profile returns views, likes, comments, reposts, saves, duration, caption, timestamp and cover for each post in one call. Posts are sorted by timestamp, posts under 7 days old are set aside (`fresh_excluded` in the raw file), and the 35 most recent of the rest are kept. YouTube: the `/@handle/shorts` tab is listed (45), then one batched `yt-dlp -j` call per account fills duration, likes, comments, upload date and the `en-orig` / `en` caption track.
3. **Baseline.** `median_views_listed` = median views of the kept posts. Every kept post is labelled and scored against it.
4. **Inclusion rule** (set before looking at any outcome): at least 20 kept posts, newest kept post no more than 120 days old, and the account's content teaches operators (or sells AI ops to them). Accounts that fail are logged below and kept out of the corpus via `excluded.json`.
5. **Labels.** Cover frames on 12-up blind contact sheets (`sheets.py`, no view counts shown) plus caption, plus the first spoken words on YouTube. Definitions in `notes.md`.
6. **Pipeline.** `collect.py` -> `captions.py` (TikTok photo-mode flag) -> `retry_thumbs.py` if a cover failed -> label (`labels_in/*.tsv|json` -> `tsv2label.py` -> `mklabel.py` -> `labels/`) -> `build_corpus.py corpus.jsonl` -> `analyze.py`.

## Accounts in the corpus (11 accounts, 379 rows: 239 TikTok, 140 YouTube Shorts)

"Median" is the median views of the account's kept posts (35 most recent at least 7 days old). "Spoken" = posts with an opening auto-caption on file.

| account | platform | followers | posts | median | window | audience | why it's here |
|---|---|---|---|---|---|---|---|
| lvl_aiautomations | TikTok | 1,575 | 35 (24 photo carousels) | 267 | 2026-09-15 to 10-03 | buyer_smb | LVL AI Automations (the Lobo Brothers): done-for-you "AI employees" for $10k/mo+ service businesses. Already in spotter's coverage. The closest DFY-to-SMB seller with a public short-form feed |
| markkashef | TikTok | 217 | 29 | 773 | 2026-09-09 to 10-06 | buyer_smb | Mark Kashef, Prompt Advisers (AI consultancy). "Hype-free AI for founders." Only 37 posts listed, 8 fresh |
| jordanplatten | TikTok | 4,119 | 35 | 668 | 2026-09-02 to 10-06 | builder | Jordan Platten (Affluent / Appointwise), spotter-tracked builder peer. "AI-native agency owner" teaching agency owners |
| jonocatliff | TikTok | 10,000 | 35 | 2,006 | 2026-04-25 to 07-01 | builder | Jono Catliff, automation-agency founder posting AI-tool tips. TikTok quiet since 07-01 (104 days, inside the 120-day rule) |
| leadgenjay | TikTok | 6,488 | 35 | 479 | 2026-08-18 to 10-06 | builder | Jay Feldman (Lead Gen Jay / OtterPR, Inc. 5000): done-for-you B2B lead gen; content teaches cold email and AI tooling |
| mattganzak | TikTok | 20,200 | 35 | 776 | 2026-07-10 to 10-06 | builder | Matt Ganzak: SaaS marketer teaching coaches, agencies and SaaS owners to build AI operator systems. 8 covers failed on a DNS blip and were re-fetched with `retry_thumbs.py` |
| tomferry | TikTok | 21,900 | 35 | 432 | 2026-06-15 to 10-05 | vertical_operator | Tom Ferry Coaching, the largest real-estate agent coaching brand. Many covers are guests or event attendees |
| JasonPantana | YouTube | 15,500 subs | 35 (35 spoken) | 863 | 2026-03-10 to 10-03 | vertical_operator | Jason Pantana, "AI + Marketing for Real Estate" (Tom Ferry trainer). The closest operator-facing AI educator in Auctus's top vertical |
| LoidaVelasquez | YouTube | 97,400 subs | 35 (31 spoken; 1 caption 429) | 1,275 | 2025-12-26 to 2026-10-05 | vertical_operator | Loida Velasquez, real-estate agent prospecting and marketing coach |
| BrandonMulrenin | YouTube | 177,000 subs | 35 (35 spoken) | 696 | 2026-07-11 to 09-21 | vertical_operator | Brandon Mulrenin (Reverse Selling), listing-agent sales coach. 10 YouTube covers are his end card, not the opening frame |
| RickyCarruth | YouTube | 113,000 subs | 35 (35 spoken) | 2,266 | 2025-08-18 to 2026-09-22 | vertical_operator | Ricky Carruth, agent business and listings coach (his TikTok failed the recency rule, his Shorts passed) |

Mortgage and title are **not** in the corpus. No mortgage or title-and-settlement creator who teaches operators (not borrowers) passed the inclusion rule; see below. The vertical side is real-estate brokerage only, which is 61% of the Auctus pipeline but not the title and mortgage shops AU1 and AU5 are written for.

## Considered and left out (logged in `excluded.json` where raw data exists)

| account | platform | result | reason |
|---|---|---|---|
| **viewsyncai (Sean Purvis / Sureflow, the seed)** | YouTube | 13 Shorts, 82 subs, newest 2026-03-02 | Fails both rules (13 < 20 posts; newest 225 days old). His B2B content lives on Instagram (@seanpurvis.ai, @sureflowsystems), which is login-walled and was not attempted. Descriptive read in `notes.md` |
| seanpurvis.ai, seanpurvis, sureflowsystems | TikTok | no profile data returned | Handles don't exist on TikTok or returned nothing |
| seanpurvis | YouTube | 404 | |
| nicksaraev | YouTube | 19 Shorts, newest 2026-01-06 | Long-form channel (549K subs); Shorts too few and too old. TikTok `nicksaraev` is a 9-follower, 0-video account (not him) |
| LiamOttley | YouTube | 1 Short (2023) | Long-form only. TikTok `liamottley` has 0 videos |
| nateherk | TikTok / YouTube | TikTok 14 videos | Too few TikTok posts; YouTube (1.07M) not collected once the builder side had 4 accounts |
| JordanPlatten, jonocatliff, Mark_Kashef | YouTube | probed | Collected on TikTok instead (one call per account, saves and shares exposed) |
| justinharrisai | TikTok / YouTube | TikTok no data; YouTube 143 subs | Buyer-facing AI consultant (spotter's set) with no usable short-form feed |
| EndeavorsAI | YouTube | 41 subs | Buyer-facing law-firm AI shop (spotter's set); no usable short-form feed |
| alexlieberman (Tenex) | TikTok / YouTube | 0 videos / 404 | LinkedIn-first; LinkedIn not scraped (account risk) |
| ravi.abuvala / RaviAbuvala | TikTok / YouTube | TikTok 1 video; YouTube probed only | Not enough short-form on TikTok; not collected |
| EnterpriseDNA | YouTube | probed | Power BI training channel, not a DFY-ops feed |
| helenaliu, zubairtrabzada | TikTok | 67 / 89 videos | Probed; not collected once the AI-ops side had 6 accounts |
| hamzaautomates, chrislinsell, kristamashore, jimmyburgessrealestate | TikTok | no data | Handles not found |
| danmartell / dan.martell | TikTok | 0 videos / unrelated account | Big YouTube (3.12M) but general business, not ops automation; not collected |
| jasonpantana | TikTok | 35 posts, 2022-10 to 2023-11 | Dormant on TikTok; his YouTube Shorts are in instead |
| byronlazine | TikTok | 35 posts, 2023-11 to 2024-10 | Dormant |
| theloanofficerpodcast (TLOP) | TikTok | 35 posts, 2023-11 to 2025-01 | Dormant. The one operator-facing mortgage feed found |
| mbshighway | TikTok | 35 posts, 2022-04 to 2023-02 | Dormant. Mortgage, operator-facing (MBS Highway, LO tools); YouTube 5.08K subs not collected |
| joshmettle | TikTok | 35 posts, newest 2026-07-20 | Passes recency but fails the audience rule: consumer-facing borrower marketing (self-employed mortgages), not operator education |
| rickycarruth | TikTok | 35 posts, newest 2026-04-21 | 175 days old, fails recency (his YouTube is in) |
| JimmyBurgess | YouTube | 35 Shorts, 2023-03 to 2024-05 | Dormant. "AI for real estate agents" would have been a core fit |
| yesmasters / kevinward, brandonmulrenin, kenpozek, tristanahumada, loidavelasquez, jimmyburgess, qualia, dustinowen, nathanburch, barryhabib | TikTok | 0-2 videos or unrelated accounts | Wrong handle or not on TikTok |
| YesMasters, ByronLazine, KristaMashore, MikeSherrard, TheLoanOfficerPodcast, DustinOwen, alexlieberman | YouTube | 404 or wrong channel | |
| KenPozek, TomFerry, MBSHighway, JoshMettle, QualiaHQ | YouTube | probed only | Ken Pozek is consumer-facing; Tom Ferry is already in via TikTok; MBS Highway 5.08K subs (not collected for time); Josh Mettle 590 subs; Qualia 1 sub |
| Title and settlement creators | web search | none found | Searched for title-agency owners teaching operators on short form; found none. Title is uncovered |
| Instagram (Sean Purvis, Lobo Brothers' IG, Justin Harris) | Instagram | not attempted | Public view counts need a login; the brief forbids logged-in scraping |
| LinkedIn (Tenex, Section, Brainforge founders) | LinkedIn | not attempted | Account risk; no public view counts |

## Network events during collection

- 2026-10-13 ~14:56 to 15:16: DNS failures (`getaddrinfo failed`) on the box. One probe hung for 20 minutes; 8 Matt Ganzak covers failed and were re-fetched later from the same public cover URLs.
- YouTube returned one HTTP 429 on a caption track (Loida Velasquez, `T-e31QTvIRA`); that post is labelled from its cover and title only.
- TikTok's flat listing carries no caption tracks or format lists (checked 2026-10-13), so TikTok hooks come from the cover and the caption, and photo carousels were detected from the cover set (no animated `dynamicCover`). The detector matched every hand label on the LVL account where both existed.
- Another session on the box ran the Alt. Ego lab's yt-dlp against an Instagram URL at 15:44. That was not this lab.

## Reproduce

```
py -I probe.py tiktok <handle> ...              # optional handle check
py -I collect.py tiktok <handle> ...            # raw/tiktok_<handle>.json + thumbs/
py -I collect.py youtube <Handle> ...           # raw/youtube_<Handle>.json (+ .captions.json) + thumbs/
py -I captions.py tiktok <handle> ...           # photo-mode flags
py -I retry_thumbs.py <platform>_<handle>       # only if covers failed
py -I sheets.py <platform>_<handle>             # blind contact sheets, then write labels_in/<platform>_<handle>.tsv
py -I tsv2label.py labels_in/<x>.tsv '<defaults json>' ; py -I mklabel.py labels_in/<x>.json
py -I build_corpus.py corpus.jsonl ; py -I analyze.py
```

`bin/`, `raw/`, `thumbs/`, `sheets/`, `mei/` are gitignored, as in the Alt. Ego lab. Covers for excluded accounts were deleted after the run to save disk (C: was at 0.8-1.1 GB free).
