---
agent: bugatti
query: Map the a16z speedrun SR008 bar for a pre-traction consumer self-dev app: dates and terms, in-lane alumni and their traction, what the application asks for, partner stance on identity/self-dev, as numbers Kenneth can hold his Oct 12 D7 against.
date: 2026-10-10
mode: default
scope: a16z speedrun only. First-party program pages, speedrun's own company directory (all 7 cohorts, 321 companies, enumerated through its public API), speedrun's Substack, and trade press. Internal repo state was checked for the D7 premise.
top_finding: Speedrun publishes no traction threshold. Its own pages say metrics are "encouraged but not required" and it selects on the team. Its consumer share fell from 31% (SR004) to 9% (SR007), only 5 of 321 alumni are self-dev, and 3 of 321 list a team of one. The D7 number this entry was built around doesn't exist: the 10-05 row in the friends-beta tracker is blank.
---

VERIFY: (1) That the friends beta actually opened on 10-05. `areas/alt-ego/beta-launch/tracker.md` has an empty 10-05 row, and the last readiness readout showed 0 users in prod. If the launch happened outside JARVIS, the D7 section below needs re-reading. (2) The priority window (Oct 12–Nov 1) and the $500K-for-10% terms. Re-pull the first-party pages on the day you submit. (3) The cohort-composition counts. They're computed from industry tags and current team sizes that companies report about themselves, not from an audited roster.

# a16z speedrun SR008: the bar for a pre-traction consumer self-dev app

## Restate
The question: what does it take for a pre-traction consumer self-dev app with a solo student founder to get into a16z speedrun SR008, stated as numbers Kenneth can compare against his first beta cohort's D7 on Oct 12? The entry asked for four things: (1) re-verify the SR008 dates and terms first-party; (2) list in-lane speedrun alumni and the traction each had when accepted; (3) what the application asks for; (4) any speedrun partner on record for or against identity/self-dev or 18+ consumer social. Default mode (findings plus Alt. Ego implications). No one was contacted.

## Findings (sorted by bucket)

### Competitive threats
1. **PicPet (SR006) runs a funded friend-graph mechanic, the nearest speedrun analog to Brotherhood's social layer.** Its speedrun profile reads: "Social messaging platform where friendships feed virtual pets. >240K DAU and >45% D90 bounded retention." Team of 6. Source is speedrun's own directory text, so this is self-reported and single-source (unverified). [4]
2. **Fictional (SR007) is a funded AI-character persona app at consumer scale.** Its profile reads: "Consumer app for living AI characters. >1.3M users, with average sessions lasting 1.4 hours." Team of 2, SR007 (the cohort that ends 10-11). Self-reported, single-source (unverified). [4]

