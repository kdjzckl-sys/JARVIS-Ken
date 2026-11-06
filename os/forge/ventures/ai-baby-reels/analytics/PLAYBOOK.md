# PLAYBOOK: Nap Time Network growth ops

Written 2026-11-04 by the growth lane. Sources: STRATEGY.md, research/R1 (monetization), R5 (platform rules). Figures marked **[unverified]** come from blogs or a single source; check them before spending money on them.

## 1. Comment ops (Kenneth, 5 min/day, per post window)

- **First 60 minutes after each post decide the reel.** Reply to every comment you can in that window, on every platform, from the venture accounts only (never a personal account).
- Replies are in character voice and short, for example "Lolo confirms." Never reply in a way that answers as a real baby or a real person; the cast is fictional and the bio says AI-generated.
- Reply with a question or a next-episode tease when it is natural ("Which job should Gus get next?"). Comment replies on YouTube Shorts feed the series loop; save any repeated request as a topic idea in `analytics/ideas.md` (create on first use). A topic idea still goes through creative and the premise_key gate; never copy a commenter's text.
- Do not pin a comment asking for likes or follows, do not run giveaways or "comment to get" funnels, and do not buy engagement. Pods and bought engagement are the fastest way to a spam flag.
- Delete or hide: slurs, anything sexualizing the characters, anything involving real children, harassment. Report predator-style comments to the platform and screenshot first. If a thread gets weird, stop engaging and log it in `analytics/recommendations.md` Strike log with `strike.mjs` only if a platform actually sent a notice.
- Do not ask "is this real?" threads to be taken down. Answer once: "AI-generated comedy, fictional characters." The disclosure is the defense.

## 2. Cross-platform order for every slot

All four platforms get the same clean master (no watermark, SynthID/C2PA preserved). Per slot, 09:00 and 18:00 ET:

1. **YouTube Shorts, T+0.** Lead platform; scheduled by the poster. First because its retention signal is the strictest and its analytics are the cleanest.
2. **Instagram Reel, T+0 to T+5 min.** Poster. If the API did not set the AI label, Kenneth flips the AI info toggle by hand (manifest `ai_label_manual_due`).
3. **Facebook Reel, T+5 min.** Poster (`is_ai_generated: true`). Offset so uploads do not run concurrently.
4. **TikTok, by hand, T+0 to T+10 min.** Phone, AIGC toggle ON, not made for kids, caption from the manifest. About 2 minutes.

Rules:
- Same reel, same day, same slot on every platform. Never post a reel to a platform before the master has been approved.
- Never upload the TikTok-exported (watermarked) file anywhere else. Always the master from `renders/`.
- Two posts per day per platform, not three. The inauthentic-content risk outweighs the reach from a third post (STRATEGY section 5).
- Week 2 test: one Friday 16:00 Shorts slot. Treat it as a test (one data point), not a schedule change.
- Never delete a reel to hide a bad number, except for a policy reason. Deleting and re-uploading the same premise looks like reupload spam.

## 3. What triggers demotion or inauthentic-content flags, and what not to do

YouTube's inauthentic-content policy (renamed from "repetitious content", effective 2025-07-15) is judged on the whole channel. Triggers named in R5: content that "looks like it's made with a template", characters in the same situation with the same outcome, slideshow-like storylines with minimal narrative, AI content built on generic templates. Allowed: the same characters and series if every video has a distinct storyline and concept, and a shared intro or outro. Remedies include withholding earnings and suspending monetization. Opening new channels to dodge a flag risks termination of all channels.

**Do:**
- One distinct `premise_key` per reel; the gate enforces uniqueness over the last 30 and the 3-gram similarity cap. Do not hand-edit scripts to get past the gate.
- Keep at least 3 series in rotation. The learning rule never removes a series from the queue; it only reorders (section 7).
- At most 1 stills-only reel in 5 posts, at most 2 hero clips per short.
- Real narrative in every script: a setup, an escalation, a punchline. Our own captions and our own scripted voices.
- Disclose on every platform: YouTube `containsSyntheticMedia`, TikTok AIGC toggle, Instagram AI info, Facebook `is_ai_generated`, and `#AIgenerated` in every caption.
- Made for kids: NO on every platform. No "kids", "nursery", "baby song", "toddler songs" in any title, caption, tag, description or hashtag.
- Review the first 20 reels by hand. Auto-gate takes over only after that.

**Do not:**
- Post compilations, reuploads, or the same premise reskinned with a different cast member.
- Use celebrity or real-podcast audio or likeness; competitors that dub real celebrity audio carry the exact risk we avoid.
- Use any real child's photo, voice or likeness as input.
- Strip metadata, hide the AI label, or tell commenters it is real.
- Add peril, injury, distress, bath, diaper-only or swimwear shots, alcohol, weapons, politics or religion.
- Post from a personal account or through `mcp__instagram`.
- Chase a spike by flooding the same series. A series that wins gets earlier slots, not more slots per day.

