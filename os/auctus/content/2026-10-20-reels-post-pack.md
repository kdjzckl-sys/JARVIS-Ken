# Auctus reels: post pack, Tue 10-20 to Wed 10-28

TORQUE dispatch, 2026-10-20, written by aston. **Kenneth posts every reel by hand from instagram.com on desktop. Nothing here publishes, schedules or sends.**

**Today: 2 reels on @auctussystemsandops.** Rank 1 (signlog) at 12:30 ET and rank 2 (exchangegap) at 19:30 ET. Both are the title/settlement seam, which is the closest the pile gets to the NJ title wedge. I found no better reason to change the shortlist order.

## What changed since the 10-09 shortlist (all three defects fixed)

1. **Every caption now asks for the keyword.** The caption files `os/auctus/content/reels/01-08-*.md` are rewritten in place, so `/posted` snapshots exactly what goes live. The rewrite is deletion-only: the hook plus the body sentences, copied word for word. It drops the `→ @auctussystemsandops (//kw)` line and adds one CTA line:
   `Comment "<kw>" or DM it to @auctussystemsandops and I'll send you the one-page doc: the trigger, the match rule, what the agent does, and what you approve.`
   `log-post.ps1` reads `comment "<kw>"` as the keyword (checked: 8/8 extract the right word). Every `/posted` line below also passes `--keyword` explicitly, belt and braces.
2. **The promised deliverable exists.** There's one page per keyword in `os/auctus/content/reels/deliverables/<kw>.md`, written for all 8 reels through the rank-8 stop, not just this week's 6. Each page covers the trigger, the match rule, what the agent does, what a person approves, and what it won't do. It's mechanism only: no client, no result, no number. Each page ends with a **DM version** of 760-860 characters, which is the text that actually gets sent.
3. **Captions imply no clients.** The "They thought they had a ___ problem" openers and the invented firms were already gone in the trimmed files, and nothing was added back.

Two more caption edits, both deletions, plus one swap:
- **Hashtags cut from 4 to 3** (reel 4 has 2). Four tripped the slop scorer's `hashtag_stuff` feature (threshold 3). `#auctussystems` went first because a branded tag on an account with no reach finds nobody.
- **`#opsautomation` → `#smallbusinessowner`** on reels 3, 4, 5, 6 and 8, per the CMO positioning rule from 10-17 (never "automation" as the label).
- **Reel 4's body:** I deleted the em-dash clause ("— not the moment the crew closes the job"). The sentence before it already makes the point.

**Slop scores:** all 8 captions are **0.0 clean** (p5), all 8 DM versions are **0.0 clean**, and both pinned-comment texts are **0.0**. The full one-page docs score 63-89 on structure only (tricolon and anaphora from the bulleted lists; no lexical tells). They're reference pages. The DM text is what a prospect reads, and that's clean.

---

## TODAY, reel 1: 12:30 ET

**Upload:** `C:\Users\lionelke\Downloads\JARVIS\os\auctus\content\reels\renders\auctus-your-signing-closed-billing-didn-t-0193ef\reel.mp4` (14.5 s, 1080x1920, full decode clean)

**Caption (paste exactly; this is `os/auctus/content/reels/01-signlog.md`):**
```
Your signing closed. Billing didn't.

The notary confirms the signing the moment the last page is stamped. The invoice waits for someone to reconcile the day's completed closings back at the office, not at the signature itself.

Comment "signlog" or DM it to @auctussystemsandops and I'll send you the one-page doc: the trigger, the match rule, what the agent does, and what you approve.

#loansigning #titleops #mobilenotary
```

**Hashtags (3):** #loansigning #titleops #mobilenotary (already in the caption)

**Pinned comment:**
```
Comment "signlog" here and I'll DM you the one-page doc. It's free, and no call is attached to it.
```

