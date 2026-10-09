# Inbound learning layer (TORQUE)

Built 2026-10-06. Class C: deterministic, no model, no key. Owner: TORQUE; reader: rolls (weekly).

Kenneth's ask: "I want people to come to me through marketing Auctus instead of me going to them."

## What the data says today (report: `reports/2026-10-06.md`)

- **0 of 1,303 deals came in inbound.** Every deal was sourced by bmw outbound. Stanton, the one deal that got to a close conversation, was lost (Kenneth, 2026-10-07): zero paying clients.
- **Last post was 51 days ago** (2026-08-16). 17 posts on record: 12 IG, 5 LinkedIn **company page**. Total replies: 0. calls_booked never filled.
- LinkedIn company page averaged 229 impressions/post (n=4 measured). Too few to rank anything.
- 12/17 hooks are abstract openers ("Most businesses…", "Effort increases output…"); 1/17 carries a number. That is a description, not a finding: n is too small to say it caused the zero.
- Aston ran 44 times this week (about a quarter of the OS's 7-day spend) and nothing it drafted got posted. 5 drafts are sitting in `areas/content/auctus/drafts/`.

**There is nothing to learn from yet.** No layer can learn which marketing brings people in while zero people have come in and nobody records how they arrived. So the first job is capture, and the second is output.

## Why the layer is blind (each is a fix, owner in brackets)

1. **No analytics on the site.** `auctussystemsops.com` has no analytics script and no form. You can't tell a visit from a non-visit. [Kenneth: the site repo is outside JARVIS] Fix: enable Vercel Web Analytics on the project (free tier, cookieless, one `<script defer src="/_vercel/insights/script.js">`).
2. **Calendly token is dead** (401 today). Bookings can't be read. [Kenneth] Fix: rotate it, and add a **required** booking question: "What made you book? (post / newsletter / referral / search / other)". That one field is the attribution label.
3. **Newsletter subscribe is a `mailto:`**, so subscribers are uncounted and the email send is manual. [Kenneth] Fix: a real list (Buttondown / beehiiv free tier) so open and click rates exist.
4. **The Auctus inbox isn't connected.** The Gmail connector is the personal address, so inbound mail to `auctussystemsandops@gmail.com` is invisible to the fleet. [Kenneth]
5. **No UTM on anything posted.** Every asset you post from now gets an id: `inbound.py asset …` prints the `?utm_…` tail to append to the link.

## Usage

```
python os/auctus/inbound/inbound.py asset --id li-2026-10-07-title-clock --channel linkedin-personal \
    --kind post --topic real-estate --hook "19 days. That's ..." --url https://auctussystemsops.com/...
python os/auctus/inbound/inbound.py log --channel linkedin-personal --firm "Acme Title" \
    --asset li-2026-10-07-title-clock --how "DM'd after the post" --qualified yes --call yes
python os/auctus/inbound/inbound.py update --firm "Acme Title" --won 3000
python os/auctus/inbound/inbound.py learn      # writes reports/YYYY-MM-DD.md
python os/auctus/inbound/inbound.py check      # exit 1 = capture layer dark for 14d
```

**Drafted posts are pre-queued** (added 2026-10-08). `queue.jsonl` holds every drafted-not-yet-posted asset with its planned date, UTM and draft path. It is NOT a list of posts; `assets.jsonl` is still the only record of what went live. The post-time step is one command:

```
python os/auctus/inbound/inbound.py queued                  # what's pending; checks each draft carries its UTM
python os/auctus/inbound/inbound.py posted li-bottleneck-02-the-179          # right after posting
python os/auctus/inbound/inbound.py posted li-bottleneck-02-the-179 --date 2026-10-10   # logging late
```

`posted` refuses if the post links an issue that isn't approved into `build.py` ISSUES or isn't live yet. `asset` and `posted` are both idempotent. UTM links come from `bin/auctus/booking.py` (`post_links`). `learn` lists queued posts whose date passed without a `posted` run and doesn't count them as posts.

Rule for `log`: anyone who reached out first counts, qualified or not. Ask every one of them "what made you reach out?" and put the answer in `--asset` / `--how`. Don't guess. If nobody says, it's `unattributed`.

## The marketing bet (a hypothesis, to test against this layer)

1. **Post from Kenneth's personal LinkedIn, not the company page.** Company pages get a small share of personal reach. In our own data, LinkedIn-opened conversations beat cold email (connect layer: 89/213 opened vs 0 calls from 66 cold emails). 3 posts a week, posted by hand. No scheduler, no headless LinkedIn.
2. **Change the content.** Use specific, numbered, vertical stories in the Bottleneck's voice ("19 days", "$16,400 in disputed invoices"), plus build receipts from real installs. No more abstract "most businesses" openers. The Bottleneck already has 6 issues written this way that never ran as posts.
3. **One offer at the end of every post:** the $2,500 Diagnostic, or the newsletter. One link, with UTM.
4. **Referrals:** no client exists to ask yet (Stanton lost). The first paying client gets the intro ask in week 2 of delivery (paddock drafts, Kenneth sends). Until then the referral lane is partners: see market/README.md.
5. **Keep outbound running.** Inbound compounds over months. It won't hit 15 calls/week this quarter on its own.

**Kill condition:** 8 weeks of 3x/week personal posting with UTMs and booking attribution (through 2026-12-01) that produces fewer than 3 inbound conversations. Then the content angle is wrong, not the cadence: re-cut topics from what the report shows.
**Kill check:** 2026-12-01
