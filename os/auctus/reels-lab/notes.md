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