**Log it (right after it's live):**
```
/posted auctus --id auctus-your-signing-closed-billing-didn-t-0193ef --draft os/auctus/content/reels/01-signlog.md --platform instagram --keyword signlog
```

**Reply doc:** `os/auctus/content/reels/deliverables/signlog.md` (DM version at the bottom)

## TODAY, reel 2: 19:30 ET

**Upload:** `C:\Users\lionelke\Downloads\JARVIS\os\auctus\content\reels\renders\auctus-your-exchange-closed-the-fee-release-9d12fb\reel.mp4` (15.0 s, 1080x1920, full decode clean)

**Caption (paste exactly; this is `os/auctus/content/reels/02-exchangegap.md`):**
```
Your exchange closed. The fee release didn't.

The title company wires closing confirmation the moment the replacement property funds, not at the exchange coordinator's weekly review.

Comment "exchangegap" or DM it to @auctussystemsandops and I'll send you the one-page doc: the trigger, the match rule, what the agent does, and what you approve.

#1031exchange #titleandescrow #realestatefinance
```

**Hashtags (3):** #1031exchange #titleandescrow #realestatefinance

**Pinned comment:**
```
Comment "exchangegap" here and I'll DM you the one-page doc. It's free, and no call is attached to it.
```

**Log it:**
```
/posted auctus --id auctus-your-exchange-closed-the-fee-release-9d12fb --draft os/auctus/content/reels/02-exchangegap.md --platform instagram --keyword exchangegap
```

**Reply doc:** `os/auctus/content/reels/deliverables/exchangegap.md`

**Why 12:30 and 19:30:** the two posts sit seven hours apart, so the second one doesn't land on top of the first. The slots are a lunch scroll and an evening scroll, for an owner who checks his phone after the office closes. That's a judgment call, not a measured best time. Our own posts have no timing data, and I didn't cite an outside "best time to post" figure.

---

## Posting from desktop (instagram.com, no phone)

Each reel takes about 10 minutes. Do it in this order:

1. Open Chrome at **instagram.com** and confirm the account at the top of the left sidebar or profile menu is **@auctussystemsandops**, not a personal account. If it isn't, switch accounts from the profile menu ("Switch accounts").
2. Click **Create (+)** in the left sidebar, then **Post**.
3. Click **Select from computer**. In the Windows file dialog, paste the full mp4 path from above into the filename box and press Enter.
4. If Instagram says video posts are shared as reels, click **OK**.
5. **Crop:** click the crop icon (bottom-left of the preview) and choose **Original** or **9:16**, so the 1080x1920 frame isn't cut to a square. Click **Next**.
6. **Edit:** under **Cover photo**, drag to the hook frame, the white "Your signing closed. Billing didn't." text in the first second. That gives the cover its text overlay (lesson les-00027). Leave the trim alone and the sound on. Click **Next**.
7. **Caption:** paste the caption block exactly. Skip location. Under **Advanced settings**, leave commenting **on**. If the account is linked to a Facebook Page, leave "Share to Facebook" off.
8. Click **Share**. Wait for "Your reel has been shared."
9. Open the reel from the profile grid. Post the **pinned comment** text as a comment, then hover it, click **…**, and choose **Pin**. If the web build doesn't offer Pin, leave the comment up unpinned and pin it from the phone Wednesday morning. The comment works either way.
10. In Claude Code, run the `/posted` line for that reel. Then click **Mark posted** on the same reel in the cockpit `/reels`, in that order (the cockpit alone logs the platform as LinkedIn). If the cockpit is down, `/posted` is the record that counts. Skip Mark posted and do it later.

If `/posted` isn't handy, here's the same register step in PowerShell from the repo root:
```
powershell -NoProfile -ExecutionPolicy Bypass -File bin\loops\log-post.ps1 register -Draft os\auctus\content\reels\01-signlog.md -Store areas\content\auctus\performance.jsonl -ArchiveDir areas\content\auctus\archive -Id auctus-your-signing-closed-billing-didn-t-0193ef -Platform instagram -Keyword signlog
```

## When someone comments or DMs the keyword

1. Reply to the comment publicly: "Sent you a DM."
2. DM them the **DM version** from `deliverables/<kw>.md`. Change the first line so forty DMs don't read identically (CMO rule, 10-17). To a non-follower, the DM lands in their requests. That's fine.
3. Tell lambo: `lambo: signlog comment from @<handle> (<firm if known>)`. lambo mints or looks up the lead id and runs `own_posts.py attribute --keyword signlog --lead <id> --channel ig_comment` (or `ig_dm`) plus `inbound.py log`. It drafts any follow-up, and you send it. Each DM version ends by asking which tool they use today. Their answer tells lambo the firm and qualifies the lead.
4. If they ask for the full page, paste the page body, or email it from kenneth@ if they give an address. If they ask about price: "The call is free. If there's something worth fixing, I scope and price the next step on the call, so you know the number before anything starts." (CMO line, no price in public.)

## The two extras (free, no tools, no automation)

1. **Pinned keyword comment** on every reel (step 9). It's the one place the keyword stays visible after the caption truncates. Cost: 30 seconds per reel.
2. **Story reshare with the keyword on it.** This needs the phone, so it starts **Wed 10-21 morning**: open each of yesterday's reels, tap the paper plane, choose **Add to story**, and type `Comment "signlog"` on it as a text overlay. Instagram has no keyword sticker, so plain text does the job. Do the same the morning after each later post. Cost: 1 minute per reel. On desktop, Meta Business Suite can post a Story only if the IG account is linked to a Facebook Page. That's unverified for this account, so I'm not counting on it today.

**Optional, from Wed: the LinkedIn COMPANY page cross-post.** Never your personal profile, which runs the Tue/Thu/Sat inbound test. To post: open linkedin.com, go to the Auctus company page as admin, click **Create** then **Start a post**, attach the same mp4, and paste the same caption. Register it with a **different keyword** or `log-post.ps1` will refuse it: one keyword can't sit on two posts in the store.
```
/posted auctus --id auctus-your-signing-closed-billing-didn-t-0193ef-li --draft os/auctus/content/reels/01-signlog.md --platform linkedin --keyword signlog-li
```
LinkedIn rows don't count in reel attribution (`own_posts.py` reads Instagram, TikTok and YouTube only). So a LinkedIn lead goes to lambo as `inbound.py log --channel linkedin --how "reel signlog (company page)"`. Skip it today. Get one clean Instagram day first.

---

## Rest of the run: 2 a day through Thu, then the original 10-26 / 10-28 dates, then stop at rank 8

| # | Day, time ET | Reel | Upload (`os/auctus/content/reels/renders/<id>/reel.mp4`) | Caption | Keyword / doc |
|---|---|---|---|---|---|
| 1 | **Tue 10-20 12:30** | Your signing closed. Billing didn't. | `auctus-your-signing-closed-billing-didn-t-0193ef` | `01-signlog.md` | signlog |
| 2 | **Tue 10-20 19:30** | Your exchange closed. The fee release didn't. | `auctus-your-exchange-closed-the-fee-release-9d12fb` | `02-exchangegap.md` | exchangegap |
| 3 | Wed 10-21 12:30 | Your radon test cleared. The invoice didn't. | `auctus-your-radon-test-cleared-the-invoice-acd899` | `03-radongap.md` | radongap |
| 4 | Wed 10-21 19:30 | Your survey wrapped. Billing is still guessing. | `auctus-your-survey-wrapped-billing-is-still-d83857` | `04-surveylog.md` | surveylog |
| 5 | Thu 10-22 12:30 | Your tenant moved out. The damage invoice didn't. | `auctus-your-tenant-moved-out-the-damage-5e59df` | `05-moveoutgap.md` | moveoutgap |
| 6 | Thu 10-22 19:30 | Your shoot wrapped. The invoice never shipped. | `auctus-your-shoot-wrapped-the-invoice-never-f76ea8` | `06-shootgap.md` | shootgap |
| 7 | Mon 10-26 12:30 | Your tech closed the call. Billing never closed. | `auctus-your-tech-closed-the-call-billing-0c04f1` | `07-liftcall.md` | liftcall |
| 8 | Wed 10-28 12:30 | Your tech winterized the system. Billing stayed open. | `auctus-your-tech-winterized-the-system-billing-865246` | `08-sprinklergap.md` | sprinklergap |

Every row follows the same pattern for the pinned comment, `Comment "<kw>" here and I'll DM you the one-page doc. It's free, and no call is attached to it.`, and the same pattern for logging, `/posted auctus --id <id> --draft os/auctus/content/reels/<NN-kw>.md --platform instagram --keyword <kw>`.

**Why this cadence:** the dispatch asked for 2 today, then Wed and Thu, stopping at rank 8. Two a day for three days clears the four slots the shortlist missed (10-12, 10-14, 10-15, 10-19). Ranks 7 and 8 then keep their original dates, 10-26 and 10-28, and the run ends on schedule. **No reel Fri or Sat.** Those are call days. **The cost:** six reels on one template in three days is the monotony risk the shortlist flagged ("if reach drops by week 3, that's the template"). Read the account's reach after Thu, and if reels 5-6 sit clearly below 1-2, hold 7-8 until the 10-26 read.

**Collision check, 10-17 CMO plan:** that plan had radon on Mon 10-19 (not posted: no row in `performance.jsonl`), survey on Wed 10-21, and shoot on Thu 10-22. This schedule keeps survey on Wednesday and shoot on Thursday, and adds the four missed reels around them. The CMO's DM fallback (the Tuesday Test link) is retired for these 8: each keyword now has its own doc. The CMO's extra caption line, "Free 20-minute calls this Friday and Saturday", was **not** added. The dispatch said one CTA line, and two asks in a 15-second reel caption split the reply. The call offer sits at the end of every DM instead.

**After rank 8, stop.** Ranks 9-12 stay unposted, per the shortlist.

---

## The two newer renders (checked today)

- **`au3-two-columns/reel.mp4`.** 23.6 s, 1080x1920, full decode with 0 errors. The spec has no `imagePrompt`, so it's gradient-only and licence-clean. It's a different template (a numbered points list), so it breaks the monotony, and it's the only render in the 16-30 s band ([MKT] les-00029). **Not cleared for this run, for two reasons.** Its hook leads with "AI" ("What did AI finish for you in the last 30 days?"), the category word the positioning rules avoid. And its only CTA is "Bring me the right column. Free 20-minute call", with no keyword, so a lead from it can't be attributed. The footer kicker also wraps badly ("…AUCTUS SYS. &" / "OPS."). If you want it after 10-28: a caption with `Comment "column"` makes it attributable without a re-render. The hook is baked in, though.
- **`au3a-who-cant-you-close-without/reel.mp4`.** **Corrupt. Do not upload.** A full decode throws 5,567 error lines (invalid NAL units, missing pictures, broken AAC). ffmpeg can't even pull a contact sheet from it. The spec has problems too: its last card says "Comment COLUMN… I'll send you the three questions I ask first." COLUMN is au3's concept, not this hook's, and the "three questions" doc doesn't exist, which is the same promise-nothing-keeps defect fixed above. It needs a re-render (`node jarvis-reels/render.mjs`), a unique keyword, and the doc written first.

## Known gaps (none blocks today)

- **The 12 shortlisted reels run 14.3-15.9 s,** just under the 16-30 s band in [MKT] les-00029. That lesson is borrowed from other accounts, and our own [GT] would overrule it, but we have no [GT] yet. It isn't worth a re-render before the first post. The lab reads our real numbers after rank 8.
- **The on-screen outro asks people to "comment the last signing that closed clean but sat uninvoiced"**, which is a story, while the caption asks for the keyword. Both work: lambo treats any comment carrying the keyword, or any reply to the outro question, as the same lead.
- **The bio link.** `ig-bio-free-call-w43` (10-17 CMO) was supposed to go up Monday, after the site branch was pushed. `os/auctus/inbound/queue.jsonl` still shows it as `queued`, so it most likely isn't set. Once it is, run `python os/auctus/inbound/inbound.py posted ig-bio-free-call-w43`. Every doc ends with "the link is in the bio", so check the bio on instagram.com before the 12:30 post: Edit profile, then Links.
