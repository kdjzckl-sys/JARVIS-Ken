# Jobs lens — round 1

**Restatement:** A debt-free school that takes no federal aid, aimed at 18-year-olds. Students pick the creative fields they want, learn AI-era skills by making projects, and are promised a guaranteed job. Students or their parents pay.

Lens sources: the 1997 WWDC closing Q&A (start from the customer experience and work back to the technology; focus means saying no), Isaacson's *Steve Jobs* ch. 25 (the product line cut to a four-cell grid), the 1998 BusinessWeek interview (people often don't know what they want until you show them), and Isaacson on end-to-end control and simplicity. All paraphrased.

## Through this lens

**1. The one moment, and is it delightful?** The prototype's moment is a tile picker. You tap up to two of eight creative fields (index.html:27-36, :63-74) and get a four-step "path" ending in "A guaranteed job in <field>" (index.html:111). The picker feels nice to use: hover lift, glow on the chosen tile, staggered reveal. But the personalization behind it is fake. Everyone who picks Music first gets the same hard-coded list, and the second pick only adds "(with a X angle)" to step 3 (index.html:86-87). The card that carries the whole promise reads "What backs this guarantee: PLACEHOLDER · not decided" (index.html:112). The moment works mechanically, but nothing is in it yet.

**2. One sentence a non-expert understands?** Yes: "a debt-free school where you pick what you want to make and get a guaranteed job." But that sentence makes four promises (affordable, no debt, your choice, a job) plus a fifth, "not boring" (PITCH.md:6, :12). On screen, two of them are placeholders: there's no price (index.html:123) and nothing backs the job (index.html:112). The other two are a funding stance and a menu.

**3. What did Kenneth cut?** Nothing. The pitch keeps all four problems, a main market plus two secondary ones (PITCH.md:9), and leaves federal aid open as an option (PITCH.md:12). Every decision that would define the product (format, length, delivery, accreditation, curriculum, what backs the guarantee, price) is `UNKNOWN` (PITCH.md:14, :20). The only cut anywhere, creative tracks only, was made by the prototype build, not by Kenneth (FACTS.md §6, "Narrowing the build made"). At the portfolio level: the registry holds 32 ventures, another new one (re-fund) went to the council the same day, and six kill checks fall due in the next five weeks (FACTS.md §5). That is the sprawling product line from Isaacson ch. 25 before the cut, not after it.

**4. Experience first, or technology/structure first?** Structure first. The first words on screen are a financing stance, "No federal aid · no student debt · you choose" (index.html:57). An 18-year-old experiences none of those as a product. They experience a price, a day of learning, and a job offer, and none of the three is shown. "Skills that matter in the age of AI" shows up only as an adjective on standard creative projects ("AI-assisted mixing", "AI clipping tools", index.html:28-35). The pitch's one real experience goal, "I don't want to make it boring", is never shown. The prototype lists projects. It doesn't let you feel a class.

**5. Would someone show this to a friend unprompted?** Unlikely. The result screen has placeholder chips on every step length, the price, the format and the guarantee (index.html:102, :112, :123, :127), plus a note that "The curriculum hasn't been designed yet" (index.html:93). A user can't share an offer that has no terms. What's left is a majors list, and Full Sail already sells accredited degrees in these exact film, game and music fields (FACTS.md §1 row 9).

**End-to-end control (Isaacson).** A school's end-to-end experience ends at the job. That is the one part of this product the founder doesn't control, it is unbacked, and it is the part that BloomTech was sanctioned for marketing ahead of the product (FACTS.md §3). The product's defining moment is the piece furthest from being owned.

**Unknown to this seat:** what the learning moment itself would feel like. No artifact shows it, so I can't judge whether "not boring" is achievable here.

## The deciding reason

The product is a school, and a school's experience is the learning plus the outcome. The prototype shows neither. It shows a picker whose personalization is a string append, and an outcome card that is a placeholder. This is the lens's instant-PASS pattern: an experience-led category (18-year-olds, explicitly "not boring") where the prototype is merely functional. The focus test fails too. The pitch cut nothing, every core product decision is `UNKNOWN`, and it arrives as venture 32 on a day with a second new pitch. Focus means saying no, and this pitch hasn't said no to anything yet, including itself.

```vote
{
  "seat": "jobs",
  "round": 1,
  "restatement": "A debt-free school that takes no federal aid, aimed at 18-year-olds, where students pick creative fields, learn AI-era skills by making projects, and are promised a guaranteed job, paid for by students or their parents.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "prototype: the outcome card reads 'A guaranteed job in <field>' over 'What backs this guarantee: PLACEHOLDER · not decided' (index.html:111-112)",
    "prototype: the second pick only appends '(with a X angle)' to stage 3; every user with the same first pick gets an identical hard-coded path (index.html:86-87, :27-36)",
    "prototype: price, format/accreditation and every stage length are PLACEHOLDER chips, and the result screen says 'The curriculum hasn't been designed yet' (index.html:93, :102, :123, :127)",
    "prototype: the first words on screen are a funding stance, 'No federal aid · no student debt · you choose', not an experience (index.html:57)",
    "PITCH.md:14 and :20: format, length, delivery, accreditation, curriculum, guarantee backing and price are all UNKNOWN",
    "PITCH.md:6, :9, :12: four problems, a main market plus two secondary ones, and federal aid left open; nothing cut",
    "FACTS.md §6: the creative-only narrowing was made by the prototype build, not by the pitch",
    "FACTS.md §5: 32 ventures in the registry, re-fund pitched the same day, six kill checks due in the next five weeks",
    "FACTS.md §1 row 9: Full Sail already sells accredited bachelor's programs in the same film, game and music fields"
  ],
  "falsifier": "Kenneth commits to one v1: one track, one format, one price, and one named, checkable backing for the outcome (e.g., signed employer slots or a cash refund term). He writes down three things v1 will not do. Then a prototype of the learning moment itself (one session or project experience, not a picker) gets at least 4 of 5 unguided target users to the core moment, and at least 2 ask unprompted to share it or to be told when it opens.",
  "kill_condition": "Dead if, by 2026-11-25, Kenneth can't name the three things v1 will not do and turn the four on-screen placeholders (price, format, stage length, guarantee backing) into decisions. Also dead if, by 2026-12-09, fewer than 4 of 5 unguided users can say back in one sentence what they'd get and what it costs.",
  "test": "14 days, under $0. Kenneth makes one decision for each placeholder (price, format, length, guarantee backing), cuts to one track, and puts those into the prototype. He watches 5 target users (18-plus first-years he already knows) use it unguided, without explaining it. Pass (proves this PASS wrong): at least 4 of 5 reach the path screen and correctly say back what they'd get and what it costs, and at least 2 ask unprompted to share it or to be told when it opens. Kill: 2 or fewer can say it back, or 0 ask to share.",
  "changed": false,
  "new_evidence": ""
}
```
