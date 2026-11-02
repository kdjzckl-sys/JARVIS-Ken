# Post queue (Kenneth approves, Kenneth posts)

Status flow: DRAFT -> APPROVED (Kenneth) -> POSTED (Kenneth, then `/posted --via <tag> -Platform instagram`). Silence is never approval.

**2026-11-02 (Kenneth): no usage numbers in reels or captions** (visits, starts, finishers, user counts). ep24 and ep41 are rewritten to match. F2 "Every number" is dead, and every other script in SCRIPTS-wk43 / CAPTIONS-wk43 needs a numbers check before filming (both files still carry the old "13 visits / 0 starts" lines). **Option A (`os/altego/proposals/2026-11-02-after-nov1-kill-lines.md`): ep24 posted by Sun 11-08**, plus 10 hand-sent card links from SEND-KIT.md; read 11-15.

**Re-dated 10-26 (PRISM):** every calendar date in the 10-22 version (ep33 Fri 10-23 through ep39 Sat 10-31) passed with nothing posted. The queue now counts from **D1 = the day ep24 goes up**, the same way the @altdotego test already does. Nothing moves until ep24 is posted. Ground truth on 10-26: performance.jsonl has 0 rows, and the IG connector still has no token.

## Personal account (founder lane), one a day

| Day | # | Piece | Hook | Via tag (bio link) | Status | Before filming |
|---|---|---|---|---|---|---|
| D1 | 24 | Intro: who I am + what this account is (pin it) | A | kenneth-ep24 | DRAFT (areas/content/altego/drafts/2026-10-22-ep24-intro.md) | confirm age "19" and whether Auctus appears |
| D2 | 41 | Where people quit my test (it's not the length) | A | kenneth-ep41&h=quit | DRAFT (areas/content/altego/drafts/2026-10-22-ep41-zero-started.md) | rewritten 11-02 with no usage numbers; filename kept |
| D3 | 33 | Not Aristotle | A | kenneth-ep33&h=habit | DRAFT | none |
| D4 | 30 | Fed hikes into a slowdown | A | kenneth-ep30 | DRAFT | **news-dated: re-check every VERIFY line that morning or swap in a fresh market move** |
| D5 | 36 | LeBron at 41 | A | kenneth-ep36&h=standard | DRAFT | VERIFY lines |
| D6 | 39 | AI services, not software | A | kenneth-ep39 | DRAFT | 2 VERIFY lines |
| D7 | 42 | $0 marketing budget | A | kenneth-ep42 | DRAFT | use that morning's scoreboard |
| D8 | 34 | Kant vs your feed | A | kenneth-ep34 | DRAFT | none |
| D9 | 31 | $100 oil | A | kenneth-ep31 | DRAFT | **news-dated: same rule as ep30** |
| D10 | 33/30 | best-performing D3-D9 piece, hook B/C as a Trial Reel | winner | reuse tag + `hook=B` in the note | DRAFT | pick from performance.jsonl |

**New 10-26, DRAFT, slot after D10:** F1 "I took my own test" (kenneth-ep43), F2 "Every number" (kenneth-ep44, weekly), F3 "One market move" (kenneth-ep45, weekly). Screen + face, recorded in Clipchamp, because Loom free can't export. Pack: os/altego/reels/2026-10-26-loom-runway/README.md.

Order follows the ep24 draft's "branch out" list (building in public, then philosophy, markets, athletics, venture), then rotates the five pillars. Scripts: SCRIPTS-wk43.md. A reused tag (ep30, ep33) means the hook variant goes in the /posted note, e.g. `hook=B`.

## @altdotego (brand lane): the 10-day identity-quiz test starts on D1

Slots are the stress-test REPORT.md table (os/altego/marketing/2026-10-16-reel-stress-test/REPORT.md section 5, the record). Staged from the 10-23 reel review (os/altego/reels/review/, `node os/altego/reels/review/serve.mjs` -> http://127.0.0.1:3091/). **PENDING Kenneth's "Copy my verdicts".** On 10-26 there were no verdicts on disk or in the review page's storage. Order per REPORT.md slots, daily 12:00 ET, no pin:

| Day | Piece | Lane | Review note |
|---|---|---|---|
| D1 | Which one are you? | A identity quiz | 18s, over the 15s brand bar |
| D1+1 | Magician: the lever | C identity + product | top predicted cut |
| D1+2 | Caregiver: steady hand | B meme card | pulls comments, not taps |
| D1+3 | Sage: ship one | C identity + product | closes its own loop |
| D1+4..D1+9 | Jester, Gym split (D1+5), Sage: 41 hours, Shadow pairs, Creator, Sovereign | per REPORT.md slots 5-10 (altdotego-ep5..ep10) | judge frame 1 on Shadow pairs + Sovereign |
| D1+10.. | New Runway reels R1-R5 (altdotego-ep11..15) | os/altego/reels/2026-10-26-loom-runway/ | only after clips exist and Kenneth passes them |

**Never post:** Launch brag (URL + "about 10 minutes" on the end card), Chasing Greatness v5 (broadcast-footage rights), Launch film v4 (shows the removed sign-in gate). No July draft is postable as-is.

## The moment ep24 is live (D1 checklist, about 5 minutes, all Kenneth's hands)
1. Bio link -> `https://www.alt-ego.org/?via=kenneth-ep24`. Pin the reel.
2. Register: the `log-post.ps1 register ... -Via kenneth-ep24` line at the bottom of the ep24 draft, with `hook=A` in the note.
3. Post the @altdotego D1 piece at 12:00 ET (once the verdicts confirm it).
4. Next morning: `node os/altego/csuite/scoreboard.mjs` shows `kenneth-ep24` under ASKED/UNASKED. If it reads 0 tagged landings after 24h, the bio link is wrong, not the reel.
5. D2: swap the bio link to ep41's, then film and post ep41.
6. Day 7 after EACH post (ep24 onward): copy reach / plays / saves / shares / likes / comments from Instagram Insights into one line of `os/altego/marketing/template-ledger/insights.jsonl`, then `py os/altego/marketing/template-ledger/tracker.py`. That's the per-template record `decisions/2026-10-26-reels-autopost-after-proven-template.md` needs. Every new via tag gets a template in `templates.json` before it posts.
