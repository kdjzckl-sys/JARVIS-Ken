# Andreessen lens — round 1

**Restatement:** A cash-pay school for 18-year-olds that takes no federal aid. Students pick creative fields (music, film, games and so on), learn AI-era skills by making projects, and are promised a guaranteed job. Price, format, accreditation and what backs the guarantee are all undecided.

Lens function: market. The question is whether a market big and hungry enough exists to pull this product out of the startup. Per "The Only Thing That Matters" (pmarchive, 2007), market outranks team and product. A great market pulls a product out of a startup, and a bad one beats even a strong team. Fit shows up as customers buying faster than you can deliver. Per "Why Software Is Eating the World" (WSJ, 2011), the question is also which side of the software shift a business sits on.

## Through this lens

**1. How many real customers, and what do they spend today?**
- **Headcount:** large. About 3.9M US high school grads in 2025 (WICHE) and 62.8% enrolled by October (BLS), so about 2.45M a year go to college (FACTS §2, derived).
- **Out-of-pocket spend:** smaller than the sticker price, because aid comes off first. Average net tuition and fees are $2,300 at public four-years and $16,910 at private nonprofits (College Board, FACTS §1 row 1).
- **The number this lens needs:** how many families pay cash for an unaccredited program with no aid. That is `UNSOURCED` (FACTS §2). The pitch has no price either (PITCH.md:20), so I can't build even a bottom-up figure.
- **FACTS' $660M illustration** is "1% of one cohort" (FACTS §2). It is arithmetic, and it is this seat's instant-PASS pattern.

**2. Growing, flat or shrinking?**
Every number I have says flat or shrinking.
- **The core buyer pool:** grads peak in 2025, then fall 3.1% by 2030 and about 13% by 2041 (WICHE, FACTS §2). Total enrollment is +1.0% (NSC).
- **Cash-pay alternatives:** they have contracted (FACTS §3).
  - 2U's bootcamp enrollment fell 40%, and it is winding the bootcamps down.
  - Make School folded.
  - BloomTech is under a CFPB order.
- **Federal subsidy for the nearest substitute:** Workforce Pell now pays for 8-15 week programs (FACTS §4). This school gives that money up by design.

**3. Would the market pull it, or does it have to be pushed?**
It would have to be pushed.
- **Interest is low.** Gallup's June 2025 survey of 16-18-year-olds (n=1,327, with parents) found:
  - fewer than 20% are "very interested" in any post-high-school option besides a bachelor's degree or going to work;
  - fewer than 1 in 5 know "a lot" about those other options;
  - 40% are very interested in just working, the $0 substitute (FACTS §1 row 11).
- **The ask is large.** Each family would have to leave an accredited, aid-subsidized default for an unaccredited, unpriced, cash-pay program with an unbacked guarantee (prototype outcome card: "What backs this guarantee: PLACEHOLDER").
- **No pull sign exists.** There is no waitlist, no inbound, and no conversation with any 18-year-old or parent on file (FACTS §5).
- **The one visible demand is donor-paid.** UATX drew about 2,500 applicants for 100 seats (FACTS §1 row 6), but at $0 tuition with $100M from a donor. There the donor is the buyer, not the family.

**4. What would product/market fit look like here?**
- Families pay deposits at a stated price before the curriculum exists.
- Each track fills a cohort with a waitlist.
- Employers sign hiring commitments that turn "guaranteed job" into a budget line.
- Today none of those three inputs exists: price, curriculum and employer are all PLACEHOLDER (FACTS §6, §7).

**5. Is software eating this industry, and is this the software doing it?**
- **The prototype is on the side being eaten.** All eight tracks are creative or media (prototype index.html:27-36). Those are the fields where the sourced data shows AI cutting demand:
  - freelance writing posts fell 30.37% and image-creation posts fell 17% (*Management Science*, FACTS §4);
  - workers aged 22-25 in AI-exposed jobs fell 16% in relative employment (Stanford, FACTS §4).
- **This isn't the eating software.** A school with placement, instructors and accreditation is an institution, not software.
- **Where FACTS does show a buyer with a budget and scale:** employer-paid reskilling. Multiverse raised $220M at $1.7B (FACTS §1 row 8). That is the pitch's secondary market, and neither the pitch nor the prototype addresses it.

## The deciding reason
The headcount is real, but the market isn't pulling this product.
- The core 18-year-old pool is shrinking from its 2025 peak.
- Fewer than 20% of teens are very interested in non-degree paths (Gallup 2025).
- The cash-pay alternative category has been contracting (2U -40%, Make School, BloomTech).
- The only no-aid entrant with visible demand got it at $0 tuition on $100M of donor money.

The willing-to-pay market is `UNSOURCED` and the pitch has no price. The prototype promises guaranteed jobs in the creative fields that the sourced data says AI is shrinking. That is a push market aimed at a shrinking outcome.

```vote
{
  "seat": "andreessen",
  "round": 1,
  "restatement": "A cash-pay, no-federal-aid school for 18-year-olds where students pick creative fields, learn AI-era skills by making projects and are promised a guaranteed job; price, format, accreditation and the guarantee's backing are undecided.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "FACTS.md §2: share of 18-year-olds or parents who would pay for an unaccredited, no-federal-aid program is UNSOURCED; the $660M figure is '1% of one HS cohort', arithmetic only",
    "PITCH.md:20: price UNKNOWN",
    "FACTS.md §2: US HS grads peak ~3.9M in 2025, then -3.1% by 2030 and ~-13% by 2041 (WICHE)",
    "FACTS.md §1 row 1: average net tuition $2,300 public four-year, $16,910 private nonprofit (College Board 2025): the aid-subsidized default this product prices against",
    "FACTS.md §1 row 6: UATX demand (2,500 applicants for 100 seats) came at $0 tuition on a $100M donor gift; ~150 students after 4+ years",
    "FACTS.md §3: 2U bootcamp enrollment -40% then wind-down; Make School folded 2021; BloomTech CFPB order 2024",
    "FACTS.md §4: freelance writing posts -30.37%, image creation -17% after gen AI (Management Science); AI-exposed workers 22-25 -16% relative employment (Stanford)",
    "prototype: all eight tracks are creative/media; outcome card 'A guaranteed job in <field>' with 'What backs this guarantee: PLACEHOLDER'; price and accreditation PLACEHOLDER",
    "https://news.gallup.com/poll/691418/gen-parents-lack-knowledge-post-high-school-options.aspx : under 20% of 16-18-year-olds 'very interested' in any option other than a bachelor's or work; under 1 in 5 know 'a lot' about other options (Apr 2025, n=1,327)"
  ],
  "falsifier": "A sourced, priced demand signal from the named buyer. For example, at least 3 of 20 parents of high school juniors or seniors put down a refundable deposit at a stated price of $10k/yr or more. Or at least 5% of targeted parent visitors leave an email on a page that shows the price. Or employers sign hiring commitments for one track, which would make the guarantee a real budget line.",
  "kill_condition": "By 2026-11-25, either there is no stated price and no priced offer shown to 20 families, or a priced offer to 20 families yields fewer than 3 refundable deposits. Either one means the idea is dead.",
  "test": "14 days, ending 2026-11-25. Write a one-page priced offer that states a price, format, length and one track, and makes no job-guarantee claim until the guarantee is backed (BloomTech precedent, FACTS §3). Kenneth personally shows it to 20 parents of high school juniors or seniors. Pass: at least 3 of 20 put down a refundable $100 deposit. Kill: 0-2.",
  "changed": false,
  "new_evidence": ""
}
```