### Fundraising data points
1. **SR008 dates (confirmed, first-party).** The apply page says "Our priority application window runs October 12 through November 1," that priority applications "are reviewed fastest," and "we accept applications year-round." The FAQ says SR008 "runs from late January through April 2027 in San Francisco." The program is 12 weeks, "In-person attendance is required," and review is rolling, "usually within 4–6 weeks." One aggregator lists a "09/25/2026" deadline without saying which cohort it belongs to. The first-party pages contradict it. [1][2][9]
2. **Terms (confirmed on two first-party pages plus TechCrunch).** "We invest $500K for 10% upfront in a SAFE and another $500K in your next round within 18 months." Speedrun gets a pro-rata right and "No board seat." TechCrunch adds that the second $500K goes in "on terms agreed by other investors." The deal page does not say whether the SAFE is post-money. If 10% is measured post-money, the implied cap is **$5M post** (inference: $500K / 10%). [2][3][7]
3. **Credits figure is inconsistent across a16z's own surfaces.** The deal page says ">$10M," the apply page says "$10M+ … 250 partnered tools-providers," and TechCrunch (Feb 2026) says "$5 million." This is a disagreement, so I'm reporting both rather than averaging. It isn't load-bearing. [1][3][7]
4. **Selectivity: about 0.3%.** Speedrun's 2026-01-14 Substack roundtable says it "considered over 19,000 pitches for SR006" with "under 0.4%" selected, and the FAQ says "lower than 0.4%." The directory lists **59** SR006 companies, and 59 / 19,000 = **0.31%**. TechCrunch says about 10% of applicants reach the video-call stage, roughly 1,900 calls for SR006 (inference: 10% × 19,000). [2][4][6][7]
5. **Stated bar: team over traction (confirmed across three first-party or trade sources).** From the FAQ: "Early signs of market validation (e.g., prototypes, metrics), which are encouraged but not required." From the roundtable: "revenue is great, but it's not a pre-requisite," "I would actually much rather see really great validation at the early stage than small amounts of traction," and "what we want is evidence that you've done outlier things." From the GM, Joshua Lu, in TechCrunch: "What we really want to hear about is why this founding team is really good together," and they want "a little spark we can fan the flames on." No source gives any number for users, revenue, or retention. [2][6][7]
6. **Solo, student, and entity rules (confirmed, FAQ).** Solo founders: "Absolutely. You can apply to speedrun as a solo founder!", though the FAQ notes multi-founder teams are "generally preferred." Students: "You can apply as a student … but our 12-week program requires a full-time commitment." Entity: speedrun helps incorporate "as needed," so not having a company yet doesn't block an application. [2]
7. **Solo base rate: 3 of 321 alumni list a team of one (0.9%).** Those are Sounding (SR005, consumer wellness) plus two non-consumer SR007 companies. Caveat: `team_size` is the company's current headcount, not its founder count, so solo founders who have since hired are missed. Treat 0.9% as a floor, not the true rate. [4]
8. **Consumer share inside speedrun is falling. These are full-population counts, not a sample.** Consumer or B2C-tagged companies by cohort: SR001 4/25 (16%), SR002 2/25 (8%), SR003 6/32 (19%), **SR004 13/42 (31%), SR005 13/59 (22%), SR006 6/59 (10%), SR007 7/79 (9%)**. Across all seven cohorts that's 51/321. In SR007, 48/79 companies (61%) carry the "AI Agents" tag and none carry "Gaming," even though speedrun began as a games accelerator. [4]
9. **In-lane alumni: 5 of 321 (1.6%) are self-dev or wellness. None are identity or personality products.** First Voyage (SR005, team 2), Sounding (SR005, team 1), Manifest (SR003, team 3, "Gen Z mental health"), NoMi (SR003, team 4, "the end result of therapy … play a game"), and trophi.ai (SR004, team 15, "AI coaching … for any skill"). I searched every preamble across all 321 companies for personality, identity, archetype, and self-discovery terms and found 0. The adjacent persona and companion companies are SoulLink (SR005), AndThen (SR005), Fictional (SR007), and PicPet (SR006). [4]
10. **Traction at acceptance is not published. Only profile text survives, and it shows mostly no numbers.** Share of profiles with any metric (users, DAU, ARR, $, retention): SR001–SR004 0%, SR005 8%, SR006 24%, SR007 10%. For consumer companies in SR005–SR007, 7 of 26 show a metric. The consumer numbers on record are PicPet ">240K DAU, >45% D90 bounded retention," Fictional ">1.3M users, 1.4h sessions," DRS "$1.3M ARR, up 2x MoM," Zero Billion "$2M annualized revenue," Color "2.5M ARR," and Manifest "15.8 million manifestations since the start of Speedrun." That last one is explicitly a during-program number, which means these profiles are written at or after demo day, not at acceptance. [4]
11. **First Voyage, the one in-lane comp, shows what an accepted pre-traction team looks like.** The speedrun profile lists cohort 005, "2 Employees," and no First Voyage metric. Founder signal is the whole case: "Growth marketing at AnchorFree, 500M+ users" and a prior company, Coachify, at "$1.5M ARR." It went on to raise a $2.5M seed (speedrun + SignalFire + True Global, 2025-12-15), which bugatti verified on 06-27. [5][11]
12. **No speedrun partner is on record, for or against, on identity/self-dev or 18+ consumer social.** This pass found none: not in the Substack roundtable (8 named participants: Rigney, Mosavat, Bennett, Segal, Shank, Saleh, Kirwin, Lu), not in TechCrunch, and not on the program pages. Speedrun is now described as "horizontal": "founders of any type of startup can apply." This is a confirmed absence for these sources, not proof that no such statement exists. [6][7]

