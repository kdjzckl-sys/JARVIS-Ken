# Auctus reel template ledger

Built 2026-10-26 by TORQUE for `decisions/2026-10-26-reels-autopost-after-proven-template.md`.
Auctus account only. PRISM tracks @altdotego on its own; a template proven on one account doesn't unlock the other.

**State today: 0 reels ever posted on the Auctus IG (29 posts, newest April). Nothing is eligible. Kenneth posts by hand.**

## The loop
1. Kenneth posts a reel by hand. Same day: `python os/auctus/content/reels/template-ledger/ledger.py add --id <id> --posted YYYY-MM-DD --kind reel --template <name>`
2. Day 7: read reach, saves, shares from IG Insights. `ledger.py read --id <id> --reach N --saves N --shares N`
3. `ledger.py report` applies conditions 1-3 of the decision. ELIGIBLE is the strongest word it prints; it never says PROVEN.
4. TORQUE proposes the eligible template to Kenneth with those numbers. Only his words ("auto-post the X template") unlock it, and Ultron checks the publish path before the first auto-post.

## Before the first reel: seed the baseline
Condition 2 compares each reel with the median 7-day reach of the 10 posts before it. The ledger has no reach numbers for the 29 existing posts yet, so the first reels would have no bar. Log the last 10 posts from IG Insights (`add --kind image|carousel`, then `read`). Insights shows lifetime reach, not day-7 reach, for old posts. Use it and note "lifetime" in `--note`, since April posts have stopped moving.

## Template names in play
| name | what it is | status |
|---|---|---|
| `points` | text-card renderer (specs/ig-reel-au1, au3, au3a) | rendered; au3a mp4 is corrupt |
| `gap-keyword` | the 12 gap scripts (01-signlog ... 12-servelog): comment-a-keyword for the one-page doc | scripts + 8 deliverables |
| `founder-doc` | reel-format-v2: founder on camera over the real document | spec only; needs Kenneth's face + brand call |

Kenneth's verdicts on the review page (`../2026-10-23-review.html`) decide which of these he posts first.
