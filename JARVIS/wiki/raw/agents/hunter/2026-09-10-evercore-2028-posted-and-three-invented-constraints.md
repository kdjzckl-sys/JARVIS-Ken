---
agent: hunter
date: 2026-09-10
mode: scan
area: career
roles_total: 103
queue_live: 5
check: PASS
---

# Hunter — 2026-09-10 — Evercore's S&T 2028 seat posted, and three things this board believed were invented

**Roles sourced 1 · packets written 1 · queue live 5 · nearest deadline 2 days · `--check` PASS**

---

## The one thing to read

**Evercore's 2028 Summer Analyst cycle posted, including `2028 Equities: Sales & Trading Summer
Intern Program – New York`.** Score **87 → 90** — the highest-scoring dated open role this board has
carried. Eligibility, verbatim: *"graduation date between **December 2028 and June 2029**"*; he is
**May 2029**.

**It is deliberately not at the top of the apply queue.** Evercore states *"Applications will not be
reviewed on a rolling basis"* and caps students at **two applications, irreversibly**. Day 1 and day
66 read identically. **Twenty doors, two keys — the work item is a choice, not a deadline, and it is
Kenneth's.**

**It was found by clearing an overdue `revisit:` FAIL.** The assertion added on 09-08, after Goldman
sat unread for seven passes, paid for itself in one pass.

---

## What the board had wrong

**1. Two of five queue slots were dead.** Deutsche Bank Virtual Insight (closed 09-08) and BMO
Spotlight (closed 09-09) were still live on the action page. **It advertised five things and could
deliver three.** Cleared — the highest-value edit of the pass.

**2. An employer constraint that does not exist was suppressing a real application.** Three files
asserted PGIM enforces *"three applications per recruitment season."* **"recruitment season" appears
ZERO times in either PGIM requisition.** The real text is one line of guidance. **Prudential FIP's
packet had been withheld on 09-08 to avoid "spending a scarce key" against this fiction.** Lifted.

**3. A fabricated anecdote had already shipped to the review folder.** A Merck video answer claimed
he *"under-weighted the patent cliff timing… and got pushed on it."* **`patent cliff` appears in no
source file.** Written for a **recorded** answer that cannot be retracted, and already exported into
`areas/career/drafts/`. Cut from both PGIM files; verified gone from `drafts/`.

**4. Churchill's class years came from an aggregator and made him look ineligible.** Board said
*"Class of 2027 or 2028"*; first-party says ***"Class of 2028 or 2029."*** He is 2029.

---

## Two mechanical defects, both class-level not instance-level

**The undated blind spot was itself leaking: 8 → 20 qualifiers.** The safety net added on 09-08
matched only the literal string `closes: rolling`. Roles with an **empty** `closes:` matched neither
it nor the main query — **twelve roles ≥70, eleven with finished packets, including a 91 and an 87,
both outscoring everything that has ever reached the queue.**

> Three passes, three costumes of one bug: 09-07 lost *dated* roles, 09-08 lost *rolling* roles,
> 09-10 lost *empty-dated* roles. **Fixed by testing whether the date parses, not which sentinel
> word is in the field. Test the parse, never the spelling.**

**A sweep bug that mislabels dead roles as relocated.** A dead Greenhouse requisition
**302-redirects to the board root and returns HTTP 200** — proven with a fabricated job id. That is
byte-for-byte the signal `sweep.py` reports as **"MOVED."** It will misreport every dead Greenhouse
role on the board. **Not yet fixed — top tooling item for the next pass.**

---

## Standing lesson this pass earned

**Three consecutive passes have now blocked on a fabrication about the EMPLOYER, not about Kenneth**
— 09-07 a JPMorganChase quotation, 09-08 Goldman's recruiting footprint, 09-10 Prudential's
application cap. **The 09-10 one is worst: it changed which applications got written.**

> **Fix, and it is one command:** any sentence asserting a constraint imposed by an employer must be
> **greppable in the retrieved posting text** before it ships.

**And hunter un-solved a solved problem.** 09-08 recorded that handing the reviewer the actual
`content.py` blocks produced zero false positives. This pass handed it a hand-summarised table and
got **three**. Pass the real blocks.

---

## Referral

**One, named, still not drafted:** `areas/network/contacts/mehmet-kinak.md` — Global Head, Equity
Trading, T. Rowe Price — maps onto `t-rowe-price-equity-research-intern.md` (82, packet complete).
**Extro is 23 drafts deep unsent; under the standing rule this is the single best one.**

**Considered and rejected:** four NJ commercial-real-estate CRM contacts sit one degree from PGIM
Real Estate, but all are cold, untouched **Auctus sales prospects**. Routing a student-externship ask
through one would burn a commercial relationship to save a click on an application with a public link
and no gatekeeper.

**Facts for extro/`pirate`:** PGIM is Newark-headquartered, the largest asset manager in NJ, one town
from Seton Hall — and the alumni CRM holds **zero** PGIM or Prudential contacts across 197 files.

---

## Files

- `areas/career/state.md` · `areas/career/apply-queue.md`
- `areas/career/roles/` — 9 updated, 1 created (`cursor-software-engineer-new-grad-2027.md`, killed)
- `bin/career/queue_query.py` — undated predicate widened
- **Applications submitted: 0.** 40 complete packets exist against that number.
