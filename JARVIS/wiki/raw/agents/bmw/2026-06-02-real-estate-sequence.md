---
agent: bmw
type: cold-email-sequence
date: 2026-06-02
pairs_with_csv: 2026-06-02-real-estate.csv
segment: NJ/NY-metro independent title shops + mortgage broker shops
status: PREP ONLY — Kenneth sends manually, then cold-calls. BMW never auto-sends.
---

# Cold-email sequence — NJ title / mortgage shops (title + intake automation)

**Merge source:** `2026-06-02-real-estate.csv`. Merge fields map to CSV columns: `{{decision_maker_name}}`, `{{company}}`, `{{title}}`, `{{phone}}`, `{{signal}}`.

**Audience split:** Leads 1–4 are title shops → use the **Title track**. Lead 5 (Top Vine) is a mortgage broker shop → use the **Mortgage track** (same structure, swapped insight).

**Rules honored:** prospect-safe distillation of Mercedes research (never the internal brief, pricing, or "gaps to exploit"); founder-voice; no "hope this finds you well"; no fabricated stats — every number below traces to a public source Mercedes cited and is framed as industry context, not a promise; CAN-SPAM block on every email; the email exists to warm Kenneth's cold call.

**Sender identity / CAN-SPAM footer (append to every email):**
```
Kenneth — Auctus Systems & Ops
AI operations consulting for NJ real estate teams
[mailing address line — Kenneth to insert physical address]
Don't want these? Reply "STOP" and I'll remove you immediately.
```

---

## TITLE TRACK (leads 1–4)

### Email 1 — value / research hook (Day 0)

**Subject:** the 6-week NJ closing clock

Hi {{decision_maker_name}},

Quick note from one NJ operator to another. The thing I keep hearing from independent title shops this year isn't volume — it's that the NJ closing window has gotten tighter while the paperwork got heavier. Two changes stacked on the same 45-day clock: the FinCEN residential-reporting rule that names the settlement agent as the default reporter on entity and all-cash purchases (vacated in March, but live on appeal — the LLC-buyer volume in this market means it lands hard if it returns), and the post-NAR disclosure forms flowing downstream into every file.

What I've watched work at shops your size: pointing AI at the *examiner desk* — reading the search package, drafting the commitment, surfacing the curative items (open mortgage, judgment, lien) before they stall the file — instead of buying another folder system. It's the difference between adding headcount and giving the examiner you already have their afternoon back.

Not pitching a platform. I build these inside one shop at a time and I'm trying to learn how {{company}} runs its file today. Worth a 15-minute call?

I'll follow up by phone in a couple days either way.

— Kenneth, Auctus Systems & Ops

*(CAN-SPAM footer)*

---

### Email 2 — one concrete peer insight (Day 3–4)

**Subject:** re: the 6-week NJ closing clock

{{decision_maker_name}} —

One concrete thing since I wrote. The independent title shops moving first aren't rebuilding their stack — they're wrapping the examiner workflow they already have: the search package goes in, a drafted commitment and a flagged exceptions list come out, and the examiner reviews instead of types. ALTA's own reporting put title/escrow AI adoption past the majority line last year; the independents without an IT team are the ones it hasn't reached yet. That gap is the whole opportunity, and it closes in 30–60 days, not a year.

That's the conversation I'd want to have with {{company}} — what your file actually looks like today, where the hours go. If it's not a fit I'll tell you.

I'll try your line at {{phone}} this week.

— Kenneth

*(CAN-SPAM footer)*

---

### Email 3 — breakup (Day 8–10)

**Subject:** closing this out

{{decision_maker_name}} — I'll stop here so I'm not cluttering your inbox. If the examiner-desk bottleneck (or getting ahead of the FinCEN filing requirement before the appeal lands) is worth 15 minutes this quarter, my line's open and I'll reach out by phone once more. If the timing's wrong, no hard feelings — reply "STOP" and you won't hear from me again.

Either way, good luck with the spring files.

— Kenneth, Auctus Systems & Ops

*(CAN-SPAM footer)*

---

## MORTGAGE TRACK (lead 5 — Top Vine Mortgage)

### Email 1 — value / research hook (Day 0)

**Subject:** the 7 hours buried in every file

Hi {{decision_maker_name}},

One broker-shop operator to another. The pain I keep hearing from independent shops isn't lead flow — it's the intake grind: chasing pay stubs, W-2s, bank statements, asset letters, then the stare-and-compare before anything moves to processing. The national lenders solved it with concierge intake the small shops can't buy off the shelf.

What's working at shops your size is a borrower-facing front door — web and SMS — that collects the 1003 fields, requests the docs, runs the first completeness check, and hands the processor a clean file. The published numbers on these systems are real (7+ hours saved per file is the figure that gets quoted); the point isn't the stat, it's that {{company}} gets to compete on speed-to-quote against Rocket without adding an assistant.

I build these one shop at a time and I'm trying to learn how Top Vine runs intake today. Worth 15 minutes?

I'll follow up by phone in a couple days.

— Kenneth, Auctus Systems & Ops

*(CAN-SPAM footer)*

---

### Email 2 — one concrete peer insight (Day 3–4)

**Subject:** re: the 7 hours buried in every file

{{decision_maker_name}} —

The concrete version: the shops pulling ahead put the intake front-door *before* the processor, not after. Borrower completes most of the 1003 and uploads docs on their own time; the LO sees a near-complete file instead of an email thread. For a multi-wholesale-lender shop like yours that competes on turn time, that's the whole margin.

That's the conversation I'd want with Top Vine — where your intake hours actually go today. I'll try {{phone}} this week.

— Kenneth

*(CAN-SPAM footer)*

---

### Email 3 — breakup (Day 8–10)

**Subject:** closing this out

{{decision_maker_name}} — last note so I'm not in your inbox every week. If cutting the intake grind out of every file is worth 15 minutes this quarter, I'll reach out by phone once more. If not, reply "STOP" and you're off the list. Good luck with the pipeline.

— Kenneth, Auctus Systems & Ops

*(CAN-SPAM footer)*

---

## Call prep (for Kenneth's follow-up dial)

- **e-Title Direct — (732) 658-4440.** Open on the Jan-2024 co-CEO transition: "Saw David came on as Managing Partner — figured you're looking at how the file gets done." Ask for **Felice Galvan (COO)** for the workflow conversation. Highest-signal call on the list.
- **Passaic Valley Title — (973) 773-3535.** Ask for **Dave Pietkiewicz** (President) or **Nancy Withers** (Chief Title Officer — she owns the examiner desk). Single-shop since '82, no IT team — straight Gap 6 conversation.
- **Cortes & Hay — (908) 782-8850.** Flemington HQ line; ask for the **Hoboken** office / **David Hay**. Lean on the Hudson closing volume + FinCEN angle.
- **Forescene Title — (201) 568-0060.** **Trudy Grimaldi** answers as owner AND examiner — she IS the buyer and the user. Shortest sales cycle if it fits.
- **Top Vine Mortgage — 844-545-9251.** Ask for **Tom Pasckvale** or **Vinnie Cervo** (Managing Partners). Speed-to-quote vs. Rocket is the hook.
