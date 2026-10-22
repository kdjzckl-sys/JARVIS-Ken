# Three v2 reels for the 10-17 ICPs

aston for TORQUE, 2026-10-21. There's one reel per format, so the first two weeks run as a head-to-head across A, B and C.

ICPs are from the CSO line in `os/auctus/MEMORY.md`, 10-17: (1) independent brokerages, broker-owner with 1-15 agents; (2) independent P&C agencies with 2-10 staff; (3) owner-run HVAC/plumbing with 2-15 techs.

None of the three names a client, a result or a count. The one regulatory fact is quoted from the rule, and I read the rule today. Each keyword is new: `escrow`, `xdate` and `tuneup` don't appear anywhere in `areas/auctus/` or `os/auctus/`. The CTA is the real one: comment or DM the word, or book the free 20-minute call (Fridays and Saturdays) through the link in bio.

Spoken pace is about 2.5 words/s. Durations are word counts divided by that, so expect a second or two either way once Kenneth says them.

**Slop check** (`bin/slop/score.py`, 2026-10-21): all three IG captions, the reel 1 spoken script and the reel 2 voiceover score **0.0 clean (p5)**. The first draft of every caption scored 100 on one feature, the tricolon in "Free 20-minute call, Fridays and Saturdays, link in bio.", so that sentence was rewritten everywhere. Reel 1's spoken script scored 90-93 on uniform sentence length until one long sentence and one four-word sentence went in.

---

## Reel 1: Brokerage. Format A, founder over the document

**Needs Kenneth's yes on face for Auctus.** Until he gives it, re-cut this as format B: his voice over a screen showing the rule text and a calendar, no face.

**Audience:** the owner of a 1-15 agent independent brokerage in NJ. He holds the trust account and he's the one the Real Estate Commission writes to.

**Set:** Kenneth at a desk in mid-shot. A printed copy of N.J.A.C. 11:5-5.1(e) is on the desk with the "five business days" line highlighted, and a wall or desk calendar is in frame. Phone on a tripod at eye level, window light.

**Cover text (Fraunces, top third):** `Attorney review doesn't pause this.` (5 words)

**Spoken, about 30 s (75 words):**

> Brokers in New Jersey: attorney review doesn't pause your escrow clock.
> An agent takes a deposit on Friday, and by Monday the contract is with the attorneys.
> The rule still says five business days from receipt, and attorney review is on its list of cases that get no extra time.
> Your agents know that.
> Which deposit is on day four right now?
> DM me "escrow" for the one-page check. Free 20-minute call, link in bio.

**Captions (2-5 word chunks, 60 px, centered at y about 1180):** Brokers in New Jersey: / attorney review doesn't pause / your escrow clock. / An agent takes a deposit on Friday, / and by Monday the contract / is with the attorneys. / The rule still says / five business days / from receipt. / Attorney review is on its list / of cases that get no extra time. / Your agents know that. / Which deposit is on day four / right now? / DM me "escrow" / for the one-page check. / Free 20-minute call, link in bio.

**Cut points:** a hard cut at "The rule" to a 2.5 s insert of the highlighted line on paper, with the label `N.J.A.C. 11:5-5.1(e)` (JetBrains Mono, 48 px, Signal Green, top band), then back to Kenneth. The citation goes on screen rather than in his mouth, which saves 6 spoken words. End on the 3.0 s Ledger end card.

**Source, checked 2026-10-21:** N.J.A.C. 11:5-5.1(e), via law.cornell.edu/regulations/new-jersey/N-J-A-C-11-5-5-1. Two quotes: "In all other cases, the licensee must deposit such monies within five business days of receipt," and the examples given for that rule include "transactions where negotiations are ongoing" and when "a contract or lease is being reviewed by an attorney". Before the shoot, print that page and highlight the actual line.

**What "escrow" sends (write `os/auctus/content/reels/deliverables/escrow.md` before posting):** mechanism only.
- **Trigger:** a deposit is logged as received, in the transaction file or the receipt email.
- **Rule:** count business days from receipt, skipping weekends and holidays.
- **Alert:** the broker gets a list each morning of every deposit at day 3 or later that isn't marked deposited.
- **What the broker approves:** nothing moves money; it's a list.
- **What it won't do:** touch the trust account.

**IG caption:**
```
Attorney review doesn't pause your escrow clock.

In New Jersey, N.J.A.C. 11:5-5.1(e) gives a broker five business days from receipt to deposit, and the rule lists a contract under attorney review as one of the cases that gets no extra time. The useful question isn't whether your agents know that. It's which deposit is on day four right now.

Comment "escrow" or DM it to @auctussystemsandops and I'll send you the one-page check. The free 20-minute call runs Fridays and Saturdays through the link in bio.

#njrealestate #realestatebroker #brokerowner
```

---

## Reel 2: P&C agency. Format B, screen-recorded build

**Audience:** the owner of an independent P&C agency with 2-10 staff, two producers and a CSR. Renewals live in the management system and in people's heads.

**Precondition, about 45-60 min for Kenneth:** build it before filming. A Google Sheet with 40 fake policies, with columns for insured (fake names), line, carrier, renewal date, producer, and last note date. Then an Apps Script with two jobs. First, rows renewing in 60 days or less whose last note is more than 30 days old turn red. Second, it creates one Gmail **draft** per producer listing only that producer's red rows. Drafts only, nothing sends. Every name in the sheet is obviously fake.

**Cover text:** `Which renewals has nobody touched?` (5 words)

