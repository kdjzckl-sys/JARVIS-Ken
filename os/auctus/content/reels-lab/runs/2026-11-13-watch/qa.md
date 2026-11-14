# QA: batch w1 reel specs (watch run 2026-11-13)

Rolls, 2026-11-14. Two rounds. Round 2 (final) comes first, and round 1 is kept below as written. Per the lab README, a spec that still fails a gate in round 2 is **HELD, not rendered**.

Draft-only. Nothing was voiced, rendered, posted, scheduled, liked, followed or DMed. Neither round opened an Instagram or TikTok page or watched a third-party video. Round 2's only network read was one logged-out GET of the Auctus homepage.

## Round 2 (final): verdict

| Spec | Verdict | Gates | Next |
|---|---|---|---|
| `w1-keel-inbox-decisions` | **PASS** | 7 of 7 (gate 7 under the lesson exception) | Render once renderer v2 ships `box` + `cut` |
| `w1-diagnostic-best-deals` | **PASS** | 7 of 7 (gate 7 under the lesson exception) | Render once v2 ships `box`, `zoom` and `spot`. Export the CYCLE PDF before posting |
| `w1-slow-reply-leak` | **HELD** | Fails 2 and 7 again, as in round 1. The other five pass | Don't render. TORQUE captures the calculator, and the swapped-in reel comes back as a w2 spec with a fresh QA. It doesn't get a third w1 round |

**PASS clears the spec, not a render.** reel.py is still the 11-13 21:38 v1 build. It silently drops `box`, `zoom`, `spot`, `cut` and `captions`. A v1 render of either PASS spec would be a reel nobody QA'd:
- The Keel hops would turn into identical stills crossfading into each other.
- The diagnostic's punch-in and spotlight would turn into plain stills.

Hold the render until v2 passes renderer-v2's backward-compat gate. Keel needs only build item 1 (`box`), so it can render first.

## Fix round: asked vs applied

All six round-1 fixes landed in commit d86e947d (12:30 ET). I diffed every spec against e4024cfb, and nothing else changed.

| # | Spec | Round 1 asked | Applied | How I checked |
|---|---|---|---|---|
| 1 | keel | Scene 1 VO: "Your inbox and calendar, down to what needs you. Already drafted." | Yes, word for word. Caption line 1 and the claim were rewritten to match | Diff |
| 2 | diagnostic | Shot 1 `kicker: "Sales cycle"` | Yes | reel.py line 336 takes the shot's kicker before the spec's. So the cover reads SALES CYCLE, not CYCLE DIAGNOSTIC |
| 3 | diagnostic | VO 1: "best" becomes "fastest". VO 2: "On this synthetic sample, it's 31 days from lead to signed, at a 20% close rate." | Yes, both. The hypothesis and claims were updated too | `at: "31 days"` still resolves |
| 4 | leak | Refresh three evidence strings and the line reference | Yes | Matches the live page (below) and `os/auctus/site/calculator/section.html` lines 257-260 exactly |
| 5 | leak | Scene 3 VO: "Or measure it. Our diagnostic times..." | Yes | `at: "from lead to"` still resolves |
| 6 | leak | Hold scene 2 until the calculator is captured, with the interim kicker "Slow replies" | Partly. The kicker and a `hold` field are in. The capture isn't: `screens/site/` doesn't exist, and assets.md doesn't list the calculator | `ls`, `grep` |

Round 1 made one optional suggestion: change the Keel kicker from "KEEL" to "INBOX". It wasn't taken. It isn't a gate.

## Round 2 gate matrix

| Gate | slow-reply-leak | keel-inbox-decisions | diagnostic-best-deals |
|---|---|---|---|
| 1. Real evidence for every claim; no demo number shown as a result | PASS | PASS | PASS |
| 2. Every shot is a real file in `screens/` | **FAIL**: 5 of 9 shots are text cards | PASS: 10 of 10 product shots | PASS: 7 of 7 |
| 3. Spoken lines sound like a person | PASS | PASS | PASS (flattest rhythm in the batch; see below) |
| 4. Hook lands in 1.5 s and stops a small-firm owner | PASS | PASS | PASS (narrowest audience of the three) |
| 5. Positioning framing, no pricing, right CTA | PASS | PASS | PASS |
| 6. `reel.py <spec> validate` | PASS | PASS | PASS |
| 7. Only verified techniques | **FAIL**: arithmetic-cascade stand-in | PASS* | PASS* |

