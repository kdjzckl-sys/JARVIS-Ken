# w1: three Auctus reels built on what won (watch run 2026-11-13, Apply step)

Aston, 2026-11-14. Three reel specs, built from `playbook.md` and `renderer-v2.md` in this folder and framed by `os/auctus/positioning/2026-11-13-ai-consultancy.md`.

**Status: draft only.** Nothing was voiced, rendered, posted, scheduled or sent. All three specs pass `reel.py ... validate` with 0 errors and 0 warnings. vo, check, frames and build were not run.

| Spec | Idea | Pattern | Target metric | Length (est.) | Needs (v2) |
|---|---|---|---|---|---|
| `specs/w1-slow-reply-leak.json` | What a slow reply leaks, with the site calculator as the give | `money-question-cascade` | saves per 1k reach | 25.9 s | `box` |
| `specs/w1-keel-inbox-decisions.json` | Keel drafts the decisions waiting in an owner's inbox | `chore-then-after` | 3-second holds per 1k reach | 25.6 s | `box` |
| `specs/w1-diagnostic-best-deals.json` | The diagnostic that finds the days in a sales cycle | `result-first-then-how` | average watch time | 26.7 s | `zoom`, `spot`, `box` |

**How the lengths were estimated.** From b0's real `report.json` timelines:
- body speech at 2.75 words a second, and the CTA at 2.24;
- the voice starts at 0.25 s;
- 0.3 s between scenes;
- a 1.6 s end-card tail.

All three land inside lesson les-00029's 16-30 s band, with at least 3 s to spare.

## What "won", and what that means here

`renderer-v2.md` records the adversarial check on the playbook's techniques. Only three survived, and they're the only motion these reels use:

| Survivor | Spec fields | Where it works today |
|---|---|---|
| **Highlight hop** (priority 84) | `box`, plus `cut: "hard"` between hops on the same screen | Every source: Keel PNGs, lead-gen PNGs, report HTML |
| **Punch-in** (88) | `zoom` | Report HTML only. Keel PNGs are 1x and go soft past about 1.1x. |
| **Spotlight read** (64) | `spot`, plus `captions: false` | Report HTML only |

Nine techniques were refuted: motion-every-2s, pain-artifact-on-screen, cursor-live-typing, whip-into-the-after, before-after-line-one, numbered-beats, comment-keyword-cta, number-in-first-3s and two-tier-cover-kicker. So:
- **No whips and no `transition` field.** Scene changes keep v1's 0.25 s fade, and hops use hard cuts.
- **No typing beats and no "1 of 3" chip counters.**
- **No "you used to... now" opening lines.**
- **Beats with no survivor stay plain v1:** a pushed still or the end card. I didn't fill them with unverified effects.

**Three things stay because a lesson requires them, not because of the watch run:**
- **Cover text (les-00027, n=365).** Every cover carries a kicker and headline on frame 0. The refuted cover technique was the two-tier *style*; the requirement for text comes from the lesson.
- **Under 30 s (les-00029).**
- **A comment keyword (les-00030 [MKT], n=89, 4/4 accounts).** The watch run's evidence for it was thin (one TikTok), but the lesson rests on separate market-lab data and is a hard constraint. Each reel says its keyword aloud. The end card carries the same words as its headline, and the free 20-minute call as its CTA, as the playbook's formula does. If the two asks dilute each other, the playbook's first A/B settles it: spoken keyword vs spoken call, nothing else changed.

**The keyword gives are real artifacts.** The give is named in a few words aloud and itemized in the caption, which follows lesson les-00041 without spending seconds on it.

| Keyword | Give | Status |
|---|---|---|
| LEAK | The calculator link | Live at auctussystemsops.com/#calculator, checked 2026-11-14 |
| KEEL | The full 75-second product demo | `os/auctus/content/saas-video/2026-11-12-auctus-products-16x9.mp4`, claim-checked 11-12 |
| CYCLE | The full sample report | Exists, but **needs a PDF export** before posting (see the pre-flight list) |

