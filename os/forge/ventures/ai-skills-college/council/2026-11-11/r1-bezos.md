# Bezos lens — round 1

**Restatement:** A tuition-funded school that takes no federal aid, where 18-year-olds pick the creative field they want to make things in, learn AI-era skills through projects instead of lectures, and are promised a guaranteed job with no student debt. The students or their parents pay.

## Through this lens

**1. The press release, in the customer's words: is it a felt benefit or a feature the company is proud of?**
Writing it from the prototype, as *Working Backwards* (Bryar & Carr, the PR/FAQ chapter) prescribes, gives: *"18-year-olds pick what they want to make, spend [LENGTH] building an EP, a short or a game, and leave with a guaranteed job and no loans. Tuition is [PRICE], paid by the family."* The headline benefits (you choose, not boring, a job, no debt) are ones a customer feels. But the payer is the parent (PITCH.md:20), and every question a parent would ask first is blank in the prototype: price ("PLACEHOLDER · price not set", index.html:123), what backs the guarantee ("PLACEHOLDER · not decided", index.html:112), and accreditation ("not decided", index.html:127). A PR/FAQ whose FAQ can't be answered hasn't passed the method. It has skipped it.

**2. Which customer need here won't change in 10 years?**
Families will still want a path from 18 to paid work that doesn't leave a debt they can't repay, and proof of skill that employers trust. That need is durable (the 2012 re:Invent "what won't change" frame). What isn't durable is the specific promise: the eight tracks are all creative/media (FACTS §6), and that's where FACTS §4 shows AI shrinking entry-level demand (freelance writing posts −30.37%, image creation −17%; workers aged 22-25 in AI-exposed jobs −16%). The AI tool list in each stage ("AI clipping tools", "AI-assisted mixing") will turn over several times in a decade.

**3. Obsessed with customers or with competitors?**
Mixed, and the lead is the wrong way round. Kenneth's opening clause is "make education affordable by taking out government funding in college institutions" (PITCH.md:3), and screen 1 leads with "No federal aid" (index.html:57). That's a mechanism standing in for an outcome, which is the proxy trap the 2016 "Day 1" letter warns against. From the payer's chair, no federal aid means no Pell (7.3M recipients in 2024-25, College Board 2025) and no federal loans. Federal aid is a big reason average net tuition at a public four-year is $2,300 against $11,950 published (FACTS §1 row 1). And going without it doesn't remove debt by itself: Grove City, which takes no federal funding, points students to private loans (FACTS §1 row 3).

**4. What's the flywheel?**
The only plausible loop for a job-outcome school is: placements → employer trust → more hiring slots → a guarantee you can stand behind → more students → more tuition → better projects → more placements. Its crank is the employer side, and nothing in the pitch or prototype supplies it: no employer is named, the backing is a placeholder, and no repo file shows Kenneth placing anyone in a job (FACTS §5). The comparables that scaled ran on money from outside tuition: Multiverse on employer-paid apprenticeships ($220M raise), UATX on a $100M gift to serve ~150 students (FACTS §1 rows 6, 8). On student-paid tuition alone, every cohort costs the same to acquire and to serve, because the stages are instructor-led projects. That fits the "no compounding loop" pattern.

**5. Two-way door or one-way?**
A 14-day PR/FAQ test is a two-way door and costs almost nothing. Launching is a Type 1 decision in the 2015 letter's sense. Once a family has paid tuition on a "guaranteed job" promise, the obligation can't be walked back. The nearest precedents are the BloomTech CFPB order (advertised 71-86% placement, internal figures near 50%) and the Make School ISA lawsuit (FACTS §3). State authorization is still unresearched (FACTS §7). So the bar to test is low, but the test can't even be run honestly until the FAQ has a price and a guarantee mechanism in it.

## The deciding reason

The PR/FAQ method approves a product only when its FAQ holds up. Here the headline promise, "a guaranteed job, no debt", rests on three answers (price, what backs the guarantee, accreditation), and all three are placeholders. The one firm commitment, "no federal aid", is something the founder is proud of, but to the paying parent it removes Pell and federal loans and doesn't by itself remove debt. With no employer side to start a flywheel, and with creative tracks in the segment where AI is cutting entry-level hiring, an 18-year-old might forward this release, but a parent who read the FAQ wouldn't buy.

```vote
{
  "seat": "bezos",
  "round": 1,
  "restatement": "A tuition-funded, no-federal-aid school where 18-year-olds pick a creative field, learn AI-era skills by making real projects instead of sitting through lectures, and are promised a guaranteed job with no student debt, paid for by the student or their parents.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "prototype: outcome card 'A guaranteed job in <field>' with 'What backs this guarantee: PLACEHOLDER · not decided (employer partners, a refund, or something else)' (index.html:111-112)",
    "prototype: 'Who pays · tuition: You or your parents' with 'PLACEHOLDER · price not set', and 'Format · accreditation: PLACEHOLDER · not decided' (index.html:121-127)",
    "prototype: screen 1 eyebrow leads with 'No federal aid · no student debt · you choose' (index.html:57)",
    "PITCH.md:3: Kenneth opens with 'make education affordable by taking out government funding in college institutions'",
    "PITCH.md:20: the students or the students' parents pay; price UNKNOWN",
    "FACTS.md §1 row 1: 2025-26 average net tuition and fees $2,300 at a public four-year vs $11,950 published",
    "FACTS.md §1 row 3: Grove City takes no federal funding and points students to scholarships, private loans and campus jobs",
    "https://research.collegeboard.org/media/pdf/Trends-in-College-Pricing-and-Student-Aid-2025-final_0.pdf: Pell recipients rose to 7.3 million in 2024-25",
    "FACTS.md §4: freelance writing posts -30.37% and image creation -17% after generative AI; workers aged 22-25 in AI-exposed occupations -16% relative employment",
    "FACTS.md §5: no repo file shows Kenneth teaching, designing a curriculum or placing anyone in a job",
    "FACTS.md §1 rows 6, 8: UATX needed a $100M gift for ~150 students; Multiverse scaled on employer-paid apprenticeships ($220M Series D)",
    "FACTS.md §3: BloomTech CFPB order, advertised 71-86% placement vs internal ~50%; Make School ISA lawsuit"
  ],
  "falsifier": "A one-page PR/FAQ with a real price and a stated backing for the job guarantee (written refund terms or a named employer). Shown to parents of high-school seniors, at least 4 of 10 say unprompted that they'd pay that price and name the college or plan they'd drop. At least one employer in a single track commits in writing to interview or hiring slots for graduates. That would show a customer who still cares after the FAQ, and a crank for the flywheel.",
  "kill_condition": "Dead if, by 2026-11-25, the PR/FAQ can't be written with a stated price and a named backing for the guarantee, or if fewer than 4 of 10 parents of high-school seniors shown it say they'd pay at that price.",
  "test": "Days 1-3: write a one-page PR/FAQ for a single track with a real price and a written guarantee mechanism (for example, a full tuition refund if there's no paid role in the field within 6 months). Days 4-14: put it in front of 10 parents of high-school seniors and 10 seniors. Pass: at least 4 of 10 parents say, unprompted, that they'd pay at the stated price and name what they'd stop using (the college deposit, community college, a gap year). Kill: 2 or fewer.",
  "changed": false,
  "new_evidence": ""
}
```
