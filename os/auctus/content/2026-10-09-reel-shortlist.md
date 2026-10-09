# Auctus reels: 4-week shortlist (selected from the pile, nothing new made)

**Cleared to post (licence): ranks 1-12, all FLUX-clean. Upload from `os/auctus/content/reels/renders/<id>/reel.mp4`, not from the queue.** The queue copy (`areas/reels/queue/<id>/reel.mp4`) is still the Pollinations render until PRISM swaps it in (see "Re-render" below). The editorial advice hasn't changed: run 2 a week and stop at rank 8.

**Status:** picked by TORQUE on 2026-10-09 for Kenneth, then re-rendered the same day on the FLUX.1-schnell stills pipeline (the 12 below, nothing else). Nothing has been posted. You post every reel by hand.

## The numbers

- **The pile:** 305 Auctus reels in `areas/reels/queue/`: 285 rendered, 9 failed to render, 5 sent back for changes, **0 approved, 0 posted**. That's 8 more than last night's 297, so generation was still running when this was cut.
- **`bin/reels/shortlist.py`: 145 of 305 survive.** It checks two things: the hook is 9 words or fewer, and no scene asks the viewer to read faster than 250 wpm. I ran the script unmodified on a fresh `audit.py --json` corpus. Its input and output were pointed at the scratchpad because `areas/learning/reels/` is outside TORQUE's walls. The canonical `areas/learning/reels/ship-shortlist.md` is still the 09-05 copy (11 of 168) and was not overwritten.
- **105 of the 145 can be posted with no render.** For those, the mp4's length (ffprobe) matches what the current renderer produces. The other 40 are either stale (rendered before the 08-25 readability fix or the 09-05 outro fix: 8.4s or 10.3s files for specs that should run 14-18s) or have no mp4. All 40 were excluded.
- **The 12 below come from those 105.** I extracted hook, stat and outro frames from all 12. At 1x the hook, the ≠ card and the outro all read cleanly.

## What all 12 share (read once)

1. **They all use one template:** hook "Your X happened. Billing didn't.", then a "Done ≠ Invoiced" card, then a comment-keyword outro. The good part: the on-screen copy has no number and no client, so there is nothing to source. The bad part: twelve of the same shape is monotone. If reach drops by week 3, that's the template, not the topic.
2. **Don't paste the authored captions.** Every one opens with "They thought they had a ___ problem", which implies a client Auctus doesn't have. Captions authored from 09-16 on also invent a firm and counts ("five files running", "the same regional portfolio", "the agent left it alone"). Paste the trimmed file listed for each reel instead. The trimming only deleted text: line 1 is the hook, the remaining sentences are copied word for word from the authored caption (a script checked each one is an exact substring), and the tags are cut to 4 with `#auctussystems` added.
3. **The outros make a promise nothing on disk keeps yet.** "I'll send the trigger, the match rule, and the agent that runs it." None of those 12 deliverables exists. Before a reel goes up, decide what a commenter gets back. A comment is a reply, so **lambo owns it** and the send is yours. If the answer offers a call instead, it says **Friday or Saturday** (Calendly 12h notice). None of the 12 asks for a call as authored, and nothing here adds one.
4. **Where:** Instagram, **@auctussystemsandops** (12 of the 17 Auctus posts on record went there). Cross-post to the **LinkedIn company page** if you like. **Never your personal LinkedIn:** that's the Tue/Thu/Sat inbound test, and reels there would muddy its attribution.
5. **When:** Mon / Wed / Thu, inside the Mon-Thu marketing block. **No reel on Sat 10-10.** That day belongs to post 02, "The 179" (free call).

## The 12