Kenneth answers keyword comments by hand. Nothing is automated.

## The hook in the first 1.5 s

In all three, frame 0 (`cover.png`) already carries the hook as text over a real screen. The voice starts at 0.25 s and has said the hook noun by about 1.5 s.

| Reel | Frame 0 | First words (time est.) |
|---|---|---|
| Slow reply | REVENUE LEAK / "What a slow reply costs you." over a Keel card, with the line "Sam wrote 6 days ago ... has not had a reply." already boxed | "What does a slow reply..." ("slow reply" at about 1.3-1.7 s) |
| Keel | KEEL / "What needs you, already drafted." over the queue, with "Six decisions, already drafted." boxed and "Sends are simulated" in frame | "Your inbox and calendar..." (about 1.6 s) |
| Diagnostic | CYCLE DIAGNOSTIC / "Which days can you cut?" over the report title and its SYNTHETIC banner | "Your best deals already..." (about 1.7 s) |

---

## Reel 1: `w1-slow-reply-leak`

**Hypothesis.** Asking the owner to price their own slow replies, with the four inputs on screen, earns more saves than a product demo, because it's a formula they come back to.

**Why this pattern.** `patterns.json` names `money-question-cascade` as "the natural calculator reel" and its CTA as "comment keyword for the calculator link".

**The constraint that shaped it.** The calculator isn't in `screens/` or `assets.md`, so it's NEEDS CAPTURE. The cascade therefore runs on typographic cards carrying the calculator's real formula, not on its UI.

| Time (est.) | Beat (formula slot) | Screen | Technique | Why |
|---|---|---|---|---|
| 0.0-4.3 s | Cover + hook line: "What does a slow reply cost you? Four numbers tell you." | `keel/09-card-reply.png`, crop y 92-391 | **Highlight** (`box` on "Sam wrote 6 days ago ... has not had a reply.", lit from frame 0) | The only real screen in the asset set that literally says a reply is late. Boxing it on the cover makes the pain readable before the voice finishes the question. The VO never calls Sam a lead: it's a candidate's email on the fixture account, and the reel only claims it's a slow reply. |
| 4.6-12.9 s | Name it, then the cascade: inquiries, the share that go cold, close rate, client value, times twelve | 5 text cards; the lines build up one at a time | **Hop timing** (`cut: "hard"` on each `at` word: "The share", "Your close rate", "A new client's", "Times twelve") | Each input appears on its word, which is the hop's hard-cut timing applied to a card. That's a stand-in, not a survivor: `box` isn't allowed on cards, and the real calculator rows can't be shown yet. The cards show the formula with **no values**. The calculator's prefilled 25%, 20% and 50% are never spoken or shown, so no number lands as a fact about the viewer. |
| 13.2-16.5 s | Hinge to the measured version | `reports/tempo.html` at "Cycle Diagnostic" | Plain v1 still (fade in) | assets.md requires the SYNTHETIC banner in the first shot of each report. This shot exists to carry it. |
| 16.5-18.7 s | Proof: "from lead to first real conversation" | `tempo.html` at "2. Where the days sit", x 44, w 512 | **Highlight** (`box` on the "Lead captured" row) | In the stage model that row is lead → two-way contact ("The human answered"), which is exactly the wait a slow reply creates. The selector is scoped to the first table (`main > table:nth-of-type(1) tbody tr:nth-child(1)`). A bare `tbody tr:nth-child(1)` unions the first row of all three tables into one 3,431 px box (measured). |
| 19.0-24.3 s | CTA: "Comment LEAK for the calculator. Free twenty-minute call, link's in the bio." | End card: "Comment LEAK for the calculator." / Free 20-minute call / Link in bio | v1 end card | The keyword's give is the reel's own subject. Instagram caption links don't click, so DMing the link is a real service. |
| 24.3-25.9 s | Tail | End card | | |

