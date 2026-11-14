---
agent: aston
query: "DELTA on 2026-11-10-ucc-lien-type-filter. Mercedes 2026-11-09-business-capital-lead-data (unchanged since 11-09 18:17) re-run against execution state; LinkedIn post + cold A (conservative) / B (assertive)"
date: 2026-11-14
platform: LinkedIn (post) + Email (cold A/B)
audience: Owner or floor head at a 10-60 seat business-capital outbound shop (MCA/RBF ISO, funder in-house desk, equipment-finance broker), NYC / Long Island / North Jersey, loading a purchased UCC-sourced list into the dialer every month
offer: Auctus builds a pre-load check on the list they already buy (lien type or secured-party split, government liens to their own file, repeat debtors collapsed, filing-agent rows kept). Ops build, not records. No price in copy.
cta: Post = comment LIEN for the itemized pack. Cold = 15 minutes on a named weekday afternoon.
angle_picked: Angle 1 (Same row, twice), unchanged except the CTA line
angle_alternates: Angle 2 = Tue 12-1 follow-up (was Thu 11-26, Thanksgiving) or the March 2027 spring-lien hook; Angle 3 = pinned first comment + LIEN DM opener
source_brief: JARVIS/wiki/raw/agents/mercedes/2026-11-09-business-capital-lead-data.md
prior_output: JARVIS/wiki/raw/agents/aston/2026-11-10-ucc-lien-type-filter.md
mode: delta
---

> **GATE (read before shipping anything):**
> - **This is a delta.** The Mercedes brief hasn't changed since 11-09 18:17, so every number, source and restriction in `2026-11-10-ucc-lien-type-filter` still stands. Only the five items under "What changed" move. Anything not reprinted here ships as written on 11-10.
> - **LinkedIn post: still CLEAR, but the slot now depends on one fact nobody has logged.** Did the 11-04 LINE post go up on Tue 11-10? `areas/content/auctus/performance.jsonl` has no entry after 2026-04-05, so the registry can't answer it. Only Kenneth's own LinkedIn activity can. The slot table is below.
> - **Cold A/B: still HELD.** Conroy has a name on the board but nothing in writing. The deals.json row `unnamed-commercial-lending-client-nov2026` still reads "[Company + contact — Kenneth to provide before deal advances]", and authority and timeline are both false. The gate date is unchanged at **Tue 2026-11-17**. The decision table below says what each 11-17 outcome does to these drafts, so nobody has to work it out again that day.
> - **Do not read the client's entity off the board.** A separate deals.json row names a Dennis Conroy at MTS Securities LLC. That's a broker-dealer prospect sourced on its own, and the lender row's notes say "No company name." Sharing a surname proves nothing. Until Kenneth writes the entity down, the reputation check has nothing to run on.
> - Still in **no outbox**, so cruise auto-send can't pick these up. `physical_address` is still null.

# Business-capital outbound floors: lien-type split, delta 11-14

Platform: LinkedIn (post) + cold email A/B
CTA: comment LIEN (post) / 15 minutes on a named weekday afternoon (cold)
Offer: a pre-load check on the UCC list the floor already buys, built by Auctus; no price in copy

## What changed since 11-10

| # | Change | Why | Where it lands |
|---|---|---|---|
| 1 | **Call windows.** "15 minutes Friday" and "Friday or Saturday" are gone. Asks now use Mon-Fri 12-5 or Sat 3-5 ET. | Kenneth moved Calendly to Mon-Fri 12-5 + Sat 3-5 on 11-12. That supersedes the Fri/Sat-only rule the 11-10 copy was written to. | Cold A, Cold B, LIEN DM close |
| 2 | **CTA itemized (les-00041, 11-12).** The CTA now lists the exact artifacts the post has already shown, not "the one-page version." | A new hard-constraint lesson landed after the 11-10 run. | Angle 1, 2, 3 closing lines |
| 3 | **Cold A subject: "tax liens" → "liens".** | The 11-10 constraint says the aggregate never calls every municipal lien a tax lien, and the old subject line broke it. The body already said "liens from towns." | Cold A |
| 4 | **Cold A window pinned.** "Over the last twelve months" now reads "From November 2025 through October 2026." | The sends are held until 11-17 at the earliest, so a rolling window drifts off the counted one. "Last April" in the cold copy is now "In April." | Cold A, Cold B |
| 5 | **Thanksgiving re-slot.** Angle 2's follow-up and the LIEN kill check both fell on Thu 11-26. | 11-26 is Thanksgiving. The follow-up moves to Tue 12-1. The kill read either moves or is avoided entirely, per the slot table. | Schedule |

les-00042 (11-13, run a low-end boundary case on a lesser-of statute) doesn't apply. No statute decides which UCC rows are leads.

## Slot table (the LINE fork)

