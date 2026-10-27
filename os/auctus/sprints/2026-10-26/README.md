# TORQUE: Mon 10-26 resume (Fri 10-23 to Sun 10-25, then this week)

TORQUE, 2026-10-26 ~14:30 ET. Every line below was checked on disk or against a live endpoint today. Nothing was sent, posted or dialed by TORQUE.

## What happened Fri-Sun

| Item | Status | Evidence |
|---|---|---|
| LinkedIn post `li-op-write-your-day` (re-dated to Fri 07:30) | **Not posted** | queue.jsonl still `queued`; no `posted` row in assets.jsonl |
| Issue 08 email to the list (14 hot/warm first) | **Not sent** | `nl-08-the-12-percent-email` still `queued`; list never emailed |
| `li-bottleneck-08` LinkedIn post | **Not posted**. Refreshed to September RCI today (16%, 5 of every 100 delays, slop 0.0), re-dated Tue 10-27 | `os/auctus/inbound/posts/2026-10-21-li-bottleneck-08-the-12-percent.md` |
| Fri 10-23 call block (11 A-tier) | **Not dialed / not logged** | log.csv has 0 rows of any kind dated 10-23 to 10-25. /dial last moved 09-18 |
| Cold emails | **0 since 10-20** (7 SENT, 3 failed) | audit.jsonl last live SENT 2026-10-20 |
| Free-call bookings | **0** for Fri 10-30 / Sat 10-31 (all 10 + 13 slots open). 10-23/10-24 can't be read retroactively | Calendly public API, free-20-minute-call |
| Calendly qualifying questions | **Not added** (still only the default optional text box) | public API `custom_fields` |
| Calendly token | **Still 401** | MCP |
| Linktree tiles | **Not fixed**: Website = old emergent.host site, Calendly = deleted `strategy-call` | linktr.ee/AuctusSystemsandOps, fetched today |
| IG bio | **Unknown** (IG doesn't render logged-out) | `ig-bio-free-call-w43` still `queued` |
| LinkedIn accepts / Tue-Thu invite batches | **Unknown**: nothing logged | log.csv |
| Replies from the 7 | **Unknown**: the mailbox is walled from TORQUE | |
| Site | **Done** (main = origin `6b55af3`, clean). Issue 09 auto-ships Tue 06:46 (`JARVIS-Newsletter-Ship`, Ready, interactive only, so the box must be awake and logged in) | git, schtasks |

**Found and fixed today**
1. **The 7 emails sent 10-20 all link to the deleted `strategy-call` event.** Anyone who clicked hit a dead page. A second touch for each, referencing its own 10-20 angle and carrying the live link, is at `areas/auctus/cruise/2026-10-26-w44-second-touch/PASTE-SHEET.md` (7/7 human_voice). It's **manual only**: the autosend runner refuses any address it has already emailed (Ultron P1-1 guard), and TORQUE did not loosen that guard.
2. **A weekend dyno→cruise chain staged 19 more emails** (`cruise/2026-10-25-dyno-verified-19`). All 19 leads are already in other queues, Mid-Realty was already emailed 10-20, 4 got LinkedIn invites 10-20, and 15 of 19 ask for times Calendly doesn't offer. **HELD**: DO-NOT-SEND.md plus a status flag. The runner doesn't read status, so just don't point it at that folder.
3. **The w43-fresh queue offered 19 unbookable times** ("Friday at 11 / 1 / 2 / 3 / 4", "Saturday at 9:30 / 10"). Each now maps to the nearest open slot. Backup: `outbox.pre-slotfix.json`. Still 43/43 human_voice. The follow-up queue was already clean.
4. Dry runs today: follow-up 61/61 authorized, fresh 43/43, cap 0/10, outbound tests 126 pass.

## This week (Mon-Thu = marketing, Fri-Sat = calls)

| Day | Email (cap 10/UTC day, so run before 20:00 ET) | LinkedIn post (you post) | Other |
|---|---|---|---|
| **Mon 10-26** | ~~run #1~~ **missed**: no live send today (box rebooted 23:04; audit's last live SENT is still 10-20) | none | the 6 checklist tabs below |
| **Tue 10-27** | follow-up run #1, positions 1-10 (Lette, Del Forno, MIG first), plus the 7 second touches by hand (reply in the Sent thread) | `li-bottleneck-08` 07:30 | Issue 09 ships 06:46 (task Ready; box must be awake and logged in) |
| **Wed 10-28** | follow-up run #2, positions 11-20 | `li-op-write-your-day` | |
| **Thu 10-29** | follow-up run #3, positions 21-30 (HomeQuest #23) | `li-op-hiring-an-ai-vendor` | warm-up review: if 0 bounces and 0 complaints, raise the cap (your call) |
| **Fri 10-30** | none | none | `areas/auctus/lambo/warm-250/2026-10-30-fri-am.md` (11 A-tier, 9:00-11:30), then B rows in `call-block.md`. Log every dial |
| **Sat 10-31** | none | none | held free calls; lambo scores the 10-24 kill checks (no dial data = KILLED) |

Email run command (PowerShell, from the JARVIS dir):
```
$env:AUCTUS_ALLOW_SEND="1"; python bin/outbound/auctus_autosend.py run --outbox areas/auctus/cruise/2026-10-20-w43-followup/outbox.json --live
```
~~Four follow-up runs reach queue position 40.~~ **Shifted 10-26 23:50:** three runs (Tue-Thu) reach position 30. That covers 2 of the 11 A-tier before Friday: Lette #1 (Tue) and HomeQuest #23 (Thu). Q Home #34 drops out, joining Dekanski #46, Davis #55 and VSS #61. The other 5 A-tier aren't in this queue at all. Positions are the runner's own order from today's 18:48 dry run (61/61 ALLOW). The fresh queue (43 first touches) starts after the 10-29 review.

## What's still yours (deduped against `sprints/2026-10-23/kenneth-todo.md`)

1. **Inbox check** in kenneth@auctussystemsops.com, `newer_than:7d -from:me`, for the 7 firms. Do it before Tuesday's second touches. Tell TORQUE any firm that replied.
2. **Calendly:** add the 3 required questions to "Free 20-minute call" (verified missing today). New Personal Access Token, pasted into the MCP config yourself.
3. **Linktree:** fix the 2 dead tiles (verified dead today). IG bio: set it to the site link, or tell TORQUE "bio done".
4. **LinkedIn:** who accepted from the 24 Mon invites, and whether the Tue/Wed/Thu batches ever went out.
5. **Run the email lane** daily Mon-Thu (command above), and paste the 7 second touches Tuesday.
6. **Post** Tue/Wed/Thu (three drafts, all `queued OK`), then run the `inbound.py posted <id>` line in each.
7. **Dial Friday** and log it. This is the only item that moves the north star.
8. **Approve or kill Issues 12 + 13** (staged, unapproved). Issue 11 is the last approved one (11-10), so the newsletter runs out after 11-10 without them.
9. Carried decisions (no change): site ownership (auctus owns, forge ships; manifest edit is JARVIS's/yours), reel verdicts on the review page, and the founder-on-camera reel call.

Open for ANVIL (not routed today, RAM at 493 MB): UTMs on the 5 `/insights` booking links, the stale Issue 08 site page (July numbers), and a supported second-touch path in autosend that only Ultron can gate.

## Addendum, ~15:15 ET (second TORQUE seat, after Kenneth's 10-26 answers)

The 14:00 seat did NOT die: it finished everything above by 14:22. This pass checked what changed after that and did only the new work.

- **Nothing moved since 14:22.** No live sends today (every 10-26 audit row is a dry run), no new log.csv activity, and Calendly Fri 10-30 is still 10/10 open and Sat 10-31 13/13: 0 bookings.
- **`CALENDLY_TOKEN` is not set** at User scope yet. The calendly MCP also failed to connect in this session. Once you set the token, restart the seat (the MCP reads the env when it starts), then say "check Calendly" and TORQUE verifies the 3 questions through the API.
- **New dead link found:** the LinkedIn post `li-op-free-calls-fri-sat` (posted 10-22) links to the deleted `strategy-call` event. Edit the post and swap in `https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=linkedin-personal&utm_medium=post&utm_campaign=li-op-free-calls-fri-sat`.
- **Reels decision, now tracked:** `os/auctus/content/reels/template-ledger/` (`ledger.py`, Class C). It applies conditions 1-3 of `decisions/2026-10-26-reels-autopost-after-proven-template.md` per template and never prints PROVEN. Auctus IG has 0 reels, so nothing is eligible. Before your first reel, log the last 10 posts' reach from Insights so the median bar exists (README there).
- **Auto-send (your "send emails by yourself"):** for Auctus that's already ratified (09-28). What blocks the daily task is Ultron's pre-install list. TORQUE built item 1 today (RG3-1: a logged callback note or call now holds the follow-up 3 business days; 129 tests; 0 of today's queue affected). Still open: Ultron re-pins `send_cdp.py`, you file the P1-3 risk acceptance via JARVIS, and one supervised `--headed` run by you. Brief for ANVIL: `os/auctus/routed/2026-10-26-anvil-rg3-1-and-open-items.md`. ANVIL is open but not a messageable peer, so paste that path into its tab.
- Site ownership: still waiting on your yes. TORQUE didn't touch the manifest.

## Addendum, 2026-10-26 ~23:50 ET (post-reboot seat)

- **Run #1 never happened.** 0 live rows in `bin/outbound/audit.jsonl` dated 10-26. Every row today is a dry run. The week shifts a day (table above): runs Tue/Wed/Thu reach position 30, not 40. Before Friday's calls, email reaches **Lette (Tue) and HomeQuest (Thu)** only. **Q Home is out** (#34). Don't fix it with a second run after 20:00 ET Thursday. That clears the UTC cap, but it sends 20 in one evening on a mailbox that's still warming up. The clean fix is to move Q Home into the top 30 of the outbox, which is a reorder only and changes no copy. **Done 10-27 on Kenneth's "yes":** Q Home is now runner #30, the last slot in Thursday's run. Petra Best (not A-tier) moves to #31. Dry run: 61/61 authorized, 0 denied, cap 0/10. Backup: `outbox.pre-qhome-reorder.json`. Pre-Friday email now reaches **3 A-tier: Lette (Tue), HomeQuest #23 and Q Home #30 (Thu)**.
- **`CALENDLY_TOKEN` is still NOT SET** at User scope, so there was no API check. The public booking API shows the same thing as at 15:15: only the default optional "anything that will help prepare" field, and **0 of the 3 questions**. The calendly MCP did load this session, but without the token it can't authenticate.
- **Bookings: still 0.** Fri 10-30 10/10 open, Sat 10-31 13/13 open (public API, 23:50).
- No new activity since 15:15. `log.csv`'s only 10-26 row is an apex draft (CORE Real Estate, drafted, not sent).
