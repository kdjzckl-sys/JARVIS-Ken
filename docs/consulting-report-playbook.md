# Consulting Report Playbook

**Owner:** Auctus Systems & Ops
**Created:** 2026-08-31
**Applies to:** any client-facing diagnostic, proposal, or engagement report Kenneth or an agent produces.

This is the standing method for building a consulting report that converts. It was written after the EFK Group build (2026-08-31), and every rule below either comes from established consulting practice or from a mistake that build actually surfaced. Where a rule exists because something went wrong, it says so — those are the ones worth re-reading.

---

## 0. The one-line test

A consulting report earns its fee when the client can act differently on Monday than they could on Friday. Everything below serves that. If a section does not change what the reader does, cut it.

---

## 1. Structure: answer first

Use the **Minto pyramid**. Governing thought at the top, two to three grouped supporting arguments beneath it, evidence at the base. The reader gets the answer immediately and then reads *why*, not the other way around.

Frame the opening with **SCQA**:

- **Situation** — what is stably true and uncontested. The client already agrees.
- **Complication** — what changed, or what is about to break. This is the tension.
- **Question** — the question the complication forces.
- **Answer** — your governing thought.

The supporting layer stays **MECE**: mutually exclusive (no overlap) and collectively exhaustive (nothing important missing).

**Anti-pattern:** organizing the document around *your analytical process* — data collection, then synthesis, then modeling, then conclusion. That structure shows your work instead of answering the client's question. Nobody is paying to watch you think.

---

## 2. Action titles

Every heading carries the insight, not the category.

- ✗ "Competitive Analysis"
- ✓ "Our pricing is 22% above market median and it's costing us deals"

A reader who skims only the headings should get the entire argument. If your headings read like a table of contents, the argument is hiding in body text where it will not be found.

---

## 3. Write for the reader in the room, not the company

**This is the rule that most changes outcomes, and the one most often missed.**

You research a *company*. You present to a *person*. Those require different documents built from identical facts.

Before writing a line, resolve:

1. Who is actually in the room? Name and **verified** title.
2. What is that seat measured on?
3. What does this recommendation cost them personally — status, control, headcount, craft?
4. What does it give them that they cannot currently get?

An operations buyer wants cycle time, instrumentation, audit trails. A creative principal hears those same words as *bureaucracy being added to their craft*. A CFO wants the cost line. A founder wants the constraint on growth removed. Same diagnosis, three different documents.

**Where this came from:** the first EFK draft was written for a technical operations buyer because the CRM recorded the attendee as "Head of AI." He is the **Chief Creative Brand Strategist**, a former art director. The entire register was wrong — it led with provenance logging and cycle-time instrumentation for a reader who cares about creative output. Every fact in it was correct. It would still have landed badly.

**Corollary — verify the title before you write, not before you send.** A title is not a detail, it is the specification for the document.

---

## 4. Deficit framing loses; misallocation framing wins

Never build the argument on what the client lacks. "You have no engineering team" is an insult if it's wrong and a humiliation if it's right, and either way it makes you the person who came to point out a failure.

Reframe to **where what they already have is pointed**:

- ✗ "You have no production system."
- ✓ "Your developers are pointed at client deliverables. Nothing is pointed at your own pipeline."

The second is the same finding. It credits their existing investment, locates the gap in *allocation* rather than *competence*, and makes the fix additive instead of remedial.

**Where this came from:** the EFK lead brief asserted the agency had "no engineering team." EFK's own site describes them as "a collective of strategists, developers, designers and creative technologists." Walking in with the deficit framing would have been factually wrong in the first two minutes, in front of the person who hired those developers.

---

## 5. Ground the diagnosis in the client's own words

Ranked by how hard a claim is to argue with, strongest first:

1. **The buyer's own public statement**, quoted verbatim and dated. Unarguable — they said it.
2. **The company's own published material** — site, filings, press release.
3. **A named primary source** — trade press with a byline, regulator filing.
4. **A third-party aggregator** — ZoomInfo, Glassdoor, Crunchbase. Directional only.
5. **Your estimate.** Labeled as such, always.

A report built on tier 1 is nearly impossible to push back on, because pushing back means contradicting themselves. A report built on tier 4 invites a debate about your sources instead of about their business.

**Practical rule:** the central tension of the document should be a quote from the buyer. At EFK, the whole argument is Eleanor's own two sentences — a measured 20–22% gain, and an open-ended commitment to "more video, more content and more social." Auctus asserts nothing. It only points at the distance between her own two statements.

---

## 6. Provenance on every number

Three kinds of number, never blended, always labeled:

| Kind | Meaning | How to present |
|---|---|---|
| **Cited** | Someone else measured it | Attribute + date, every time |
| **Measured** | You measured it | Method stated, reproducible |
| **Estimated** | Nobody measured it | Say "estimated" in the sentence, not a footnote |

A cited number and a measured number look identical on a page and are completely different objects. Conflating them is how a report becomes unusable the moment one figure is challenged.

**Never invent a number to make a slide work.** If the figure does not exist, the absence is itself the finding — say "no measured baseline exists," which is usually a stronger argument than the number would have been.

**Verify the centerpiece figure against primary source before building on it.** At EFK the 20–22% figure was carried in a lead brief; it turned out to be verbatim-accurate, but it was checked against the NJBIZ article before it became the spine of the document. Had it been wrong, the entire report would have collapsed in the room.