### Product / positioning insights
1. **Speedrun's self-dev alumni lead with a mechanic, not with self-improvement.** First Voyage is "Modern mythologies…", NoMi is "…all you have to do is play a game," and PicPet is "friendships feed virtual pets." No in-lane profile uses the words "self-improvement," "personal growth," or "best version." [4]
2. **When speedrun consumer companies publish a number, it's a scale number paired with one depth number.** Examples: DAU + D90 bounded retention (PicPet), users + session length (Fictional), ARR + MoM growth (DRS). No consumer profile cites D1 or D7. [4]

## Structured data

```json
{
  "rounds": [
    {"company": "a16z speedrun standard deal (SR008)", "round": "Accelerator / pre-seed", "amount_usd": 500000, "lead": "a16z speedrun", "participants": [], "valuation_post_usd": 5000000, "date": "2027-01", "terms": "$500K for 10% on a SAFE upfront; +$500K in next round within 18 months at that round's terms; pro rata right; no board seat. valuation_post_usd is (inference) from $500K/10% — deal page does not say post-money.", "dilution_pct": 10},
    {"company": "First Voyage (Momo)", "round": "Seed", "amount_usd": 2500000, "lead": "a16z speedrun (co-led per coverage)", "participants": ["SignalFire", "True Global"], "valuation_post_usd": null, "date": "2025-12-15", "terms": "undisclosed; carried from bugatti 2026-06-27", "dilution_pct": null}
  ],
  "investor_moves": [
    {"investor": "a16z speedrun", "action": "consumer/B2C share of cohort fell 31% -> 9% (SR004 -> SR007)", "company": "program-wide", "date": "2026-10-10"},
    {"investor": "a16z speedrun", "action": "SR008 priority window opens", "company": "program-wide", "date": "2026-10-12"}
  ],
  "ranks": [],
  "category_size": {
    "total_active_companies": 321,
    "new_entrants_in_period": 79,
    "category_revenue_usd": null,
    "growth_yoy_pct": null,
    "note": "total = all speedrun alumni SR001-SR007 in the public directory; new_entrants = SR007. Not a market size."
  },
  "cohort_composition": [
    {"cohort": "SR001", "n": 25, "consumer_b2c": 4, "with_metric": 0, "team_of_one": 0},
    {"cohort": "SR002", "n": 25, "consumer_b2c": 2, "with_metric": 0, "team_of_one": 0},
    {"cohort": "SR003", "n": 32, "consumer_b2c": 6, "with_metric": 0, "team_of_one": 0},
    {"cohort": "SR004", "n": 42, "consumer_b2c": 13, "with_metric": 0, "team_of_one": 0},
    {"cohort": "SR005", "n": 59, "consumer_b2c": 13, "with_metric": 5, "team_of_one": 1},
    {"cohort": "SR006", "n": 59, "consumer_b2c": 6, "with_metric": 14, "team_of_one": 0},
    {"cohort": "SR007", "n": 79, "consumer_b2c": 7, "with_metric": 8, "team_of_one": 2}
  ],
  "consumer_benchmarks_published": [
    {"company": "PicPet", "cohort": "SR006", "metric": "DAU", "value": ">240000", "depth_metric": "D90 bounded retention", "depth_value": ">45%", "timing": "profile text, post-acceptance"},
    {"company": "Fictional", "cohort": "SR007", "metric": "users", "value": ">1300000", "depth_metric": "avg session", "depth_value": "1.4h", "timing": "profile text, post-acceptance"},
    {"company": "DRS", "cohort": "SR007", "metric": "ARR", "value": "$1.3M", "depth_metric": "MoM growth", "depth_value": "2x", "timing": "profile text, post-acceptance"},
    {"company": "First Voyage", "cohort": "SR005", "metric": "none published", "value": null, "depth_metric": "team size", "depth_value": "2", "timing": "profile text"}
  ]
}
```