\* As in round 1, both reels keep the comment-keyword CTA (les-00030 [MKT]) and cover text (les-00027). The watch run refuted both as techniques, but the lessons require them. The diagnostic's new "Sales cycle" kicker is cover text, so the same exception covers it.

## w1-keel-inbox-decisions: PASS

**Gate 1.** The VO no longer says "six".
- The count appears only as the app's own boxed line, "Six decisions, already drafted.", under the chip "Real screen · demo account · sends simulated".
- Scene 2, "Four replies you owe. One calendar clash. One invoice to chase.", reads as a reading of the screen: each count is boxed on the tab that shows it, as it's said.
- "Twelve days" is the fixture's "12 days ago and nobody has replied", described as shown.

**Gate 2.** All 10 product shots use `03`, `08` and `26` from `screens/keel/`. I redrew every crop and box on one contact sheet, and each box lands on its element:
- the "Six decisions" heading;
- Replies 4, Calendar 1 and Follow-ups 1;
- the "Why it's here" block, then the "12 days ago" lines;
- Approve, Hold and Kill;
- the receipt's "Sent by Keel 0 ... It can't send."

The `08` crop ends at y 387, above the y 600 toast. The Kill box was inferred from symmetry. It lands on Kill on the sheet, but confirm it on the first frame grab anyway.