**Shots and voiceover, about 28 s (69 words):**

| t | Screen (1x speed, no zoom moves; a static crop is fine) | Voiceover |
|---|---|---|
| 0-3 s | The sheet, still. Top label in JetBrains Mono, Signal Green: `Demo data. Not a client.` | "Here's something I built for renewals. Demo data. Twenty seconds." |
| 3-9 s | Run the script. Rows turn red. | "Every policy renewing in the next sixty days with no note in the last thirty turns red." |
| 9-15 s | Gmail drafts folder, then open one draft: one producer's rows only. | "Each producer gets one draft with just their list. Nothing sends on its own." |
| 15-20 s | Back to the sheet, on the last-note column. | "It runs off a spreadsheet export. Nothing new for your team to learn." |
| 20-26 s | Hold on the sheet, then the 3.0 s end card. | "DM me 'xdate' and I'll send the column list. Free twenty-minute call, link in bio." |

**Captions:** the same 2-5 word chunks as the voiceover, 60 px. The top label stays up for 0-3 s only.

**What "xdate" sends (write `deliverables/xdate.md` before posting):**
- The six columns.
- The two rules (60-day renewal window, 30-day note age).
- The draft-per-producer step.
- What the owner approves (the thresholds).
- What it won't do: send email, or change anything in the management system.

**IG caption:**
```
Which renewals has nobody touched?

A sheet built on demo data: every policy renewing in the next 60 days with no note in the last 30 turns red, and each producer gets one draft email listing only their own. Nothing sends on its own.

Comment "xdate" or DM it to @auctussystemsandops and I'll send you the column list. The free 20-minute call runs Fridays and Saturdays through the link in bio.

#insuranceagency #independentagent #pcinsurance
```

---

## Reel 3: Owner-run HVAC/plumbing. Format C, still cards at reading speed

**Audience:** the owner of an HVAC/plumbing shop with 2-15 techs, who sells service agreements. It's late October, which is fall-visit season.

**Renders today from `spec.json` alone:** `os/auctus/content/reel-format-v2/hvac-tuneup.v2lite.spec.json`. That's 882 frames, 29.4 s, by the renderer's own duration math. Every card clears the v2 floor (0.5 s + words ÷ 2.5 + 0.67 s motion dead time). The tightest is the CTA card: 9 words need 4.77 s and get 4.80 s.

| Scene | On screen | Words | Hold | v2 floor |
|---|---|---|---|---|
| Hook | Heating season. Who's unbooked? | 4 | 3.0 s (fixed) | 2.1 s + 0.67 |
| 1 | Sold an agreement with a fall visit? | 7 | 4.8 s | 3.3 s + 0.67 |
| 2 | Somebody has to book it. | 5 | 4.8 s | 2.5 s + 0.67 |
| 3 | The check: agreement says visit. Calendar says nothing. | 8 | 4.8 s | 3.7 s + 0.67 |
| 4 | Then text them before they call you. | 7 | 4.8 s | 3.3 s + 0.67 |
| 5 | DM me "tuneup". Free 20-minute call, link in bio. | 9 | 4.8 s | 4.1 s + 0.67 |
| Outro | Fridays and Saturdays. | 3 | 2.4 s | 1.7 s + 0.67 |

**Spec settings and why:**
- `hardCut` is on every card, so every boundary cuts except the fade into the outro.
- `music: "none"`, so there's no pad and no whoosh.
- No `imagePrompt`, so there's no generated still.
- No `kicker`.
- `scrim: 0` on every card. That raises the karaoke dim floor from 42% to 84% (`templates.tsx` line 103), which mutes the sweep the renderer won't let a spec turn off.

**What it still can't do until ANVIL's change lands:**
- The words still rise in.
- The text is still gold-and-Inter on blue-black.
- "01-05" still shows above each card.
- There's no logo end card.
- The progress bar is still there.

That is v2-lite: it fixes "too fast", not "too AI". The full v2 build of the same script is the same words on flat Ink with no motion and the Ledger end card. For that, see `render-gap.md`.

**What "tuneup" sends (write `deliverables/tuneup.md` before posting):**
- **Trigger:** a customer has an active agreement that includes a fall visit.
- **Rule:** no visit is booked inside the fall window.
- **Action:** a morning list for the office, plus a drafted booking text per customer for someone to approve and send.
- **What it won't do:** book or text anyone on its own.

**IG caption (already in the spec):**
```
Heating season. Who's unbooked?

If your service agreements include a fall visit, someone has to book every one of them. The check is simple: the agreement says a visit is due, and the calendar has nothing on it.

Comment "tuneup" or DM it to @auctussystemsandops and I'll send the one-page setup. The free 20-minute call runs Fridays and Saturdays through the link in bio.

#hvacbusiness #plumbingbusiness #hvaclife
```

---

## Posting notes

- **Where:** @auctussystemsandops, Mon-Thu (the marketing block). Never on Kenneth's personal LinkedIn.
- **Log it:** `/posted auctus --id <id> --draft <caption file> --platform instagram --keyword <kw>`.
- **Replies:** a comment or DM on the keyword is a reply, so it goes to lambo, and Kenneth sends.
- **Run order:** C first, because it needs no shoot. The render gate is ≥ 1 GB free RAM and ≥ 3 GB of disk; at 21:30 on 10-21 the box had 0.75 GB free and 3.5 GB of disk, so nothing was rendered here. Then B, once the sheet exists. Then A, once Kenneth decides on face.