**Swap-in once the calculator is captured.** TORQUE writes `screens/site/calculator.html` per renderer-v2's "Calculator source" section and lists it in assets.md. Then replace the five cards with one calculator shot and three box hops on `.f:has(#c-inq)`, `.f:has(#c-cold)` and `.f:has(#c-close)`. After that:
- a `zoom` to `.calc-row:has(#c-leak)` on "That's your leak";
- a `spot` on `#c-math` row 1, which needs `<details open>`.

The VO doesn't change.

## Reel 2: `w1-keel-inbox-decisions`

**Hypothesis.** An owner's open loops, shown as a short list of drafted decisions, each lit as it's named, hold the first 3 seconds better than b0's can't-send curiosity hook on the same product.

**Why this pattern.** `chore-then-after` is rank 1 for faceless screen reels, with "Keel" as its best fit. Its whip and its "you used to" opening line were refuted, so the chore is named in plain words over the real queue, and each item is lit with a hop.

**Every effect is `box`.** Keel's PNGs are 390 x 844 at 1x: a punch-in or spotlight past about 1.1x goes soft, per renderer-v2 correction 4. Highlight hops are the one survivor that works on them today.

| Time (est.) | Beat (formula slot) | Screen | Technique | Why |
|---|---|---|---|---|
| 0.0-3.9 s | Cover + hook line: "Your inbox and calendar, down to six decisions. Already drafted." | `keel/03`, crop y 0-299 | **Highlight** (`box` on the in-app heading "Six decisions, already drafted.", from frame 0) | The voice says what the screen says. "Sends are simulated" stays in frame at the top. "Inbox *and calendar*" because one of the six comes from the calendar; "inbox" alone would overclaim. |
| 4.2-8.2 s | Name it, three items: "Four replies you owe. One calendar clash. One invoice to chase." | `keel/03`, crop y 410-700 (the app's "Still open in your head" tab bar) | **Highlight hop** ×3, hard cuts at "One calendar" and "One invoice" (Replies 4, Calendar 1, Follow-ups 1) | This is the purest use of the hop: a spoken list mapped one-to-one to real UI. The headline reuses the app's own label, "Still open in your head", which names the avoidance frame without writing new copy. |
| 8.5-13.6 s | Proof beat: "Each one says why it's there, like an invoice nobody's answered in twelve days." | `keel/08`, crop y 88-387 (above the y 600 toast) | **Highlight hop** ×2: the "Why it's here" block, then a hard cut at "twelve days" to the "12 days ago and nobody has replied" lines | The second hop narrows from the section to the line that carries the number, so the eye lands on "12 days" as it's said. That's a fixture figure, described as shown. |
| 13.9-15.7 s | Proof beat: "You approve, hold, or kill." | `keel/03`, crop y 534-833 | **Highlight hop** ×3: Approve, then a hard cut on "hold" and on "or kill" (renderer-v2's measured boxes) | Renderer-v2's worked example, used verbatim. The Kill box is inferred from symmetry; renderer-v2 flags it for a frame-grab check. |
| 15.7-17.9 s | Payoff: "Nothing goes out on its own." | `keel/26-receipt`, crop y 470-769 | **Highlight** (`box` on "Sent by Keel 0. Keel's Google access is read-only. It can't send."), fade in | The trust line is a real receipt line, not an assertion. The receipt's 0 is structural (read-only access), not a demo result. |
| 18.2-24.0 s | CTA: "Comment KEEL for the full demo. Free twenty-minute call, link's in the bio." | End card | v1 end card | The give is the 11-12 product video. Its Keel scenes are this reel's screens, at full length. |
| 24.0-25.6 s | Tail | | | |

**No bookend.** The callback slot was cut for length. The receipt beat does that job: it's the queue's outcome.

## Reel 3: `w1-diagnostic-best-deals`

**Hypothesis.** Telling the owner their own best deals already show the cuttable days holds attention longer than b0's "how long does a deal take?" question on the same report.

**Why this pattern.** `result-first-then-how` lists the diagnostics as its best fit. It's the only reel that can use all three survivors today, because `tempo.html` is HTML: the 3x layer comes from Chromium at a higher DPR, not from upscaling.

| Time (est.) | Beat (formula slot) | Screen | Technique | Why |
|---|---|---|---|---|
| 0.0-3.9 s | Cover + hook line: "Your best deals already show which days you can cut." | `tempo.html` at "Cycle Diagnostic" (title and SYNTHETIC banner) | Plain v1 still | The banner has to be in the first report shot. The hook is a statement of the method (Removable = your median minus your own best quartile), not a promise of a result. "Tempo" is the internal codename (how-tempo-works, rule 1), so nothing on screen or in the VO uses it. |
| 4.2-5.3 s | Result first, context: "This synthetic sample:" | `tempo.html` at "1. What your cycle actually is" | Plain v1 still (fade in) | Gives the eye the section before the punch-in, as renderer-v2's example does. Renderer-v2 says to enter a zoom shot with a fade after a pushed still, or the 2% push snaps (about 9 px). |
| 5.3-9.3 s | Result: "31 days from lead to signed, at a 20% close rate." | Same anchor | **Punch-in** (`zoom` to the union of the cycle line and the conversion line, ease out, 0.45 s, on "31 days") | The punch-in makes the report's key line legible on a phone. Its target is **both** lines, because the report's own rule is that cycle time and conversion "are quoted together and always will be". Zooming on the 31d alone would break the report's rule in the report's own reel. Both are synthetic, and the VO says "synthetic sample". |
| 9.6-14.0 s | How: "Removable is the gap between your median and your own best quartile." | `tempo.html` at "Removable is the gap" | **Spotlight read** ×2: row 1 ("Removable is the gap between your"), then a hard cut at "median and your" to row 2. Captions off. | The voice reads the report's sentence word for word while the frame pans along the sharp line, so the definition is visibly the product's, not the narrator's. The row splits were measured at 430 px. It's a two-row read behind a hard cut, as renderer-v2 suggests for wrapped lines. |
| 14.2-19.0 s | Payoff and honesty: "And if the cut you want isn't in your data, it says so." | `tempo.html` at "41% reduction" | **Highlight hop**: plain, then a hard cut to a `box` on "A 50% cut is not demonstrable from this data..." at "isn't in your data" | A diagnostic that refuses to sell days you've never hit is the trust beat (like b0's "No forecast"). The 41% stays on screen as part of the synthetic report and is never spoken. |
| 19.3-25.1 s | CTA: "Comment CYCLE for the sample report. Free twenty-minute call, link's in the bio." | End card | v1 end card | The give is the report the viewer just watched. The caption itemizes it: stage table, removable days, build list, and the three conditions that void a result. |
| 25.1-26.7 s | Tail | | | |

---

## Rules these specs hold to

- **Screens.** Only files in `os/auctus/content/reels-lab/screens/`. The crops stay above y 600 on Keel 08 and 09, and the SYNTHETIC banner is in the first shot of each report. Every product shot carries a chip: "Real screen · demo account (· sends simulated)" or "Real report · synthetic data". Cards hide the chip, because they're not product shots.
- **Claims.** Every spoken line, headline, card line and caption claim is in the spec's `claims` list, with the file, line or live page that proves it.
- **Demo numbers.** They're never presented as results.
  - Keel's 6, 4 and 12 are described as what the fixture screen shows.
  - The report's 31 days and 20% are introduced as "this synthetic sample".
  - The leak reel shows a formula with no values.
- **No invented numbers or URLs.**
  - The only URL used is auctussystemsops.com/#calculator. I fetched it logged-out on 2026-11-14 (HTTP 200, Vercel, Last-Modified 16:39 GMT). `<section ... id="calculator">` is present, with the defaults 40 / $5,000 / 25% / 20% / 50% / 3 / 10 h / $40 / 40%, a 48-week year, and the Book button pointing at the free-20-minute-call event.
  - The end card's auctussystemsops.com is reel.py's own, unchanged.
- **Voice.** The host AI voice, talk style, second person. It never says "I used to", and "AI" is never the hook word. It says "we", as b0 does: positioning keeps "I" for Kenneth's own surfaces, and an AI voice saying "I" would be claiming to be him.
- **No pricing anywhere.** The CTA is the free 20-minute call, link in bio.
- **Positioning.** Captions use the core lines verbatim: "AI consultancy for mid-market companies", plus one difference or proof line each.
  - The run brief said "owner-run businesses". The positioning file records Kenneth's 11-14 choice of "mid-market" for every line, and b0's captions already use it, so these do too.
- **Access.** This step opened no Instagram or TikTok page and studied no third-party video. The only network read was the Auctus site above.

## Before render, and before posting

1. **Renderer v2 isn't built.** v1 ignores `box`, `cut`, `zoom`, `spot` and `captions`. Rendered on v1 today:
   - Reel 2's hops become identical stills crossfading into each other, so nothing visibly changes.
   - Reel 3's zoom and spotlight become plain stills.
   - Reel 1's cards still build line by line, but with fades and v1's 0.6 s minimum gap.

   Hold the render until TORQUE ships `box` (first), then `zoom` and `spot`, and passes renderer-v2's backward-compat gate.
2. **Hop timing under v2.** Reel 2's "hold" and "or kill" hops sit about 0.35 s apart. That clears v2's 0.25 s hard-cut floor. The fade into the receipt shot may trip the 0.6 s floor and print a WARN; a slip of under 0.3 s is acceptable.
3. **Text cards and hard cuts (reel 1).** Renderer-v2 groups hard-cut shots on "the same screen" by equal `src` and crop. Cards have neither, so check whether the 2% push runs continuously across the five cards or snaps back (about 9 px) at each cut.
4. **NEEDS EXPORT (CYCLE give).** Before reel 3 is posted, TORQUE exports `screens/reports/tempo.html` to a PDF with the SYNTHETIC banner intact, under a name without "tempo". If that isn't done, change the spoken give and re-voice scene 5 only.
5. **NEEDS CAPTURE (calculator).** Optional for reel 1; see its swap-in note. It's the first new screen worth capturing.
6. **The bio isn't verified.** Positioning plans a second Linktree tile for the calculator. I didn't check the Instagram bio, because that would mean an Instagram page. Kenneth confirms the call tile works before reel 1 posts, per the lab README.
7. **Live site vs positioning.** The live `<title>` still reads "AI consultancy for owner-run businesses". The 11-14 "mid-market" change isn't deployed. The reels follow the positioning file, which leaves the reel caption and the site saying different things until ANVIL ships it.
8. **Words the speech check could trip on:**
   - LEAK, which could be heard as "leek";
   - KEEL ("Keel's" was once heard as "Keys");
   - "quartile";
   - "31" and "20%", written as digits so the transcript matches.

   Re-voice a scene only if `check` flags it.
9. **Not a controlled test against b0.** Reels 2 and 3 change the hook and the motion (v2) and run shorter than their b0 pair. Read them as the first v2 baseline: a hook-only test needs a v2 re-cut of b0. Reel 1 has no b0 pair.
10. **Six watch-run videos are still unwatched,** including `G4i5sPJ1jDc`, the closest match to the calculator. Nothing here leans on them.

## Files

- `os/auctus/content/reels-lab/specs/w1-slow-reply-leak.json`
- `os/auctus/content/reels-lab/specs/w1-keel-inbox-decisions.json`
- `os/auctus/content/reels-lab/specs/w1-diagnostic-best-deals.json`
- Running `validate` also created empty, gitignored `renders/w1-*` folders: reel.py's loader makes them on every run.