**Gate 3.** Contractions, second person, short spoken lines. Slop score 0.0, no tells. Sentence-length variation is 0.55 (b0's three reels run 0.57-0.98).

**Gate 4.** Frame 0 reads KEEL / "What needs you, already drafted." over the real queue, with "Sends are simulated" in frame. "Inbox" is spoken at about 0.6-1.0 s (2.75 words a second from 0.25 s). Owing replies is a pain every small-firm owner has, so this would stop one.

**Gate 5.** The caption carries the one-liner and the Difference line verbatim. The CTA is the free 20-minute call, link in the bio. The only dollar figure on screen is the fixture's "Invoice 1042, $4,800.00". That's demo data under the chip, not Auctus pricing.

**Gates 6 and 7.** validate exits 0 with no WARN. Every effect is a `box`, with hard cuts between hops on the same screen (highlight hop). Estimated length is 25.9 s.

## w1-diagnostic-best-deals: PASS

**Gate 1.** "Fastest" now matches the method, which compares against the fastest quartile at each stage. VO 2 opens with "On this synthetic sample" and keeps 31 days and 20% together, per the report's own rule. Every quote re-matched in `tempo.html`, which hasn't changed since 11-13 20:36:
- "lead → agreement_signed: 31d"
- "Conversion of decided opportunities: 20% (81 signed, 326 died before signing)"
- the Removable definition
- "A 50% cut is not demonstrable from this data"
- "Measured by survival curve over 94 opportunities"

"tempo" appears 0 times in the page text; only the filename has it.

**Gate 2.** All 7 product shots are `screens/reports/tempo.html`. The source and every selector are byte-identical to round 1, so I didn't re-run round 1's headless measurements, and they stand:
- the zoom union is 318 × 96 CSS px (1.35x);
- both spotlight rows resolve;
- the box sits at y 5153, inside a window that starts at y 5096.

**Gate 3: PASS, with one measurement on the record.** No lexical tells. The deterministic scorer (`bin/slop/score.py`) still rates the VO 93.3 "heavy", on one structural feature: sentence-length variation of 0.29 against a 0.45 threshold. On a plain sentence split it's 0.32, the lowest of the six reels (leak 0.61, keel 0.55, b0 0.57-0.98). Every scene is one sentence of 10-16 words.

I don't fail it, for three reasons:
- The sample is 62 words, under the scorer's 150-word floor, and its bands are marked "convention, not measured".
- b0-keel-cant-send passed the on-box speech check and rendered, and it also scores "heavy" (74.1).
- By ear, lines 1, 2 and 4 are talk. Line 3 is a verbatim read of the report's own sentence, and the spotlight puts those exact words on screen.

**Optional polish (aston, no re-QA needed):** "**What's** removable is the gap between your median and your own best quartile." Both `spot.read` phrases and the `at` phrase stay intact as substrings. If aston takes it, re-voice scene 3 only and re-run `check` and `validate`.

**Gate 4: PASS, narrowest of the three.** Frame 0 now reads SALES CYCLE / "Which days can you cut?". That names the object round 1 found missing.
- Under it are the report title "Cycle Diagnostic — demo-brokerage" and the yellow SYNTHETIC banner. The anchor and layout are the same as b0-diagnostic-cycle's `cover.png`.
- "Fastest deals" is spoken by about 1.3 s.

Judged as the owner, it would stop an owner whose firm runs on deals with a lead-to-signed clock (inference: brokerages, title, agencies). It's weaker for an hourly-billing firm (law, accounting) that doesn't think in deals.

The two biggest text blocks in the window are still the report title and "NOT A CASE STUDY". assets.md requires the banner, and it doubles as the trust signal this reel is about. It passes, but it's the hook w2 should challenge first.

**Gate 5.** The caption carries the one-liner and the Proof posture line verbatim. The CTA is right and there's no pricing. The synthetic 41% stays on screen, unspoken, under the chip.

**Gates 6 and 7.** validate exits 0 with no WARN. The reel uses all three survivors, one effect per shot:
- `zoom` (punch-in);
- `spot` with `captions: false` (spotlight read);
- `box` with a hard cut (highlight hop).

**Length.** About 27.4 s by word count. "31" and "20%" voice as about three extra words, so it lands around 28 s. That's inside les-00029's 30 s cap with about 2 s to spare, not the 3 s reels.md estimated. Read `report.json` after the render. If it runs over, trim pauses, never the word "synthetic".

## w1-slow-reply-leak: HELD

**Gates 2 and 7 fail for the same reason as round 1.**
- Scene 2's five `card: "text"` shots aren't files in `screens/`.
- Their line-by-line build is `arithmetic-cascade`. That technique's status is "new", it was never verified, and reels.md calls it "a stand-in, not a survivor".
- The fix needed the calculator capture, which hasn't happened.

This is the second failure, so the spec is held.

**Everything else now passes.**
- **Gate 1.** The refreshed evidence matches the live page. My GET at 17:35:23 GMT returned HTTP 200 with Last-Modified 17:06:59 GMT, the build the spec cites. It shows:
  - defaults 60 / 25000 / 15 / 25 / 50;
  - `<span>Revenue leaking</span>`;
  - "Put in your own numbers; the defaults are only examples.";
  - "every formula is shown under the result";
  - four links to the free-20-minute-call Calendly event.

  `section.html` lines 257-260 hold the formula exactly as cited.
- **Gate 3.** The "Or measure it." hinge is in. VO slop score 0.0, sentence-length variation 0.61.
- **Gate 4.** SLOW REPLIES / "What a slow reply costs you." With the new kicker, the hiring email underneath reads as a slow reply, not as revenue.
- **Gate 5.** The one-liner and "What we do" are verbatim.
- **Gate 6.** Exit 0.

**Enforcement gap.** The spec's `hold` field is advisory: reel.py doesn't read it, as the field itself says. Today the hold rests only on this file and TORQUE's discipline. See cross-cutting item 2.

**Unblock path, in order:**
1. **TORQUE captures `screens/site/calculator.html`** per renderer-v2's "Calculator source", and lists it in assets.md.
   - Capture the section only, because the landing page carries pricing.
   - `.reveal` must be visible, and `<details class="calc-math" open>` must be set.
   - Renderer-v2's check values are stale. The live defaults are 60 / $25,000 / 15% / 25% / 50%, which put `#c-leak` at $675,000 (60 × 12 × 0.15 × 0.25 × 25,000). Use that only as a frame-grab check, never on screen as a result.
2. **aston swaps scene 2 for highlight hops on the four input rows.**
   - The DOM order is inquiries (line 96), value (100), cold (106), close (113). Either the value hop jumps back up, or the VO is reordered to match.
   - No zoom on the default `#c-leak` dollar figure.
3. **The swapped reel is a new spec (w2)** and gets its own two QA rounds.

Fallback: post the card version as an acknowledged off-rule test. That's Kenneth's call only, and it overrides this hold only if he makes it.

## Cross-cutting (round 2)

1. **Renderer v2 is the critical path for both passes.** Keel needs build item 1 (`box` + `cut`, about 3 h). The diagnostic needs all three, per renderer-v2's estimates: `box` 3 h, `zoom` 6 h, and `spot` 3 h after zoom. Run the backward-compat gate before the first line of v2 code: the b0 frame and caption hashes, plus `framemd5`.
2. **Make `hold` a hard stop.** One guard in reel.py's `build` that refuses a spec with a non-empty `hold` turns a QA verdict into something the tool enforces. Owner: TORQUE, Class C.
3. **techniques.json doesn't record the verification.**
   - The three survivors still read `"status": "new"`.
   - The nine refuted techniques read new, partial or built. For example, `comment-keyword-cta` reads "partial" and `two-tier-cover-kicker` reads "built".
   - The word "refuted" appears 0 times in the file, though its own `about` says to retire an entry with a status and a reason.

   The learn step reads this file. Until aston writes the verdicts in, w2 can pick a refuted technique off its stored status. Owner: aston, before w2.
4. **The pattern labels overstate what's in the reels.**
   - `chore-then-after` lists the refuted whip, before-after line and numbered beats.
   - `result-first-then-how` lists the refuted cursor typing and motion-every-2s.
   - The specs implement only the survivors, per `requires` and reels.md.

   When the learn step scores these reels, it should credit the survivor-only variant, not the pattern's full list.
5. **Still open from round 1, for Kenneth.**
   - Which viewer the hook bar is judged against. The README says a small professional firm, positioning says mid-market, and the diagnostic's only report is a brokerage.
   - "We" in the reels vs positioning's "I".
   - The Instagram bio's Calendly and calculator tiles. Checking them needs an Instagram page, which is out of bounds for this step.
   - This round's run brief still described Auctus as "for owner-run businesses". The positioning file records your 11-14 choice of mid-market, and gate 5 was judged against that file.
6. **Before posting (not gates).**
   - **CYCLE:** export the PDF with the banner intact and without "tempo" in the filename.
   - **KEEL:** the give exists (`os/auctus/content/saas-video/2026-11-12-auctus-products-16x9.mp4`, 17.4 MB, 11-12).
   - **LEAK:** the calculator is live.

## What I checked in round 2, and how

- **Fix round:** `git diff e4024cfb d86e947d` on the three specs.
- **Validate:** `py -3.14 bin/auctus/reels/reel.py <spec> validate` on all three. Each exited 0 with no WARN or ERROR, with 1,094-1,108 MB free.
- **Renderer-v2 spec rules, scripted this time** (round 1 did them by hand). 0 errors on all three. The script checked:
  - one effect per shot, and none on cards;
  - `sel`/`text` only on HTML;
  - `cut` values;
  - `captions` is a boolean;
  - `zoom` fields;
  - every `at` and `spot.read` phrase appears in its scene's VO.
- **PNG geometry:** all 11 PNG shots (10 Keel, 1 leak) cropped, boxed and checked by eye on one contact sheet. The script is in the session scratchpad, not the repo.
- **Sources unchanged since round 1:** reel.py (11-13 21:38), the Keel PNGs and `tempo.html` (11-13 20:36), and assets.md (11-13 20:59).
- **Voice:** `bin/slop/score.py` on each VO and caption, with the three b0 VOs as a baseline, plus sentence-length variation per reel. The Keel and diagnostic captions score 0.0. The leak caption scores 78.9, on paragraph-length uniformity alone; captions aren't spoken lines.
- **No copying:** every VO line and headline checked against the 67 watch-run files for shared 5-word runs. None found.
- **Live site:** one logged-out GET of `https://auctussystemsops.com/`. I read only:
  - the `<title>` ("AI consultancy for mid-market companies | Auctus Systems & Ops");
  - the calculator's defaults, labels and intro line;
  - the Calendly links.

---

## Round 1 (2026-11-14, as written)

Rolls, 2026-11-14. This is the lab's QA step for the three `w1-*` specs in `os/auctus/content/reels-lab/specs/`, checked against the seven gates in the run brief. Draft-only: nothing was voiced, rendered, posted, scheduled, liked, followed or DMed. No Instagram or TikTok page was opened. The only network read was one logged-out GET of the Auctus homepage.

**Context.** `w1-slow-reply-leak` is the distribution reel for the revenue-leak and time-savings calculator Kenneth asked for on the website. That calculator is live: `auctussystemsops.com` returned HTTP 200 with `Last-Modified: Sat, 14 Nov 2026 17:06:59 GMT` and `id="calculator"` present.

### Verdict

| Spec | Verdict | Why, in one line | Fix owner |
|---|---|---|---|
| `w1-keel-inbox-decisions` | **FIX** (one VO line) | The hook speaks the fixture's "six" as if it were the viewer's inbox. Everything else passes. | aston |
| `w1-diagnostic-best-deals` | **FIX** (cover + two VO lines) | The cover doesn't say *which* days, and it sits on a "NOT A CASE STUDY" banner. One VO line reads like a caption. | aston |
| `w1-slow-reply-leak` | **HOLD** for the calculator capture | 5 of its 9 shots are typographic cards, not real screens. Its core 8 s is an unverified technique (arithmetic cascade) labelled "hop timing". The claim evidence went stale when the site redeployed at 17:06 GMT. | TORQUE (capture), then aston |

None of the three can render yet anyway. Renderer v2 (`box`, `zoom`, `spot`, `cut`) isn't built, and v1 silently drops those fields (reels.md pre-flight 1). These verdicts are about the specs.

### Gate matrix

| Gate | slow-reply-leak | keel-inbox-decisions | diagnostic-best-deals |
|---|---|---|---|
| 1. Real evidence for every claim; no demo number shown as a result | FAIL (minor): the claims are true but 3 evidence quotes are stale | **FAIL**: hook line | PASS |
| 2. Every shot is a real file in `screens/` | **FAIL**: 5 text cards | PASS | PASS |
| 3. Spoken lines sound like a person | PASS (one polish) | PASS | **FAIL** (minor): VO 2 |
| 4. Hook lands in 1.5 s and stops a small-firm owner | PASS | PASS | **FAIL** |
| 5. Positioning framing, no pricing, right CTA | PASS | PASS | PASS |
| 6. `reel.py <spec> validate` | PASS (exit 0, 0 WARN) | PASS (exit 0, 0 WARN) | PASS (exit 0, 0 WARN) |
| 7. Only verified techniques (punch-in, highlight-hop, spotlight-read) | **FAIL**: card cascade | PASS* | PASS* |

\* All three use the comment-keyword CTA and the kicker-plus-headline cover, and the watch run refuted both. The specs keep them because of lessons, not watch-run evidence. That's a documented exception, not a fail; see Cross-cutting 1.

---

### w1-keel-inbox-decisions: FIX

**Gate 1, FAIL. The hook presents a demo count as the viewer's outcome.**
- Scene 1 VO: "Your inbox and calendar, down to six decisions." Six is the fixture account's count (`03-queue-first-card.png`: "Six decisions, already drafted."). Said in the second person, it promises that *your* inbox comes down to six. That's a demo number presented as a result, which assets.md bars.
- It also puts a spoken number in the first 3 s (about 2.3 s in), and number-in-first-3s is a refuted technique.
- **Fix:** change the scene 1 VO to **"Your inbox and calendar, down to what needs you. Already drafted."** That's 10 words, the same length as the original, and it mirrors the cover headline. The boxed screen line "Six decisions, already drafted." stays: it's the app's own text, and the chip already says "demo account". Re-voice scene 1 only. No `at` phrases change.
- Scene 2 ("Four replies you owe. One calendar clash. One invoice to chase.") can stay. With the new hook, it reads as a walkthrough of the demo screen.

**Everything else passes.**
- **Screens:** every crop and box was drawn on the real PNGs and checked by eye. Each box lands on its element, and that includes the Kill box renderer-v2 inferred from symmetry (x 32-190, y 722-770 on `03`).
  - The `08` crop (y 88-387) stays above the y 600 toast.
  - "Sends are simulated" is in the cover frame.
- **Claims:** I checked these against the screens:
  - tabs: Replies 4, Calendar 1, Follow-ups 1;
  - the "Still open in your head" label;
  - "Why it's here" on 07, 08 and 09;
  - "12 days ago and nobody has replied";
  - Kill / Hold / Approve;
  - "Sent by Keel 0 ... read-only. It can't send."

  The caption's "next open slot already picked" is on `07`: "3:00 pm is the next open slot on your calendar that day." The KEEL give, `saas-video/2026-11-12-auctus-products-16x9.mp4`, exists, and its script covers the reply, nudge, calendar move, receipt, lead engine and diagnostics.
- **Hook (gate 4):** "What needs you, already drafted." goes over the queue at frame 0, and "inbox" is spoken by about 1 s. Inbox load is a small-firm owner's pain, so it stops one. Optional: the kicker "KEEL" is a product name the viewer doesn't know yet. "INBOX" would do the two-tier cover's job better.

### w1-diagnostic-best-deals: FIX

**Gate 4, FAIL. The cover doesn't say what the days are.**
- Frame 0 reads CYCLE DIAGNOSTIC / "Which days can you cut?". It sits over the report's title, "Cycle Diagnostic — demo-brokerage", and a banner that fills most of the window: "SYNTHETIC — MECHANISM DEMO, NOT A CASE STUDY".
- Judged as the owner of a small professional firm: "which days" has no object (workdays? staff days?), and the biggest words on screen say "demo" and "not a case study". Sales cycle doesn't come in until "lead to signed", about 5 s in.
- **Fix:**
  - Give shot 1 `"kicker": "Sales cycle"` and keep the headline.
  - Or change the headline to **"Which sales-cycle days can you cut?"** (6 words).
  - The banner has to stay (assets.md: SYNTHETIC banner in the first report shot), so the words around it have to do the work.

**Gate 3, FAIL (minor). VO 2 reads like a caption.**
- "This synthetic sample: 31 days from lead to signed, at a 20% close rate." The colon construction is written English, not speech.
- **Fix:** "**On this synthetic sample, it's 31 days from lead to signed, at a 20% close rate.**" It's still labelled synthetic aloud, and the `at: "31 days"` phrase survives. Re-voice scene 2.

**Gate 1, PASS, with one wording fix.**
- Every report claim matches `screens/reports/tempo.html` word for word:
  - "lead → agreement_signed: 31d";
  - "Conversion of decided opportunities: 20% (81 signed, 326 died before signing)";
  - "Those two numbers are quoted together and always will be";
  - the Removable definition;
  - "A 50% cut is not demonstrable from this data";
  - "Measured by survival curve over 94 opportunities";
  - the monthly re-run and the three void conditions.
- "Your **best** deals" stretches the method a little. The report means your fastest quartile *at each stage*, not your best deals overall, and an owner can hear "best" as "biggest". Change VO 1 to "**Your fastest deals already show which days you can cut.**" (same length). The 11-12 claim-checked script used "best deals", so this is a tightening, not a correction.
- Scene 4 leaves "41% reduction — PARTIAL." in frame, unspoken. That's acceptable with the "Real report · synthetic data" chip on.

**Gate 2, PASS (measured).** I ran headless Chromium at 430 px with renderer-v2's `BOX_JS`. Every target resolves inside its shot's window:
- zoom: both p:nth-of-type(2) and (3) match, the cycle line and the conversion line. The union is 318 × 96 CSS px, 1.35x;
- spot row 1: "Removable is the gap between your";
- spot row 2: "median and your own best quartile at that";
- box: the 50% paragraph, at y 5153, inside a window starting at y 5096.

The selector does what reels.md says it does. The blockquote's `<p>` isn't a child of `main`, so nth-of-type counts correctly.

**Gate 7, PASS.** Punch-in, spotlight read and highlight hop, each on HTML only, as renderer-v2 correction 4 requires. The zoom shot is entered with a fade after a pushed still, per renderer-v2.

**Before posting:** the CYCLE give still needs the PDF export (reels.md pre-flight 4), with the banner intact and no "tempo" in the filename.

### w1-slow-reply-leak: HOLD

**Gates 2 and 7, FAIL. The core of the reel isn't a real screen, and its motion isn't a verified technique.**
- Scene 2's five shots are `card: "text"` shots (the formula built line by line). They use no file in `screens/`. b0-lead-engine-blank used text cards and assets.md bans mock UI, not type, but gate 2 asks for a real file on every shot.
- The build-up is the `arithmetic-cascade` technique: status "new", never verified. Its own caveat in techniques.json says faceless math on static cards "only works with the motion techniques". reels.md labels it "hop timing ... a stand-in, not a survivor". That's honest about the stand-in, but it's still 8 of the reel's 26 s on an unverified technique.
- **Fix (recommended).** Capture the live calculator, which is now deployed: `screens/site/calculator.html`, per renderer-v2's "Calculator source", with `.reveal` visible and `<details open>`. List it in assets.md, then run reels.md's swap-in so the hops are highlight-hops, a survivor, on real UI. Three corrections to that swap-in:
  1. **It hops three fields and the VO names four.** Add `.f:has(#c-val)` at "A new client's".
     - In DOM order, value sits second (inquiries, value, cold, close), so that hop jumps back up.
     - Check that all four rows fit one 330 CSS px window at 430 px. If they don't, split across two anchors.
  2. **Don't zoom on `#c-leak` on "That's your leak".** On the page's defaults that row shows a dollar figure: $675,000 on today's defaults, computed from the page's own formula 60 × 12 × 15% × 25% × $25,000. Punching in on it while the voice says "your leak" presents an example input as the viewer's result, which gate 1 bars.
     - Zoom to the formula line (`#c-math` row 1) instead.
     - Or keep the `#c-leak` zoom with the chip reading "Live site · example inputs" and a VO that says "on example numbers".
  3. **Renderer-v2's frame-grab check values are stale.** It expects the 40 / $5,000 / 25% / 20% defaults and outputs of $120,000 / $60,000 / 576 / $83,040. The live page now defaults to 60 / $25,000 / 15% / 25% / 50%. Re-read the expected outputs from the page before using them as the check.
- **Fallback, Kenneth's call.** If the capture can't happen this week, keep the cards. Relabel the beat in reels.md as "v1 text-card build (unverified motion)", and post the reel as the batch's acknowledged off-rule test.

**Gate 1, FAIL (minor). The claims are true, but the evidence quotes are stale.** The live page changed after the 16:39 GMT fetch in the spec:

| Spec evidence says | Live page now (17:06:59 GMT build) and local `os/auctus/site/calculator/section.html` |
|---|---|
| Output label "Revenue leaking from leads that go cold" | `<span>Revenue leaking</span>` (the group label "Leads that go cold" sits above the inputs) |
| "Put in your own numbers. The defaults are only examples." | "Put in your own numbers; the defaults are only examples." |
| Prefilled 25%, 20% and 50% | Prefilled 15% cold, 25% close, 50% win-back; 60 inquiries; $25,000 |
| Formula at section.html lines 172-174 | Formula at lines 257-261: `coldYr = inq * 12 * cold`, `lostClients = coldYr * close`, `leadLeak = lostClients * val` |

The four field labels and the formula are unchanged, so "Four numbers tell you" and every caption line still hold. **Fix:** refresh the three evidence strings and the line reference in the spec's `claims`.

**Cover coherence (not a gate fail; fix it with the capture).** The cover sets REVENUE LEAK over `09-card-reply.png`. That card shows "Sam wrote 6 days ago ("Design exercise")" and, below it, "my take on the restock flow exercise": a candidate's take-home, not a client inquiry. An owner who pauses sees a hiring email labelled as a revenue leak.
- The calculator capture fixes this: its own heading reads "What slow replies and busywork cost you a year."
- Until then, set shot 1's kicker to "Slow replies".

**Gate 3, PASS (one polish).** VO 3 says "real" twice, and the cut from the formula to the diagnostic has no spoken hinge. Suggest: "**Or measure it. Our diagnostic times the real wait in your CRM, from lead to first conversation.**" The `at: "from lead to"` phrase survives.

**Gates 4, 5, 6 PASS.**
- **Hook:** the headline sits on frame 0, and "slow reply" is spoken by about 1.5-2 s. It's a money question an owner recognizes.
- **Evidence for the scene 3 claim:** the stage definition ("Two-way contact: The human answered", `os/auctus/gaas/cycle-models.json`) supports "lead to first real conversation". The boxed "Lead captured 4d / 2d / 2d" row resolves inside the x 44 / w 512 window (the page overflows to 561 px at 430).

---

### Cross-cutting

1. **Two refuted techniques are kept on lesson grounds (gate 7 exception).**
   - **Comment-keyword CTA.** The watch run refuted it on n = 1. It's kept because of les-00030 [MKT], which I checked in `bin/loops/lessons/aston-content.md`: n = 89, 5 accounts, 4/4 agree, save rate 1.76% vs 0.66%, "borrowed from other accounts, not our audience".
   - **Kicker-plus-headline cover.** Kept because of les-00027 (n = 365).
   - Both are defensible, but neither is a survivor. The playbook's first A/B (spoken keyword vs spoken call, nothing else changed) settles the CTA. If the keyword loses on our own posts, the [GT] rule overrules the lesson.
2. **`validate` is necessary, not sufficient.** reel.py's `validate` is v1. It never reads `box`, `zoom`, `spot`, `cut` or `captions`. I applied renderer-v2's spec-level rules by hand, and all three specs pass:
   - one effect per shot;
   - no effect on a card;
   - `sel` and `text` only on HTML;
   - `cut` set only to "hard";
   - `captions` is a boolean;
   - `zoom` has `to`, `ease: out` and `dur: 0.45`;
   - both `spot.read` phrases are in the VO.

   TORQUE should add these checks to `validate` with the v2 build, so the next batch doesn't depend on a hand check.
3. **Positioning is now live, so reels.md pre-flight 7 is resolved.** The live `<title>` reads "AI consultancy for mid-market companies | Auctus Systems & Ops". All three captions use the core lines verbatim:
   - leak: one-liner plus "What we do";
   - Keel: one-liner plus "Difference";
   - diagnostic: one-liner plus "Proof posture".

   The end-card brand is reel.py's "Auctus Systems & Ops · AI consultancy". No pricing appears in any VO, card, caption or crop. The only dollar figure on screen is the Keel fixture's "Invoice 1042, $4,800.00", which is demo data, not Auctus pricing. The CTA is the free 20-minute call, "link's in the bio".
4. **For Kenneth: who the hook is judged against.**
   - The lab README (and this QA brief) judge hooks as "the owner of a small professional firm".
   - The positioning file records your 11-14 choice of **mid-market** ($10M-$1B), and the captions say that.
   - The diagnostic reel's only report is a real-estate brokerage ("demo-brokerage", MLS, listing agreement).

   Those are three different viewers. Pick one for the w2 hook bar.
5. **For Kenneth: "we".** The reels speak as "we" (b0 precedent). Positioning says the site keeps "I" and "don't claim a team". "We" for a company is conventional, and an AI voice saying "I" would be claiming to be you. Leave it unless you want it changed.
6. **Still unverified:** the Instagram bio's Calendly tile and the planned calculator tile. Checking them needs an Instagram page, which is out of bounds for this step. Confirm by hand before the first w1 post (lab README).

### What I checked, and how

- I read the three specs, `reels.md`, `renderer-v2.md`, `playbook.md` (verification lines), `techniques.json`, `assets.md`, the positioning file and the lab README.
- Validate: `py -3.14 bin/auctus/reels/reel.py <spec> validate` ran on all three. Each exited 0 with no WARN or ERROR lines. The loader re-created the empty, gitignored `renders/w1-*` folders.
- HTML geometry: headless Chromium (Playwright, from py -3.14), viewport 430 × 932, DPR 2.5. I used reel.py's `ANCHOR_JS` and renderer-v2's `BOX_JS` on `tempo.html`, plus a per-character pass to read the spotlight rows. The script is in the session scratchpad, not the repo.
- PNG geometry: I cropped every Keel shot to its `crop`, drew its `box`, and checked all 10 Keel product shots and the 09 cover by eye.
- Claims: against the screens, `tempo.html`, `os/auctus/gaas/cycle-models.json`, `os/auctus/site/calculator/section.html`, `os/auctus/content/saas-video/2026-11-12-script.md`, and the lesson ledger.
- Live site: one logged-out GET of `https://auctussystemsops.com/`. It returned HTTP 200 from Vercel at Date 17:23:10 GMT (`Last-Modified` 17:06:59 GMT). I read only the `<title>`, the calculator's defaults, its labels and its intro line.

### Fix round (one, per the lab README)

| # | Spec | Change | Re-voice |
|---|---|---|---|
| 1 | keel-inbox-decisions | Scene 1 VO: "Your inbox and calendar, down to what needs you. Already drafted." | scene 1 |
| 2 | diagnostic-best-deals | Shot 1 `kicker: "Sales cycle"`, or headline "Which sales-cycle days can you cut?" | none |
| 3 | diagnostic-best-deals | Scene 1 VO "best" → "fastest"; scene 2 VO "On this synthetic sample, it's 31 days from lead to signed, at a 20% close rate." | scenes 1-2 |
| 4 | slow-reply-leak | Refresh the claim evidence (table above) | none |
| 5 | slow-reply-leak | Scene 3 VO: "Or measure it. Our diagnostic times the real wait in your CRM, from lead to first conversation." | scene 3 |
| 6 | slow-reply-leak | HOLD scene 2 until `screens/site/calculator.html` is captured. Then swap in with four box hops (add `#c-val`) and no zoom on the default `#c-leak` dollar figure. Interim: shot 1 kicker "Slow replies". | none until swap |

Specs that still fail a gate after this round are held, per the README.
