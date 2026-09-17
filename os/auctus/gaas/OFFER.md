# Tempo — the offer

**Draft. Nothing here is on the public site yet and no price below may be quoted
until Kenneth ratifies it.** The Diagnostic price is the one number already
live at auctussystemsops.com and it is not re-quoted upward on a call.

---

## 1. Where this sits

Tempo is not a new pricing ladder. It is the real-estate instance of the
**Response time** presentation already in `bin/sop/presentations.json` —
*"Leads cool faster than they can be called back"* — in **Build** lead mode,
running on the ladder that is already published:

| Rung | Price | What it is |
|---|---|---|
| **Diagnostic** | **$2,500 fixed, one week, credited to the build** | The Cycle Diagnostic. Their CRM export in, `report-client.md` out. |
| **Build** | **from $6,000 fixed** | The interventions the diagnostic selected, built and wired. |
| **Managed** | **from $2,500/mo, 6-month initial term** | Running them, and re-measuring the curve monthly. |

Nothing new is invented, priced or promised. What Tempo adds is that the
Diagnostic now has a **deliverable with a number in it** instead of being a
week of conversations, and the number is computed rather than asserted.

---

## 2. What makes this sellable

**The Diagnostic is the product, and the build is the follow-on.** That inverts
the usual AI-consulting motion, and it solves the specific problem this business
has: 1,172 sourced firms, 244 contacted, 2 meetings. The constraint is the
conversation, not the list. A $2,500 fixed-fee week that returns *"your
lead-to-signed cycle is 31 days, 13 of them are removable, here is the survival
curve of your own deals"* is a materially easier first conversation than
*"we build AI workflows."*

It is also the only honest way to sell an outcome in a business with no case
study. `docs/outreach-sop.md` §6: the one citable win is blocked on an
unresolved ledger record, and the site already leads with *"No client list yet.
So here's the machine."* Tempo **is** the machine, and `demo.py` renders a full
banner-stamped diagnostic to walk through on a call without citing anybody.

---

## 3. What we commit to, and what we refuse to

This section is the differentiator. Read it out loud on the call.

**Committed** — written into the agreement, measured monthly against a baseline
frozen on day one:

- A reduction in the **lead → signed listing agreement** window.
- The specific figure is whatever the Diagnostic's entitlement analysis supports
  on their data. On the validation dataset that is **41%**. It will not be 50%
  on every firm and we will not say it is.
- Re-measured on the same survival curve, same stage definitions, monthly.

**Explicitly not committed**, and said before they ask:

- **Days on market.** That is a pricing and inventory clock. We monitor
  absorption and trigger the price conversation earlier; we do not sell DOM.
- **Appraisal and inspection turnaround.** There is a 14-day floor in the model
  and it is a lender's floor, not ours.
- **Title and settlement scheduling.** We escalate it. We do not own it.
- **Any percentage before we have seen their stage timestamps.** A vendor
  quoting a number before the export is quoting their last client's data or
  nobody's.

**The three ways we will tell you the result is fake**, unprompted, in the
monthly report:

1. Cycle fell because lead volume fell.
2. Cycle fell because slow deals got culled — our curve censors rather than
   drops, so this shows up in the conversion column instead of hiding in the average.
3. Stage definitions drifted. They are frozen at engagement start.

---

## 4. The performance component

Standard structure, and the reason to offer one here is that the measurement
already exists and is adversarial to us:

- Base Managed at the published floor.
- A quarterly kicker on **verified cycle-days removed against the frozen
  baseline**, paid only on the committed internal window, only on `measured`
  effects, and void if the conversion rate fell.

Do not offer the kicker on the first engagement. Offer it from the second, when
there is a baseline that we did not also design. A performance fee on a metric
the vendor defines and measures is a conflict, and a sophisticated broker will
say so before we do.

---

## 5. Who this is for, and who it is not

**For** — residential brokerages and teams in NJ/NY with 5–60 agents, a CRM they
actually use, enough transaction volume to produce a curve (roughly 100+
opportunities a year), and an owner-operator who can sign.

**Not for** — solo agents (no volume, no curve, nothing to measure), firms whose
CRM is a spreadsheet updated weekly (the timestamps do not exist and the
Diagnostic will return NO BASELINE — which we will say, and refund), and anyone
whose actual problem is lead volume. Tempo compresses a cycle. It does not fill
a funnel, and a fast cycle over an empty pipeline is a faster way to reach zero.

That last disqualifier matters commercially: **61% of the current Auctus
pipeline is RE brokerage** (`project_auctus_pipeline_composition`), and a good
share of them will fail the volume gate. The Diagnostic is the qualifier. It is
cheap enough to run on a firm that turns out not to fit, and the NO BASELINE
result is a real deliverable rather than a wasted week.

---

## 6. The discovery questions that decide fit

Four, in order. Any "no" below the line ends it.

1. *What is in your CRM the day a lead comes in, and can you export it with
   dates?* — no timestamps, no engagement.
2. *Roughly how many opportunities did you open last year?* — under ~100, no curve.
3. *When a portal lead arrives at 9pm on a Saturday, what happens?* — this is the
   whole thesis in one question and the answer is almost always "Monday."
4. *Between a seller signing and the listing going live, how many days?* — the
   most embarrassing dwell in the business, nothing is waiting on a counterparty,
   and it is usually a week.

---

## 7. Open before this ships

- [ ] Kenneth ratifies the positioning under **Response time / Build** rather
      than as a new presentation.
- [ ] Ultron audits `clients/` handling before a real client export lands on the
      box. It is Class A PII belonging to a third party, which is a category
      this stack has not held before.
- [ ] Decide whether the performance kicker is offered at all. My read: not on
      engagement one.
- [ ] Name check — "Tempo" is unverified for trademark and domain. `Keel` is
      already blocked for exactly this (`docs/outreach-sop.md` §6.1) and the
      lesson was expensive. **Do not put this name in front of a prospect until
      it clears.** The mechanism sells fine unnamed.