**When anything arrives from a platform** (strike, "limited ads", restriction, removal, reduced distribution notice, monetization review):
1. Run `node build/growth/strike.mjs --platform <p> --note "<what the notice said>"`. This writes `queue/PAUSE.<p>`, logs it, and the poster stops for that platform the same day. Do this before reading the appeal options.
2. Pause only that platform. Other platforms continue unless the notice names the whole account group.
3. Do not post by hand around a PAUSE file.
4. Appeal once, factually (AI-generated, disclosed, original scripts). Do not delete the channel or open a replacement.
5. Check `analytics/KPI.md`: a strike does not by itself change the day-14 verdict, which is decided on views, but it is shown in the table and it blocks the day-7 GO.

Soft signals to watch in `analytics/metrics.csv` (not strikes, but act on them):
- A reel with under 100 views at +24h on YouTube while its siblings average far more: probably suppressed. Check Studio for a limited-ads or restricted flag; do not delete.
- Average view percentage under 50% on `nap-time-pod` at +24h: the hook is working but the payoff is not. Tighten the script, not the posting.
- Followers flat while views climb on TikTok: the audience is not seeing the cast as a series. Add the series name to the on-screen line.

## 4. Metrics cadence (what runs when)

| What | When (ET) | Command |
|---|---|---|
| Per-reel snapshots | +1 h, +24 h, +72 h, +7 d after `posted_at` (within a 6 h grace) | `node build/growth/pull.mjs` (every 30 min while reels are in a window) |
| All-posts daily pull | 23:00 | `node build/growth/pull.mjs --daily` |
| Report | 23:15 | `node build/growth/report.mjs` -> `analytics/KPI.md`, `analytics/kpi.json` |
| Learning rule | 23:20, and before the 09:00 slot on 11-10 and later | `node build/growth/learn.mjs` -> `queue-order.json`, `recommendations.md` |
| Calendar refresh | after learn | `node build/growth/calendar.mjs` |
| Self-test | after any code change | `node build/growth/selftest.mjs` (sandbox; never touches real analytics) |

Credentials: read-only scopes only (YouTube `yt-analytics.readonly` plus `youtube.readonly`; Instagram `instagram_business_basic`; Page `read_insights`), in `%LOCALAPPDATA%\jarvis\ai-baby-reels\secrets.env`, variable names `YT_CLIENT_ID`, `YT_CLIENT_SECRET`, `YT_READ_REFRESH_TOKEN` (mint with `node build/distribution/get-youtube-token.mjs --read`), `IG_READ_TOKEN`, `FB_READ_TOKEN`. With no tokens the puller skips the platform and logs it; it never invents a row. The puller never reads the poster's tokens (`YT_REFRESH_TOKEN`, `IG_ACCESS_TOKEN`, `FB_PAGE_TOKEN`): those can publish, so analytics has its own read-only grants (Ultron P2, 2026-11-06). Under the Upload-Post route the platform tokens are not held locally at all, so IG/FB/TikTok analytics stay manual until a read-only Upload-Post analytics path is confirmed.

## 5. Monetization thresholds

Month-1 revenue plan: **$0**. Everything below is a gate to watch, not a target for week 1.

| Program | Threshold | Status here |
|---|---|---|
| YouTube Partner Program, ads | 1,000 subs plus 10M Shorts views in 90 days, or 4,000 public watch hours in 12 months. vidIQ says the Shorts bar rises on 2027-02-01 to 20M views / 8,000 hours **[unverified, single source]** | Far off. Shorts RPM is $0.03-0.15 per 1,000 views, so 100k views a day is about $90-450/month. |
| YouTube fan-funding tier | 500 subs plus 3M Shorts views in 90 days | First reachable milestone; unlocks memberships and super thanks, not ad share. |
| TikTok Creator Rewards | 18+, 10,000 followers, 100,000 views in 30 days, original videos **over 1 minute**, supported country. Pays on qualified views (For You views over 5 s). Creator-reported US RPM $0.50-2.00 **[unverified]** | The 1-minute rule means none of our current 12-30 s reels count. Test 61 s+ cuts only after 10,000 TikTok followers (STRATEGY section 3). |
| Facebook content monetization | Reels Play bonus is gone; one blog says 15 eligible reels over 10 days **[unverified]**. No reliable per-view rate found | Check eligibility in Meta Business Suite once, around 11-18. Do not plan on it. |
| Instagram | Reels bonus reported discontinued or invite-only **[unverified]** | Treat as $0. |
| Sponsors / brand deals | Thesis: audience first. Pitch parenting and productivity brands once at about **50,000 followers combined**. A single blog quotes $2,000-9,000 per Reel at 100-500k followers **[unverified]** | Do not pitch before 50k. Brand copy must pass the same compliance gate. |