| If the 11-04 LINE post... | LIEN Angle 1 posts | LIEN kill read | Follow-up Tue 12-1, 8:15am ET |
|---|---|---|---|
| **went up Tue 11-10** (register it now: `log-post.ps1 register`; its 7-day read is Tue 11-17) | **Thu 11-19, 8:15am ET** (unchanged) | **Fri 11-27** (day 8; 11-26 is Thanksgiving) | Angle 2 (April), only if LIEN clears its kill condition |
| **never went up** | **Tue 11-17, 8:15am ET** (no LINE read to protect, so take the earlier slot) | **Tue 11-24**, a full 7 days that close before Thanksgiving | LINE (11-04 Angle 1), only if LIEN clears. Angle 2 holds for March 2027. |

Either way, the 11-17 Conroy kill check has no bearing on the post. The post names no client, quote or registrant.

## Audience

Unchanged from 11-10. The reader is a floor head or owner, aged 30-45, in Manhattan, Long Island or North Jersey, reading on a phone between 7:30 and 8:30am before the floor opens. This month's UCC list is already on their mind.

Dominant emotion: irritation at wasted floor hours, plus a quiet suspicion the list is padded. Avoidance game. Frame: one field on the row decides whether it's a borrower or a lien.

## Angle 1: Same row, twice (ship this block as-is)

Two rows from Connecticut's UCC feed. Both are original filings against an LLC with a street address. On one, the secured party is a funder. On the other, it's the town tax collector.

The first business just took money. The second just got a lien from its town.

A list sold as "new UCC-1 filings" can't tell those two apart unless it carries one field. Connecticut publishes its whole index free. Twelve months of it, November 2025 through October 2026, come to 52,107 original filings. 19,001 of them (36%) are liens from towns, the IRS, the state revenue department and the Department of Labor.

They also bunch up. Last April the state took 3,455 municipal liens and 2,744 ordinary financing statements.

So the check runs before the list reaches the dialer. Read the lien type, or the secured party's name where a state doesn't label it. Move every government lien to its own file and collapse repeat filings against the same business.

One kind of row looks wrong and isn't. When CT Corporation files "as representative," there's a secured lender behind it, so that row stays on the call list.

The filing form is identical. The secured party is the lead.

Comment LIEN and I'll send all twelve months of the split behind that April number, the check above written out as four rules, and the query that pulls it from the state's feed.

## Angle 2: April (closing line only)

Body unchanged from 11-10. New close:

> Comment LIEN for all twelve months of the split and the filter as four rules.

## Angle 3: The state already labels it (closing line only)

Body unchanged from 11-10. New close:

> Comment LIEN for the four rules and the query.

## Cold outreach A: conservative (HELD, see gate)

**Subject:** liens in UCC lead lists

Hi {first_name},

I'm Kenneth, I run Auctus Systems & Ops. One question for {company}'s floor: does the UCC list you buy each month separate liens from financing statements?

Connecticut publishes its UCC index free. From November 2025 through October 2026, 36% of original filings were liens from towns, the IRS and the state, not businesses that borrowed. In April it was over half.

I can set up a check that pulls those rows before the list loads. Open to 15 minutes {day} afternoon?

Kenneth

*(Default for every row.)*

## Cold outreach B: assertive (HELD, see gate)

**Subject:** April's UCC list

{first_name},

In Connecticut's public UCC index, towns filed 3,455 liens in April against 2,744 ordinary financing statements. A monthly UCC list that doesn't separate the two was mostly liens that month.

The state labels every row with a lien type. A file that drops that column hands {company}'s reps the town's lien list and calls it new filings.

I can build the check that splits them before the dialer loads. 15 minutes {day} afternoon?

Kenneth
Auctus Systems & Ops

*(Use only where bmw/bosch find public evidence the shop buys UCC-sourced lists. Otherwise A.)*

**`{day}` rule:** use a named weekday at least two business days after the send date, Mon-Fri, for a call between 12 and 5 ET. Never Thu 11-26 or Fri 11-27. Don't write "this week" in its place. A named day is the ask.

## LIEN comment-reply DM (closing line only)

The table, monthly split, four rules, "What I haven't measured" line and source are all unchanged from 11-10. New last line:

> If you want it run on your own file, 15 minutes any weekday afternoon or Saturday after 3 works.

## 11-17 decision table (cold A/B)

The board stages this and Kenneth decides it. Nothing sends from this file.

