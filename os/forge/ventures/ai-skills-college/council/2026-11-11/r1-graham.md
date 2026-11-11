# Paul Graham lens — round 1

**Restatement:** A student-paid school for 18-year-olds that takes no federal aid, lets each student pick creative fields, teaches AI-era skills by making real projects, and promises a guaranteed job. Its format, price, accreditation and what backs the guarantee are all undecided.

## Through this lens

**1. Organic or sitcom?** Partly organic, mostly thesis. Kenneth is a current college student (FACTS.md §5, "Kenneth is a current college student"), so "expensive and boring" is something he lives. But his verbatim pitch opens with a policy remedy, "taking out government funding in college institutions" (PITCH.md:3). The product specifics (creative tracks, a guaranteed job) trace to nothing in his life: he is on a math-finance track aimed at an S&T seat (FACTS.md §5, compass.md:11-15), and no repo file shows him noticing a specific person who needed this (FACTS.md §5). "How to Get Startup Ideas" (2012) warns about the made-up idea that sounds plausible to everyone and that no one wants urgently. This one has that shape.

**2. Who is the user, and do they want it urgently enough to tolerate a bad version?** "18-year-olds are the main market" (PITCH.md:9). That is a demographic of about 3.9M a year (FACTS.md §2), not a user. The narrowest group the prototype implies is 18-year-olds who want creative-media careers (FACTS.md §6), and the pack has no named person and no survey for them (FACTS.md §7, `UNSOURCED`). Tolerance for a broken v1 is close to zero by construction: picking a school is a one-time, year-long decision, and the parents pay (PITCH.md:19). A bad version costs the student a year and a credential. At Make School, 167 enrolled students ended up with about 40% earning a degree through the rescue partner (FACTS.md §3). That is the opposite of the "small group who want it so much they'll put up with anything" shape the 2012 essay describes.

**3. What do they use today, and why is that bad enough to switch?**
- **Cheap college:** average net tuition is $2,300 at a public four-year school and published tuition is $4,150 at a two-year school (FACTS.md §1 row 1).
- **Free and outside government:** UATX charges $0 and takes no government money (row 6).
- **A job outcome:** Praxis (row 7).
- **Federally subsidized short courses:** Workforce Pell programs since 2026-07-01 (row 10).
- **Creative fields:** Full Sail (row 9), or free tools and self-teaching (row 11, `UNSOURCED`).

The pitch gives no reason to switch beyond "debt" and "boring". "No federal aid" is something the founder wants, not something a user asks for. For a Pell-eligible 18-year-old it makes this school more expensive than the subsidized options, which works against the affordability promise.

**4. Is there a schlep that scares others off?** There is a real schlep: accreditation, state authorization (FACTS.md §7, not researched) and employer partners to back a guarantee. "Schlep Blindness" (2012) would count that for the idea. But the pitch doesn't take the schlep on. Every schlep item is `UNKNOWN` (PITCH.md:14), and the prototype puts a PLACEHOLDER on exactly those items: the guarantee's backing, the price, and format and accreditation (index.html:112, :123, :127). Others aren't scared off either. UATX is doing this schlep with $100M+ and has about 150 students (FACTS.md §1 row 6).

**5. Can Kenneth get the first 10 users by hand in two weeks? Name the route.** Not named. He is about a year and a half out of high school (FACTS.md §5: sophomore, class of 2029), so his old school and friends' younger siblings are plausibly within reach. But no repo file shows him talking to a single 18-year-old or parent about this (FACTS.md §5). The channels he has worked produced 0 bookings and 0 signups (FACTS.md §5, "Channels worked"). The prototype has no signup and no measurement (FACTS.md §6), so even a hand delivery can't capture pull. Route: unknown.

**6. What weekly growth metric would tell him it's working?** Before launch, the count of named target users per week who commit at a stated price (a refundable deposit or a written request to enroll). After that, per "Startup = Growth" (2012), 5–7% a week. Today the base is zero and there's no instrument to measure it.