---

## 7. The "so what" test

After every paragraph, ask "and therefore?" If there is no answer, the paragraph is context, not analysis — cut it or move it to the appendix.

Findings without implications are research. Implications without recommendations are commentary. Only recommendations with a first step are consulting.

---

## 8. Name your limits explicitly

Include a short section stating what the document does **not** claim: what you have not seen, what you have not verified, whose numbers you are relying on.

This is not modesty, it is a credibility instrument. A report that marks its own boundary is trusted inside that boundary. A report that projects total confidence invites the reader to go hunting for the seam — and there is always a seam.

Follow it immediately with the standard you *will* be held to: "any number we put beside it after Phase 1 will be ours, measured, and reproducible."

---

## 9. Gate every phase on a measurable result

A roadmap without gates is a wish. Each phase states:

- **What it produces** — a specific artifact
- **How long** — real duration
- **The gate** — the measurable condition that proves it worked

Gates make the engagement falsifiable, which is what makes it buyable. A client who can see how they'd know it failed is far more willing to start.

Sequence so that **no phase commits the client to the next one.** Phase 1 should be small, fixed-fee, and independently valuable. The job of Phase 1 is to earn Phase 2.

---

## 10. Sourcing protocol — run it in this order

Private first. Internal context tells you what to look for publicly; the reverse wastes searches.

1. **Internal state** — CRM record, deal log, activity history, prior briefs, agent notes, past correspondence, calendar. What do we already know and when did we learn it?
2. **Reconcile internal against reality.** Internal records are hypotheses, not facts. Check dates, titles and stages against a primary source *before* building on them.
3. **The buyer's own public statements** — interviews, panels, posts, quotes. Dated and verbatim.
4. **The company's own surfaces** — site, service pages, careers page, case studies, government/capabilities pages. The careers page is the single most underrated signal: what a company hires for tells you what it cannot currently do.
5. **Primary third-party** — trade press with a byline, filings, certifications, award lists.
6. **Aggregators** — directional only, and label them.
7. **Estimate** — only when nothing else exists, and say so in the sentence.

**Boundary:** "any source" means every public source plus everything in Kenneth's own systems. It does not extend to a target's private systems, credentialed surfaces, or anything behind an access control that isn't ours.

---

## 11. Reconcile the internal record before you trust it

Internal CRM state is written by tools and agents under time pressure, and it drifts. Before a report leans on it, check:

- **Relative dates.** "Wednesday," "next week," "tomorrow" written into a note are ambiguous the moment the week turns. Resolve against the note's creation date.
- **Stage transitions.** Did the event that justified the stage actually happen, or was it inferred?
- **Attributed titles and roles.** Where did this title come from, and is there a second source?
- **Claimed artifacts.** If the record says a document was sent, does the document exist?

**Where this came from:** the EFK record advanced through four pipeline stages in one day on a meeting that had not happened yet, because "Meeting Wednesday" was resolved backwards to the wrong week. Three days of call sheets were generated off it.

---

## 12. Length and shape

- Main document under ~20 pages. Executives do not read past it.
- Evidence and workings go to an appendix, so the argument stays tight.
- One real graphic that carries the central argument beats six decorative ones. If a diagram doesn't *make* an argument, it's furniture.
- Sources listed, dated, and retrievable. Always.

---

## 13. Pre-flight checklist

Run this before any report leaves the building.

- [ ] Governing thought stated in the first 100 words
- [ ] Headings are action titles — the argument survives reading headings alone
- [ ] Written for the **named, title-verified** person in the room
- [ ] Framed as misallocation, not deficit
- [ ] Central tension anchored in the buyer's own quoted, dated words
- [ ] Every number labeled cited / measured / estimated
- [ ] Centerpiece figure verified against primary source
- [ ] Every paragraph survives "and therefore?"
- [ ] Limits section present and specific
- [ ] Every phase carries a duration and a measurable gate
- [ ] Phase 1 is small, fixed-fee, independently valuable
- [ ] Internal CRM claims reconciled against reality
- [ ] No fabricated figures anywhere, including in examples
- [ ] Sources dated and listed
- [ ] Commercial terms are Kenneth's call — never invent a price

---

## 14. Failure modes seen in the wild

| Failure | Looks like | Fix |
|---|---|---|
| Process-shaped document | "Methodology," "Findings," "Analysis" as headings | Restructure answer-first with action titles |
| Wrong-reader register | Technically correct, lands flat | §3 — rebuild for the seat in the room |
| Deficit framing | "You lack…", "You have no…" | §4 — reframe to allocation |
| Borrowed numbers | A figure from a brief nobody verified | §6 — check primary before building on it |
| Confidence with no boundary | No limits section | §8 — state what you haven't seen |
| Ungated roadmap | Phases with durations but no proof condition | §9 — add gates |
| Stale internal truth | CRM says a thing that isn't so | §11 — reconcile first |
| Invented price | A number nobody authorized | Leave commercial terms to Kenneth |

---

## Related

- `docs/token-optimization.md` — routing and cost discipline for agent-produced work
- `docs/ugc-content-playbook.md` — the content-side sibling of this file
- `areas/auctus/lambo/` — pipeline state this playbook reconciles against