New keys this run: `cohort_composition`, `consumer_benchmarks_published` (see Next pass).

## Implications for Alt. Ego
- **Fundraising, the D7 premise:** Speedrun publishes no D7 bar. On its own pages it selects on the team (findings F5, F11). Separately, the D7 this entry wanted to measure has no evidence of existing: the 10-05 row in `tracker.md` is blank. Even if the beta did open, a ~25-person friends cohort can't produce a number that means anything. At n=25 and a true D7 of 40%, the 95% interval is about ±19pp (inference: 1.96 × √(0.4 × 0.6 / 25) ≈ 0.19). The only in-lane retention number speedrun has published is PicPet's >45% D90 at >240K DAU, measured after the program. Hold the Oct 12 number against nothing. Treat it as proof that the loop runs, not as a bar.
- **Fundraising, what actually gets judged:** The application is the founder. First Voyage got in with 2 people and no published metric, carried by a 500M-user growth résumé and a prior $1.5M-ARR company (F11). Kenneth's equivalent is two shipped companies and a live product. That's the case to make in the 6–10 slides (F5, ref 6). He's a solo founder in a program that prefers teams, with a 0.9% floor base rate for teams of one (F6, F7). Name that up front rather than leave it as a hole. Lu's words are "no glaring holes."
- **Fundraising, the real gate is the calendar, not the bar:** SR008 is full-time, in person in SF, late January to April 2027 (F1, F6). That's Seton Hall's spring semester. Applying is only worth it if Kenneth would actually take a leave if accepted. Decide that before you submit, because review takes 4–6 weeks and an acceptance would land around the end of the fall semester.
- **Fundraising, price:** Accepting sets Alt. Ego's first price at about $5M post (inference, F2). The raise brief's unverified comp was about $10–11M pre. Decide whether that's an acceptable first price before applying, as the 10-03 raise brief already flagged.
- **Threat / positioning:** Speedrun already owns First Voyage in gamified self-care and PicPet in friend-fed social pets (F1 threats, F11). Position Alt. Ego as the one product neither of them is: identity plus peer-proven status. Lead with the mechanic, not "self-improvement" (product F1). Speedrun's self-dev portfolio has no identity product (F9). That's the gap you're filling, not a signal that they want it.
- **Timing:** Speedrun's consumer share has dropped to 9% (F8). The lane is cooling inside this program. Submit inside the priority window on founder and product signal if the leave question is a yes. Don't let wave 1 wait on a D7 that can't carry weight.

## Where I'm uncertain
- **Acceptance-time traction:** No source publishes it. Every in-lane metric above is post-acceptance profile text. The question "what traction did each have when accepted" can't be answered from public primaries.
- **Beta status:** The repo shows no beta data. The launch may have happened and been logged elsewhere. If there's a real 10-05 cohort, the n=25 argument still holds.
- **Post-money vs pre-money SAFE:** The deal page says only "SAFE." The $5M post figure is arithmetic, not a stated cap.
- **Directory tags are self-reported:** Industry tags and `team_size` are what each company entered and may change over time. The consumer-share trend is directionally solid (it covers the full population), but individual tags can be wrong.
- **Partner stance:** A missing statement in the sources I read isn't proof that none exists. I didn't search partners' X feeds or podcasts.

## Next pass
- Search speedrun partners' X/podcast output (Troy Kirwin, Joshua Lu, Andrew Chen) for any public read on consumer self-improvement, identity, or 18+ social. That's the one ask from this entry still unanswered.
- If the beta opened, re-run with real cohort numbers. Swap the n=25 interval for the actual n, and compare against PicPet's D90 only once there's a D30+ curve.
- Schema: `cohort_composition` and `consumer_benchmarks_published` are new keys. Keep them if a YC/PearX bar run follows, so the program bars stay comparable.