| Conroy on 11-17 | What happens to cold A/B |
|---|---|
| **Entity, geography, lead definition and exclusivity all in writing, and exclusivity covers Tri-State funders/ISOs** | **Retire them for that scope.** The recipients are the client's competitors. Only Kenneth can decide whether any non-competing segment (equipment-finance brokers, say) sits outside the exclusivity, and only once the written scope exists. |
| **In writing, no exclusivity** | Run the reputation check on the named entity first. Then release to dyno-verified DMs that aren't the client's own ISOs, once `physical_address` is set. |
| **Killed ("quoted, unspecified")** | The conflict is gone, but so is the only demand signal this vertical had. Release only if the LIEN post clears its kill condition (2+ floor-operator LIEN comments). Then it still needs `physical_address`, bmw-sourced DMs, bosch-completed emails and dyno routing. If LIEN also misses, retire the vertical. |

## Why these work

- **Angle 1: one variable, held fixed (les-00038), with the CTA now itemized (les-00041).** The close names three artifacts the reader has already seen part of: the April number, the check described in paragraph five, and the state feed. So the ask can be checked and costs nothing to weigh. Loss aversion still carries the "so what."
- **Angle 2: an inverted ranking (les-00036).** Unchanged. The busy month is the bad month.
- **Angle 3: the signal is already in the artifact.** Unchanged. Its close now promises the query, which is the artifact that removes the "we'd need new data" objection.
- **Cold A: one self-qualifying question.** The subject now matches the body's claim exactly ("liens," not "tax liens").
- **Cold B: a named month and a specific consequence.** Unchanged except the ask. A named weekday inside Calendly's real window replaces a Friday-only slot that the booking page no longer enforces.

## Recommended pick

**Lead: Angle 1** (Same row, twice). The 11-10 reasoning holds: one image carries the whole argument. The only edit is the CTA.

**Alternate-use:**
- **Angle 2:** the Tue 12-1 follow-up if LINE went up and LIEN clears. Otherwise hold it for early March 2027.
- **Angle 3:** the pinned first comment under Angle 1, and the LIEN DM opener.
- **Cold B:** ad creative, if a sponsored slot at funders is ever run.

## Constraints that shaped the draft

- **Delta only.** The Mercedes brief's mtime (2026-11-09 18:17) is earlier than the 11-10 run, so nothing was re-counted. Every figure is reused from the 11-10 brief's CT data.ct.gov xfev-8smz count. 19,001 / 52,107 = 36.46%, and April's 3,455 / 6,502 = 53.1%, so "more than half" and "over half" both hold.
- **No entity inferred.** The Conroy lender row and the MTS Securities row stay separate. A shared surname isn't a written spec.
- **"SEC filings" still out.** The deals.json notes describe the quoted deal as "sourced from SEC filings + web signals." Mercedes's use restriction still bars that claim from copy, and none of this copy makes it.
- **Call hours from Calendly, not from the stale docs.** `os/auctus/inbound/market/2026-10-07-free-call-rollout.md` and `free-call-script.md` still say Fri/Sat. They belong to TORQUE, and this run didn't touch them.
- **Kill condition (unchanged):** fewer than 2 floor-operator LIEN comments within 7 days of the post. If LINE also misses (or never ran), the funder-floor audience isn't on Kenneth's LinkedIn. **Kill check:** Tue 2026-11-24 if LIEN posts 11-17, Fri 2026-11-27 if it posts 11-19.
- **Verification:** `bin/slop/score.py` returned 0.0 on Angle 1, Angle 2 and Angle 3 (with the new closes) and on both cold bodies, with zero named tells on any of them. The three new closing lines scored as one standalone fragment file came back at 100. That score is a structure-only artifact: three sentences gave a CV under the 150-word floor, with no tells. Inside their posts the same lines score 0.0. `bin/outbound/human_voice.py` gave 2/2 pass. The cold bodies are 84 and 79 words, both under the 90-word cap.

## Sources

Accessed 2026-11-14.

1. **aston 2026-11-10, UCC lien-type filter**: JARVIS/wiki/raw/agents/aston/2026-11-10-ucc-lien-type-filter.md. Every figure, the DM table, the source query and the use restriction. Tier: internal, primary-sourced (CT data.ct.gov xfev-8smz).
2. **Mercedes 2026-11-09, business-capital lead data**: JARVIS/wiki/raw/agents/mercedes/2026-11-09-business-capital-lead-data.md. Unchanged since 11-09 18:17.
3. **areas/auctus/lambo/deals.json**: row `unnamed-commercial-lending-client-nov2026` ("Conroy (Commerical Lending)"), next_touch 2026-11-17, duplicate merged 11-13. This is the gate state.
4. **Chairman 2026-11-13 executive brief**: JARVIS/wiki/raw/agents/chairman/2026-11-13-executive-brief.md. The Conroy four-facts ask and the 11-17 kill check.
5. **areas/content/auctus/performance.jsonl**: last entry 2026-04-05. The LINE post was never registered.
6. **bin/loops/lessons/aston-content.md**: les-00041 (applied) and les-00042 (not applicable).
