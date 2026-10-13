# Auctus reels lab: notes (2026-10-13, aston)

Built because the five Auctus reel templates (AU1-AU5 in `os/altego/content/2026-10-12-reel-templates.md`) rested on no study. The method copies `os/altego/startup-reels-lab/` (that folder is untouched) and changes it in four places, all on purpose. Results are in `FINDINGS.md` and `hypotheses.md`; data lineage is in `sources.md`.

## Method, and where it differs from the Alt. Ego lab

| | Alt. Ego lab (10-07) | This lab |
|---|---|---|
| Metric | views / account's own median over its last ~35 posts | same |
| Breakout | ratio >= 2.0 | same |
| Evidence rule | n < 5 not evidence; holding needs n >= 5, >= 3 accounts, bootstrap P >= 0.90 | same, plus an `acct agree` column (how many accounts point the same way on their own medians), because the row bootstrap ignores clustering by account |
| Posts labelled per account | stratified 6-8 (top 3, bottom 2, median) | **every** post in the 35-post window (29 on one account that had fewer) |
| Base breakout rate | 54% (inflated by the top-3 sample) | the natural rate, see FINDINGS header |
| Fresh posts | counted | posts under 7 days old are left out of the baseline and of scoring (views still accruing) |
| Window | 35 most recent | 35 most recent that are at least 7 days old; TikTok listing pulls 60 and sorts by timestamp, so old pinned posts drop out |
| Labels | cover frame + caption | cover frame + caption, plus the opening auto-caption words on YouTube Shorts. TikTok's public listing carries no caption track, so TikTok hooks come from the cover and the caption |
| Blind | sheets printed views | sheets print no views, likes or ratios while labelling |
| Carousels | not separated | TikTok photo-mode posts detected from metadata (no animated `dynamicCover`) and set to `format = carousel` |
| Derived, not hand-set | trend audio, founder on camera | also `number_in_hook` (regex on the hook text; a bare year does not count, nor does "one") and `cta` (regex on the caption: comment keyword, DM keyword, link or bio, follow) |

Because every post is labelled, each account's median ratio is 1.00x by construction and most cell medians sit close to 1.0x. The tails carry the signal, so read **breakout share** and the `(P ...)` breakout bootstrap next to the median. The ledger status still uses the median rule so it stays comparable with the Alt. Ego ledger.

## Label definitions