**Ambition note.** "Replace universities" is on Graham's own list in "Frighteningly Ambitious Startup Ideas" (2012), so ambition is not the strike. That essay expects the replacement to arrive in fragments, not as one new institution. It advises starting deceptively small rather than attacking head-on (https://paulgraham.com/ambitious.html). This pitch is the head-on attack: a whole school, with a job guarantee, at an unnamed price. A small fragment would fit this lens, for example one paid, project-based AI-skills workshop for a handful of named kids. The pitch as written does not.

## The deciding reason

Nothing in the pitch, the fact pack or the prototype shows a narrow group wanting this urgently. The user is a demographic, the route to the first 10 is unnamed, and no 18-year-old or parent has been asked. On top of that, the product is one users can't tolerate in broken form. The headline promise, a guaranteed job, is a blank, and the job-outcome alternative-school tarpit is well documented: Make School folded, BloomTech is under a CFPB order, and 2U exited bootcamps (FACTS.md §3). The users who want a college alternative badly already have funded options in UATX and Praxis. Kenneth's own revealed choice, traditional college on a finance track, says he wouldn't use it himself.

```vote
{
  "seat": "graham",
  "round": 1,
  "restatement": "A student-paid school for 18-year-olds that takes no federal aid, lets each student pick creative fields, teaches AI-era skills by making real projects, and promises a guaranteed job; format, price, accreditation and the guarantee's backing are undecided.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "PITCH.md:9: '18-year-olds are the main market', a demographic of ~3.9M/yr (FACTS.md §2), not a named or narrowly described user",
    "FACTS.md §5: no repo file shows Kenneth talking to 18-year-olds or parents about this idea; channels worked produced 0 impressions, 0 signups, 0 booked",
    "FACTS.md §7: no survey of how many 18-year-olds or parents would pay for an unaccredited, no-federal-aid, job-guaranteed program (UNSOURCED)",
    "FACTS.md §3: Make School folded (~40% of 167 students got a degree via the rescue partner); BloomTech CFPB order (advertised 71-86% placement, internal ~50%); 2U exited bootcamps. This is the job-outcome alternative-school tarpit",
    "FACTS.md §1 row 6: UATX already offers $0 tuition with no government funding, backed by a $100M gift (2,500 applicants for 100 seats). The urgent-want users have a funded option",
    "FACTS.md §1 row 10: Workforce Pell subsidizes 8-15 week programs since 2026-07-01, so a no-federal-aid program costs a Pell-eligible user more than the subsidized substitute",
    "prototype: outcome card reads 'A guaranteed job in <field>' with backing = PLACEHOLDER; price and accreditation are PLACEHOLDER; no signup, no measurement (index.html:111-127)",
    "https://paulgraham.com/ambitious.html: replacing universities is on the list, but the essay expects it to arrive in fragments and to start deceptively small, not as a frontal attack"
  ],
  "falsifier": "Evidence of a narrow, named group already hacking a workaround or paying for a bad substitute. For example, 3+ of 10 named 17-19-year-olds (or the parent who pays), shown the prototype with a real price and a real guarantee mechanism filled in, put down a refundable deposit or ask in writing to enroll.",
  "kill_condition": "By 2026-11-25, Kenneth has not hand-shown a priced version of the prototype to 10 named 17-19-year-olds or paying parents, or fewer than 3 of the 10 commit (refundable deposit or written enrollment request). Either means the idea is dead.",
  "test": "In 14 days (by 2026-11-25), fill in one price and one guarantee mechanism on the prototype, add a deposit/waitlist capture, and hand-show it 1:1 to 10 named 17-19-year-olds who are choosing between college and an alternative (plus the paying parent where relevant). Pass: at least 3 of 10 put down a refundable deposit or ask in writing when it starts. Kill: 0-2.",
  "changed": false,
  "new_evidence": ""
}
```