| # | Post on | Hook | Why this one | Keyword | Licence |
|---|---|---|---|---|---|
| 1 | Mon 10-12 | Your signing closed. Billing didn't. | Loan-signing notaries are the settlement table's last vendor. It's the only reel in the pile tagged #titleops, and the closest thing to the title wedge. | signlog | FLUX-clean |
| 2 | Wed 10-14 | Your exchange closed. The fee release didn't. | 1031 closings run through title and escrow, and the caption names the title company. One seam, nothing to source. | exchangegap | FLUX-clean |
| 3 | Mon 10-19 | Your radon test cleared. The invoice didn't. | Radon tests ride NJ home-sale contingencies. The authored caption body is cut to nothing: it said a retest passes "the moment the fan cycles clean" (wrong: it's a 48-hour-minimum measurement) and it invented a "regional real-estate closing office". | radongap | FLUX-clean |
| 4 | Wed 10-21 | Your survey wrapped. Billing is still guessing. | Surveys are ordered for closings and title policies. The caption is mechanism only, no case. "Still guessing" is the most voiced hook of the set. | surveylog | FLUX-clean |
| 5 | Thu 10-15 | Your tenant moved out. The damage invoice didn't. | Move-out damage billing is the property-turnover seam. It runs the same day as LinkedIn post 04, the FARE Act (rentals). | moveoutgap | FLUX-clean |
| 6 | Thu 10-22 | Your shoot wrapped. The invoice never shipped. | Listing-media vendors bill agents, so it reaches the RE-ops crowd. An invented "five galleries" case was cut from the caption. | shootgap | FLUX-clean |
| 7 | Mon 10-26 | Your tech closed the call. Billing never closed. | Building service billed to a property manager (elevator). Tagged #propertymanagement. Invented portfolio and an "agent left it alone" story cut. | liftcall | FLUX-clean |
| 8 | Wed 10-28 | Your tech winterized the system. Billing stayed open. | Seasonal property service, posted in winterization season. "The system" is vague; the caption's "zone test" and the tags do the naming. | sprinklergap | FLUX-clean |
| 9 | Thu 10-29 | Your route ran. The invoice sat. | Multifamily valet trash billed per property. The hook is the vaguest of the 12: "route" needs the card to land. | trashroute | FLUX-clean |
| 10 | Mon 11-02 | Your tech rekeyed the suite. Billing never closed. | Rekeys are a turnover cost every property manager pays. | lockgap | FLUX-clean |
| 11 | Wed 11-04 | Your setup passed. Billing waited on the CO. | Weak fit (manufactured housing), but "CO" is a word NJ real-estate people know. Caption body cut: the sentence had the setup work happening after the sign-off. | setupgap | FLUX-clean |
| 12 | Thu 11-05 | Your server confirmed the serve. Billing didn't. | Weakest fit. Process servers carry eviction and foreclosure filings, but the tags speak to legal support. The caption is clean. | servelog | FLUX-clean |

"Licence" describes the file under `os/auctus/content/reels/renders/`. The queue copy of each reel is **still Pollinations** until the swap lands. None of the 12 fell back to the gradient.

Ranks 1-4 touch title and settlement. 5-10 are property-side RE ops. 11-12 are filler. **To avoid diluting the feed, run 2 a week and stop at rank 8.**

## Files and the command after each post

Upload the FLUX re-render at `os/auctus/content/reels/renders/<id>/reel.mp4` (not the queue copy, which is still Pollinations until the swap), paste the caption file, then run the line. The `/posted` id is unchanged:

1. `os/auctus/content/reels/renders/auctus-your-signing-closed-billing-didn-t-0193ef/reel.mp4` · caption `os/auctus/content/reels/01-signlog.md`
   `/posted auctus --id auctus-your-signing-closed-billing-didn-t-0193ef --draft os/auctus/content/reels/01-signlog.md --platform instagram`
2. `os/auctus/content/reels/renders/auctus-your-exchange-closed-the-fee-release-9d12fb/reel.mp4` · caption `os/auctus/content/reels/02-exchangegap.md`
   `/posted auctus --id auctus-your-exchange-closed-the-fee-release-9d12fb --draft os/auctus/content/reels/02-exchangegap.md --platform instagram`
3. `os/auctus/content/reels/renders/auctus-your-radon-test-cleared-the-invoice-acd899/reel.mp4` · caption `os/auctus/content/reels/03-radongap.md`
   `/posted auctus --id auctus-your-radon-test-cleared-the-invoice-acd899 --draft os/auctus/content/reels/03-radongap.md --platform instagram`
4. `os/auctus/content/reels/renders/auctus-your-survey-wrapped-billing-is-still-d83857/reel.mp4` · caption `os/auctus/content/reels/04-surveylog.md`
   `/posted auctus --id auctus-your-survey-wrapped-billing-is-still-d83857 --draft os/auctus/content/reels/04-surveylog.md --platform instagram`
5. `os/auctus/content/reels/renders/auctus-your-tenant-moved-out-the-damage-5e59df/reel.mp4` · caption `os/auctus/content/reels/05-moveoutgap.md`
   `/posted auctus --id auctus-your-tenant-moved-out-the-damage-5e59df --draft os/auctus/content/reels/05-moveoutgap.md --platform instagram`
6. `os/auctus/content/reels/renders/auctus-your-shoot-wrapped-the-invoice-never-f76ea8/reel.mp4` · caption `os/auctus/content/reels/06-shootgap.md`
   `/posted auctus --id auctus-your-shoot-wrapped-the-invoice-never-f76ea8 --draft os/auctus/content/reels/06-shootgap.md --platform instagram`