- **hook_type** (the rhetorical move of the first line): `stat` (a stated figure is the whole move, "2/3 of agents have used AI"), `question`, `list` ("7 tools", "5 systems"), `how_to`, `demo` (a tool or build shown doing something, "Claude Code now edits videos"), `news` (a release or announcement), `story` (first-person or named-person narrative), `contrarian` (denies a common belief, "Stop writing prompts"), `secret` (insider or hidden, "nobody talks about"), `status_threat` (a threat to the viewer's deal, money or standing), `before_after` (A vs B, "$50 vs $5k setup"), `result_claim` ("50K clicks with Claude Code"), `callout` (the move is naming who the viewer is), `other`.
- **hook_text**: the designed cover headline when there is one; otherwise the spoken opener (YouTube) or the caption's first sentence.
- **format**: `talking_head`, `podcast_clip` (studio mic, guest, or a named guest in the caption), `green_screen` (presenter over a screenshot, article or tool UI), `screen_demo` (screen fills the frame), `stage_clip`, `motion_graphic` (designed text or graphic, no person), `list_graphic` (text list or tweet card), `faceless_broll`, `carousel` (photo-mode, set from metadata), `other`.
- **screen_recording**: the post is built on a screen (screen fills or backs the frame). **shows_product_ui**: software UI visible on the cover (news articles do not count).
- **client_proof**: the hook or caption names a client or person and a specific result ("Faith Barrett... 120+ homes"). **niche_callout**: the hook names the buyer's niche ("agents", "agencies", "5-7 figure business").
- **founder_on_camera**: derived from the face on the cover for founder accounts; overridden to false where a guest or attendee is on the cover, and to true where the founder is on screen without a visible face.

## Limits that matter for the template verdicts

- Labels describe the cover frame, the caption and (YouTube) the first spoken words. Nobody watched the full videos. Cut rhythm, the spoken CTA at the end and on-screen beats after the cover are unlabelled.
- **The niche is almost entirely founder-on-camera.** Faceless posts are rare outside one account (LVL AI Automations, whose faceless posts are mostly photo carousels). Any faceless finding leans on very few accounts; the ledger's account counts show exactly how few.
- Most AI-automation sellers with real short-form output teach builders (aspiring agency owners, AI users), not the SMB owners Auctus sells to. The FINDINGS split by audience is the guard against copying a builder-audience pattern into a buyer reel.
- Instagram and LinkedIn are not covered (login-walled; account risk). Sean Purvis's B2B content lives on Instagram, so the seed account is read only through its YouTube Shorts (13 posts, out of the corpus; see sources.md).
- Nothing here is causal. A format that wins on an account's own median may be winning on topic, timing or audio.

## What the 379 posts say (read with FINDINGS.md and hypotheses.md open)

Base breakout rate is 19% (the share of posts at 2.0x or more of their own account's median). Holding claims: 7. Killed: 4. Open: 24. The ones that bear on the AU templates:

1. **Question hooks beat the account's normal.** n=28 across 10 accounts: median 1.15x against 1.00x, breakout 29% against 19%. The pre-registered claim "question hooks lag" (A12) is **killed** (P=0.038); only 2 of the 10 accounts show question hooks below their other posts on their own medians. Inside the real-estate educators alone the edge is smaller (n=17, 5 accounts, 1.15x, breakout 18%).
2. **This niche is founder-on-camera, and the buyer-side feeds punish the alternative.** 337 of 379 posts (89%) have the founder on camera. Within the five real-estate educators, founder-on-camera posts ran 1.04x against 0.64x for posts without him or her (n=158 vs 17, 4 accounts with both, P=0.999, 3/4 agree, **holding**, A03v). Most of the 17 are guests or event attendees, not designed faceless posts. Faceless covers alone in that group: n=10, 0.79x, open (A04v). The strongest single format on the buyer side is the founder at a studio mic (`podcast_clip`): 1.44x and 39% breakout (n=33, 4 accounts) against 0.92x and 7% for a plain talking head (n=106, 5 accounts).
3. **The exact AU build is almost absent, and numbers don't move reach.** Faceless text-on-dark video, the format of AU1, AU3 and AU5, appears twice in 379 posts (Tom Ferry 0.76x, Brandon Mulrenin 0.51x). That is not evidence either way (A02b). A figure in the hook: 0.98x against 1.00x, breakout 19% against 19% (n=84, 11 accounts, A01 open). A bare statistic as the whole hook: 0 breakouts in 5 tries across 4 accounts, 0.90x (A16, open, P=0.32). All five were 69-160s talking heads, not stat cards.
4. **Faceless does win somewhere: photo carousels, on saves more than reach.** 25 carousels (24 from LVL AI Automations, 1 from Lead Gen Jay): 1.37x, breakout 40% against 18% (A02c, open because 1 account carries it). On save rate the faceless text/graphic cell is **holding**: 1.77% against 0.89% (S04, n=26, 3 accounts, 3/3 agree). List hooks (S02, 1.92% vs 0.91%) and comment-keyword CTAs (S03, 1.76% vs 0.66%, 4/4 accounts) also earn about twice the saves. Comment-keyword CTAs do not separate on reach (A10 open).
5. **Length.** 16-30s is **holding** overall (1.15x, 27% vs 18%, n=59, 7/8 accounts) and 15s or under is **killed** (0 breakouts in 14). The 16-30s edge comes from the AI-ops accounts; inside the real-estate educators 16-30s posts broke out 1 time in 19, and 14 of those 19 are one account (Loida Velasquez). Treat the AU lengths (20-24s) as supported, not proven, for the buyer feed.
6. **On-screen text is table stakes.** 365 of 379 covers carry text; with text 1.00x and 20% breakout, without 0.75x and 7% (A11, holding).
7. **Things that did not separate:** screen recording (A05, 22% vs 19%), software UI on the cover (A19), naming the niche in the hook (A07, 14% vs 20%), named-client proof (A06, n=10), how-to hooks (A15), list hooks on reach (A13). Contrarian hooks, the most common move (81 posts), broke out 11% of the time against 21% (A14 open on the median; the breakout bootstrap gives only P=0.007 that they beat the rest), and 5% inside the real-estate feeds.

## The seed account, described (not in the corpus)

Sean Purvis's YouTube (@viewsyncai, "Sean | AI Automation", 82 subscribers) has 13 Shorts, 2025-07-25 to 2026-03-02, median 1,040 views. His two outliers were the two shortest tool how-tos: "Cool things you could do with AI, part one" (Gemini Canvas infographic, 19s, 32,550 views, 31.3x) and "Switching back to ChatGPT-4o, here's how" (17s, 13,783 views, 13.3x). Eight of the 13 sit at or under his median. None of it is aimed at SMB buyers; his buyer-facing reels are on Instagram, which this lab can't read without a login.

## Additional limits found during the run

- YouTube's vertical cover (`oar2`) is a frame YouTube or the creator picked, not always the first frame. Ten Brandon Mulrenin covers are his end card. For YouTube, the spoken opener is the better hook evidence, and it was available on 136 of 140 Shorts.
- The real-estate side is five accounts, all real-estate agent coaches. No mortgage or title creator teaching operators passed the rules, so nothing here speaks for the title-and-settlement or mortgage-shop viewer that AU1 and AU5 address.
- One account can carry a cell: LVL alone supplies 24 of 25 carousels and 23 of the 34 faceless covers. Read `acct agree` before trusting any faceless result.