## Sources

Accessed 2026-10-10. Tiers: **primary** (program page, company directory, program's own newsletter), **trade** (industry press), **scraped** (third-party aggregator).

1. **speedrun apply page.** https://speedrun.a16z.com/apply — priority window Oct 12–Nov 1, year-round, up to $1M, $10M+ credits. Tier: primary.
2. **speedrun FAQ.** https://speedrun.a16z.com/faq — SR008 dates, terms, solo and student rules, <0.4%, 60–70 teams, 4–6 week review. Tier: primary.
3. **speedrun deal page.** https://speedrun.a16z.com/the-deal — $500K/10% SAFE, +$500K within 18 months, pro rata, no board seat, >$10M credits. Tier: primary.
4. **speedrun company directory and its public API.** https://speedrun.a16z.com/companies (SR007, embedded page data) and https://speedrun-api.a16z.com/api/companies/companies/?cohort=SR001…SR006 — full rosters, 321 companies, with industries, team_size, and preamble. Counts were computed by bugatti. Tier: primary.
5. **speedrun founder profile, First Voyage.** https://speedrun.a16z.com/companies/first-voyage/besart-copa — cohort 005, 2 employees, founder background. Tier: primary.
6. **speedrun Substack, "What We Look for In Applications" (2026-01-14).** https://speedrun.substack.com/p/what-we-look-for-in-applications — 19,000+ SR006 pitches, revenue not required, 6–10 slide deck. Tier: primary.
7. **TechCrunch, "How to get into a16z's super-competitive Speedrun startup accelerator program" (Dominic-Madori Davis, 2026-02-15).** https://www.techcrunch.com/2026/02/15/how-to-get-into-a16zs-super-competitive-speedrun-startup-accelerator-program/ — Joshua Lu quotes, ~10% reach the call stage, $5M credits, second tranche terms. Tier: trade.
8. **a16z, "Applications for a16z speedrun SR007 are now open."** https://a16z.com/applications-for-a16z-speedrun-sr007-are-now-open/ — seen in search results only (credits figure). Not read in full. Tier: primary (unread).
9. **The VC Corner, speedrun funding guide.** https://www.thevccorner.com/p/a16z-speedrun-accelerator-funding-guide — unlabeled "09/25/2026" deadline, contradicted by [1][2]. Tier: scraped.
10. **Causo hub, how to apply to speedrun 2026.** https://hub.causo.ai/guides/how-to-apply-to-a16z-speedrun-2026 — SR008 Jan–Apr 2027, deadline unpublished. Tier: scraped.
11. **Internal:** `JARVIS/wiki/raw/agents/bugatti/2026-06-27-momo-first-voyage-deep-map.md` (First Voyage seed), `areas/alt-ego/raise/brief.md` (10-03 sequencing, price comp, entity), and `areas/alt-ego/beta-launch/tracker.md` (blank 10-05 row).

### Triangulation notes
- **Priority window Oct 12–Nov 1:** [1] first-party, plus the raise brief's own 10-03 read of the same page. Two reads of one source, so this isn't independent triangulation. [10] agrees on SR008 timing. [9] disagrees, but its date isn't labeled to a cohort.
- **$500K for 10% plus $500K follow-on:** [2] and [3] are two first-party pages from the same publisher, and [7] confirms independently as trade press. They converge. Only [7] gives the second tranche's price ("terms agreed by other investors").
- **Selectivity:** [2] (<0.4%) and [6] (19,000+, <0.4%) are both first-party. Dividing by the [4] roster count gives 0.31%, which is consistent with both. [7] says "less than 1%" overall, which is looser but doesn't conflict.
- **Consumer share trend:** computed from one source ([4]) over the full enumerated population. It isn't triangulated, but it's a count of the whole roster, not a sample. Per lesson les-00002, these are self-reported tags from a single upstream source.
- **In-lane traction numbers:** each one is single-source company self-description inside [4], marked (unverified) where used. None was independently confirmed this pass.