7. `os/auctus/content/reels/renders/auctus-your-tech-closed-the-call-billing-0c04f1/reel.mp4` · caption `os/auctus/content/reels/07-liftcall.md`
   `/posted auctus --id auctus-your-tech-closed-the-call-billing-0c04f1 --draft os/auctus/content/reels/07-liftcall.md --platform instagram`
8. `os/auctus/content/reels/renders/auctus-your-tech-winterized-the-system-billing-865246/reel.mp4` · caption `os/auctus/content/reels/08-sprinklergap.md`
   `/posted auctus --id auctus-your-tech-winterized-the-system-billing-865246 --draft os/auctus/content/reels/08-sprinklergap.md --platform instagram`
9. `os/auctus/content/reels/renders/auctus-your-route-ran-the-invoice-sat-69db06/reel.mp4` · caption `os/auctus/content/reels/09-trashroute.md`
   `/posted auctus --id auctus-your-route-ran-the-invoice-sat-69db06 --draft os/auctus/content/reels/09-trashroute.md --platform instagram`
10. `os/auctus/content/reels/renders/auctus-your-tech-rekeyed-the-suite-billing-e30199/reel.mp4` · caption `os/auctus/content/reels/10-lockgap.md`
    `/posted auctus --id auctus-your-tech-rekeyed-the-suite-billing-e30199 --draft os/auctus/content/reels/10-lockgap.md --platform instagram`
11. `os/auctus/content/reels/renders/auctus-your-setup-passed-billing-waited-on-ec36c8/reel.mp4` · caption `os/auctus/content/reels/11-setupgap.md`
    `/posted auctus --id auctus-your-setup-passed-billing-waited-on-ec36c8 --draft os/auctus/content/reels/11-setupgap.md --platform instagram`
12. `os/auctus/content/reels/renders/auctus-your-server-confirmed-the-serve-billing-4eba36/reel.mp4` · caption `os/auctus/content/reels/12-servelog.md`
    `/posted auctus --id auctus-your-server-confirmed-the-serve-billing-4eba36 --draft os/auctus/content/reels/12-servelog.md --platform instagram`

**Then click "Mark posted" on the same reel in the cockpit `/reels`.** That changes the reel's status from rendered to posted, which is the funnel step that has never fired. Its ground-truth write finds the row `/posted` already made under the same id and skips it, so you don't get a duplicate. Do it in that order: the cockpit alone would log the reel as LinkedIn (`platforms[0]`), not Instagram. Cross-posting to the company page? Run a second `/posted` with `--id <id>-li --platform linkedin`.

**Known issue:** `/posted` will report `kw=''`. That's the parser, not the post. `bin/loops/log-post.ps1` only reads `reply "word"`, and these reels coin `//word`. The keyword column above is the record until that's fixed.

## Re-render (2026-10-09, FLUX.1-schnell)

Why: the old `jarvis-reels/stills.mjs` baked every `imagePrompt` through Pollinations, and Pollinations was rejected on licence grounds on 08-22. All 12 picks carry an `imagePrompt` on their stat card, so all 12 old files were not publish-clean. At least 5 of the old files (ranks 1, 2, 4, 9, 12) show a photographic still behind the card. On the rest it's too dark to tell, so all 12 are treated as Pollinations.

How: ANVIL's current `render.mjs`, unchanged, one reel at a time. Each output went to `os/auctus/content/reels/renders/<id>/reel.mp4` (gitignored, like the queue's mp4s). Before each render a gate checked free physical RAM and free commit (both had to be at least 1 GB), at least 3 GB of free disk, and that no other render was running. Free RAM never went under 1 GB; the low was 1.35 GB. The gate stopped twice on a live Remotion headless-chrome. The second time it was an orphan left by this run's reel 5, so I reaped it before carrying on.

Checks, per reel: **(a)** the stills log says `ok (… FLUX.1-schnell)`, and a new cache file appeared under the FLUX key (sha256 of the model id plus the prompt); there were no cache hits and no gradient fallbacks. **(b)** the video stream's frame count, from ffprobe, equals `schema.ts` `durationInFramesFor(spec)` exactly. **(c)** I read the hook at 2.0 s, the stat card at 5.6 s and the outro 1 s from the end on a half-scale sheet. All of them read, so they read at 1x.

