# Musk lens — round 1

**Restatement:** A school that takes no federal aid (format and accreditation undecided) where 18-year-olds choose creative fields and learn AI-era skills by making projects, paid for by students or their parents, and promised a guaranteed job in the field they picked.

## Through this lens

Lens sources: first-principles reasoning, building up from component costs instead of copying what others do (public interviews, e.g. TED 2013), and "the algorithm" and the idiot index (Walter Isaacson, *Elon Musk*, 2023). These are paraphrases, not quotes.

**1. What does the incumbent cost, what does it cost at the floor, and what's the idiot index?**
- **Incumbent cost.** Public four-years take in **$21,117 per FTE** for education (SHEEO SHEF FY2024, checked: https://shef.sheeo.org/?p=8661). Private nonprofits publish **$45,000** (FACTS §1 row 1).
- **Floor cost.** I priced a mentored, project-based online year at about **$4,500 per student**. These are my own assumptions (`UNSOURCED`): one mentor at $75k loaded per 25 students = $3,000, plus about $1,000 of AI and creative software, plus about $500 of platform and admin.
- **Idiot index.** About 10 against private sticker price, and about 4.7 against public cost to deliver. So there is a real opening on cost.
- **What the student actually pays.** The number that matters is net tuition, and at public four-years it's **$2,300** (FACTS §1 row 1). That's about half the floor, because grants and appropriations cover the rest. The opening exists only against private schools and against buyers who get no aid.

**2. Which requirements are assumed rather than true, and who owns each?**
- **Owned.** The algorithm's first step says every requirement needs a named owner. Only two have one, and both are Kenneth's: "no federal aid", which he hedges on (PITCH.md:12), and "students choose".
- **Unowned and unknown.** The job guarantee and what backs it, the price, the format, the accreditation and the curriculum (PITCH.md:14, :20; prototype index.html:93, :111-112, :121-127). FACTS §5 finds no file showing Kenneth designing a curriculum or placing anyone in a job.
- **The biggest false requirement.** The pitch assumes that refusing federal aid makes school cheaper. It doesn't: it removes a revenue source and leaves every cost in place.

**3. What can v1 delete? Is the pitch optimizing something that shouldn't exist?**
- **Delete the school.** Accreditation is years away even for a well-funded entrant: UATX has $100M+ behind it and is still only a candidate (FACTS §1 row 6).
- **Delete the job guarantee.** It's the costliest line, and the closest precedent ended in a CFPB order against BloomTech (FACTS §3).
- **Delete seven of the eight tracks and the second pick.** The prototype already shrinks the second pick to an appended phrase (index.html:86-87).
- **What's left.** One AI-assisted creative project sprint, sold to one 18-year-old. Kenneth already has a way to deliver it: Alt. Ego's native-courses system (FACTS §1).
- **The prototype polishes the wrong part.** It refines the pick screen, the one part with no cost in it, while price, delivery and the guarantee stay placeholders. That is optimizing before deleting.

**4. Unit economics at 100 and at 10,000 customers.**
- **What the guarantee costs.** A refund-backed guarantee costs (1 − placement rate) × price per student. The only audited placement figures in FACTS are BloomTech's internal 30-50% (FACTS §3). At those rates the guarantee eats 50-70% of revenue.
- **At 100 students** (derived), priced like Praxis at $12,000 (FACTS row 7, third-party):
  - Revenue: $1.2M.
  - Cost per student: delivery $4,500 + guarantee $6,000-8,400 = **$10,500-12,900**, before acquisition cost.
  - Cost for 100: $1.05-1.29M.
  - Result: between **+$150k and −$90k**, before acquisition cost, legal and Kenneth's time.
- **At 10,000 students.** AI tutors might push delivery cost down. The guarantee won't fall with scale, because it's a per-student cost tied to entry-level hiring, and that hiring is shrinking in these fields:
  - 22-25-year-olds in the most AI-exposed jobs: −16% relative employment.
  - Freelance writing posts: −30% (FACTS §4).
  - Placing 10,000 people a year into eight creative fields pushes the placement rate down, so the guarantee's cost per student rises with scale.

**5. Is the outcome important enough to justify Kenneth's hours?**
- **The importance is real.** Cheaper education that ends in a job is worth attempting even at poor odds.
- **The odds, priced honestly:**
  - The only no-tuition, no-government school in FACTS runs on donors: a $100M gift behind about 150 students (FACTS §1 row 6). That's a funding model, not a cost advantage, and Kenneth has no donor.
  - Kenneth's channels have produced zero conversions and $0 in revenue (FACTS §5).
  - His next five weeks hold six kill checks plus finals, 12-16 to 12-22 (FACTS §5).
- **Conclusion.** His hours are only worth spending on the stripped-down v1 from question 3, and only for 14 days.

## The deciding reason

1. **The pitch deletes a revenue line, not a cost.** Federal and state money covers most of what a public four-year spends per student: the student pays about $2,300 net against about $21,117 spent (derived, different sources and years). Refusing that money doesn't lower anyone's price unless delivery gets cheaper, and the pitch never prices delivery.
2. **It then adds the most expensive requirement in the category, a guaranteed job, with no owner and no backing.** At the only audited placement rates on file, that guarantee consumes 50-70% of revenue per student, and the cost gets worse with scale in fields where entry-level hiring is shrinking.
3. **The opening is real but untouched.** There is a real idiot index against private sticker prices, about 10x, but nothing in the pitch or prototype collapses it. The cost-bearing parts are all placeholders.

```vote
{
  "seat": "musk",
  "round": 1,
  "restatement": "A no-federal-aid school (format and accreditation undecided) where 18-year-olds pick creative fields and learn AI-era skills through projects, paid by students or parents, promising a guaranteed job in the chosen field.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "FACTS.md §1 row 1: average net tuition and fees $2,300 at public four-years, $16,910 at private nonprofits; published $45,000 private (College Board 2025)",
    "https://shef.sheeo.org/?p=8661 : SHEEO SHEF FY2024 total education revenue $21,117 per FTE at public four-year institutions, i.e. the student pays roughly 11% of the incumbent's delivery cost (derived; different sources and years)",
    "FACTS.md §3: BloomTech advertised 71-86% placement, internal figures ~50% and as low as 30% (CFPB consent order 2024-04-17), so a refund-backed guarantee costs 50-70% of price per student",
    "FACTS.md §4: 22-25-year-olds in the most AI-exposed occupations -16% relative employment; freelance writing posts -30.37%, image creation -17%",
    "FACTS.md §1 row 6: UATX has $0 tuition, no government funding, ~150 students, backed by a $100M gift; still an accreditation candidate",
    "PITCH.md:14 and :20: format, accreditation, curriculum, guarantee backing and price are all UNKNOWN",
    "prototype: index.html:111-112 promises 'A guaranteed job in <field>' with the backing a PLACEHOLDER; index.html:121-127 show price and accreditation as placeholders; index.html:86-87 the second pick only appends '(with a X angle)'",
    "FACTS.md §5: Auctus $0 revenue at ~15-25 h/wk; six kill checks in the next five weeks; finals 2026-12-16 to 12-22; channels worked produced 0 conversions",
    "FACTS.md §1: Alt. Ego already has a native-courses system (os/altego/MEMORY.md:116, :125), a near-zero-cost delivery rail for a stripped v1"
  ],
  "falsifier": "A written employer commitment that funds or backs placement for a named number of graduates (moving the guarantee cost off the student-paid P&L, or proving it under ~15% of price), together with a measured hand-delivered cost per student that leaves at least 30% margin at a price real buyers actually paid.",
  "kill_condition": "By 2026-11-25, if there is no one-page unit cost sheet whose set price exceeds measured delivery cost plus a guarantee reserve at a stated, sourced placement rate, AND no named backer for the job guarantee, the idea is dead in its 'school with guaranteed jobs' form.",
  "test": "Run the stripped-down v1 for 14 days: no school, no guarantee, no accreditation. Hand-deliver one 2-week AI-assisted project sprint in ONE creative track to 3 real 18-year-olds who pay up front, using Alt. Ego's native-courses system for content, and log every hour and dollar per student. In parallel, ask 5 employers in that track for a written hiring or interview commitment. Pass: 3 students pay at least $300 each (about $7,800/yr annualized, under the $16,910 private net price); measured cost is at most $150 per student (no more than 3 mentor-hours at $50/h plus tools); and at least 1 employer commitment in writing names a number of graduates. Fail: fewer than 3 paid, cost above $300 per student, or 0 employer commitments.",
  "changed": false,
  "new_evidence": ""
}
```