Sponsor rule of thumb for the pitch, once there: lead with median views per reel on the lead platform and cost per 1,000 views from `KPI.md`, not the follower count.

## 6. When long-form starts

Long-form means one 6-8 minute `diaper-and-co` episode per week, new scenes only, never a compilation (STRATEGY section 5). It starts the week of **2026-11-16 only if the day-7 read in `analytics/KPI.md` is GO**. If day 7 is PARK or NO-READ, long-form waits for the day-14 verdict. If day 14 is PARK, long-form never starts: the venture parks.

Long-form is also gated on: spend still under the cap, zero strikes on YouTube, and Kenneth's yes on the monthly budget. A long-form episode is a YouTube asset only; clips cut from it for Shorts must be new cuts with a different hook, not the same scene reposted as a short.

## 7. The learning rule (what `learn.mjs` actually does)

It reorders the **unposted** scripts queue; it does not write scripts, it does not change reel ids, and it never touches `scripts/`.

1. Collect every reel that has a snapshot near +24 h (hours 20-48, nearest 24). Views are summed across platforms. The learner stays idle until there are **at least 6 such reels and at least 2 series with 2 or more reels each**. Until then the queue keeps creative's order and `recommendations.md` says "not enough data", which is not a verdict on any series.
2. Per series: the median 24 h views, shrunk toward the global median with weight 3: `(n * median + 3 * global) / (n + 3) / global`. One lucky reel cannot move a series far.
3. Per hook tag (`form:question|statement`, `len:short|long` at 6 words, `has:number`, `has:quoted-phrase`): same shrunk lift, used only when n is 3 or more, at half weight.
4. A reel's score is `series lift x tag lifts^0.5`, clamped to 0.5-2.0.
5. Slots keep their class: slots currently held by `nap-time-pod` stay pod slots (the 09:00 anchor), the rest stay rotating. Inside each class, the highest score takes the earliest slot. Rotating slots never repeat the same series back to back when another exists.
6. Reels that are `approved`, `queued`, or already have a post manifest are frozen in place.
7. Output is `analytics/queue-order.json`: for each future slot, which `reel_id` should occupy it. Consumers must schedule from the slot (date and time), because a reel id encodes its originally planned date and ids are never renamed.
8. A series is named the winner at 2x the global median with n of at least 3 (STRATEGY day-30 KPI). Naming a winner increases its position in the order; it does not raise the 2/day cadence and never removes the other series.

Never act on one platform's number alone for the first 10 reels; the sum across platforms is what the rule uses. A rule read of "street-smalls wins" at n=2 is noise; the shrinkage is there to say so.

## 8. KPI floors (copied from STRATEGY so the report is auditable)

- **Day 7 (2026-11-11), pace check:** 8+ reels live on 3+ platforms; 0 strikes; 10,000+ cumulative views with one reel at 2,000+; spend <= $150 and <= $3 per reel. `report.mjs` returns GO or a provisional PARK; only day 14 parks the venture.
- **Day 14 (2026-11-18), binding:** 50,000+ cumulative views and one reel at 10,000+ on any platform. Miss = park. **Kill check: 2026-11-18.**
- **NO-READ rules** (`report.mjs`): zero posts; posts but no metrics rows; the window has not closed; or the numbers would say PARK but a posted platform has no views data (TikTok CSV not imported) or the newest snapshot is older than 36 hours. None of those is a market signal.
- Cumulative views count the highest views value seen per reel per platform, summed. Cost per 1,000 views uses all of `spend.log`.

## 9. TikTok by hand: the import file

TikTok has no usable API until the audit passes. Each evening Kenneth (or the Buffer route later) provides a CSV at `analytics/import/tiktok-YYYY-MM-DD.csv`. Header, one row per reel:

```
reel_id,post_id,views,likes,comments,shares,saves,avg_view_duration_s,avg_pct_viewed,followers_gained,followers_total,snapshot_at
```

Only `reel_id` and `views` are required; leave unknown cells empty, never 0. `snapshot_at` is optional (ISO with offset; defaults to the import time). `pull.mjs` imports it with `source=manual` and moves the file to `analytics/import/done/`. If the TikTok export has different column names, rename the header row; do not reorder numbers by hand.

## 10. Failure modes to expect

- **Metrics lag:** Instagram and Facebook insights can trail by hours. A missing metric stays empty and the next window picks it up; the report does not treat a late number as zero.
- **IG metric names change.** The puller requests each IG and FB metric separately so one rejected name does not blank the rest; check `logs/growth-pull-*.log` for a metric that is always empty and fix the name there.
- **A post exists but the manifest lacks `post_id`:** the puller logs "posted but no post_id" and skips it. Fix the manifest; the report counts it as missing data and returns NO-READ rather than PARK.
- **Box asleep at 23:00:** the daily pull catches up on next run (it checks for any row today, not a clock time). The 36 h stale rule stops a missed night from forcing a false PARK.