| # | Keyword | Frames (got = spec) | FLUX still | Render | Note |
|---|---|---|---|---|---|
| 1 | signlog | 434 = 434 | 389 KB | 107 s | Faint generated "Notary…" lettering on the paper under the scrim |
| 2 | exchangegap | 448 = 448 | 490 KB | 196 s | Faint gibberish lettering on a screen behind the label. You can see it at 1x if you look; it reads as texture at phone speed |
| 3 | radongap | 427 = 427 | 461 KB | 180 s | |
| 4 | surveylog | 441 = 441 | 263 KB | 159 s | |
| 5 | moveoutgap | 441 = 441 | 460 KB | 155 s | |
| 6 | shootgap | 434 = 434 | 292 KB | 116 s | |
| 7 | liftcall | 456 = 456 | 482 KB | 108 s | |
| 8 | sprinklergap | 441 = 441 | 582 KB | 104 s | |
| 9 | trashroute | 474 = 474 | 349 KB | 118 s | Very dark violet hallway, barely there under the scrim |
| 10 | lockgap | 434 = 434 | 181 KB | 107 s | Near-black violet still. It is a real FLUX image, but on screen it's close to the plain gradient |
| 11 | setupgap | 456 = 456 | 511 KB | 103 s | |
| 12 | servelog | 434 = 434 | 409 KB | 93 s | |

**12 of 12 re-rendered clean. 0 failures, 0 fallbacks.** The stills are cached by prompt hash in `%LOCALAPPDATA%\jarvis\reels-stills`, so re-rendering any of these specs again reuses the same images at $0.

**Still open: the queue swap.** JARVIS asked for each old mp4 to be kept as `reel.pollinations.mp4` next to the new one in the queue. `areas/reels/` is PRISM's, and TORQUE's walls deny it, so nothing in the queue was touched. Every old file is still in place, unchanged, so nothing is lost. The swap is staged:
1. Add the line `reel.pollinations.mp4` to `areas/reels/.gitignore`. It ignores only `reel.mp4` today, so the auto-commit hook would otherwise commit twelve ~2 MB binaries.
2. Run `python os/auctus/content/reels/renders/swap_into_queue.py` to dry-run, then again with `--apply`. It keeps each old file as `reel.pollinations.mp4` and never overwrites one. It copies the FLUX render in and checks the bytes and frame count. It refuses `--apply` until step 1 is done.

Brief for PRISM: `os/auctus/routed/2026-10-09-reel-flux-swap.md`. Posting does not wait on the swap.

## Rejected (and why)

- **Your board approved the repair. Billing didn't.** The hook says repair; the card and outro say violation fees. Two ideas.
- **Your title transferred. The fee didn't post.** This is auto-dealer/DMV title. An NJ title agent would misread it.
- **Your loan closed. The ledger didn't.** Pawn-shop collateral, and the render is stale anyway.
- **Your inspector signed off. The report didn't move.** The outro ("stamped-and-waiting") contradicts the card ("Signed ≠ Stamped").
- **Your inspection closed / Your inspection passed.** Stale renders: 10.3s files for 14.7s specs.
- **60.8% of your leasing calls go unanswered.** No mp4, and the stat isn't sourced.
- **The 7 points-template survivors** (timesheets, CRM, carrier invoice, GC invoice, AMS, distribution, roofing supplement). Rendered 08-06 to 08-24: 8.4s files for 18.3s specs. Their ids carry "$5,100 a month"-style dollar hooks.
- **Every title, mortgage and brokerage reel in the pile**, e.g. "$5,300 a month — what a mid-volume title company spends..." All of them failed `shortlist.py` (hooks of 10 to 38 words) and lead with unsourced dollar figures. On-wedge content that's postable has to come from the newsletter, not this queue.

## Found along the way (other seats' files, not changed here)

- `bin/loops/log-post.ps1` keyword regex misses the `//word` keywords that `audit.py` and `performance.ts` both read (forge).
- `logPostedReel` defaults platform to the spec's first platform, which is `linkedin` on every Auctus reel, wherever it was actually posted (forge).
- `areas/learning/reels/ship-shortlist.md` is a month stale.
- `areas/reels/.gitignore` doesn't cover `reel.pollinations.mp4` (PRISM). The swap script checks for this before it runs.
- An interactive `node render.mjs` can leave an orphaned Remotion `chrome-headless-shell` behind. It happened twice in 12 renders: 4 processes, ~230 MB, after reel 5, and 5 more after reel 9. `rerender-nightly.ps1` reaps these; `render.mjs` doesn't (forge).
- FLUX.1-schnell sometimes draws lettering even though `stills.mjs` asks for "no text, no lettering" (ranks 1 and 2). The scrim hides most of it. Worth knowing before a brighter still comes along (forge).
