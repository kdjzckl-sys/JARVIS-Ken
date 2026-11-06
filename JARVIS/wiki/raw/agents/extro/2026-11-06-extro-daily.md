---
type: agent-brief
agent: extro
slug: extro-daily
date: 2026-11-06
lanes: [s-and-t, college, faculty]
sent: 0
---

# Extro daily pass, 2026-11-06: 3 sourced, 5 drafted, nothing sent

**Answer first.** The queue had 8 moves. Two had live drafts whose call days had passed without the message going out (Topczewski, Allan Garcia). Both are fixed in place and dated Mon 11-09. Zanzalari's direct email is re-dated to Tue 11-10 with no text change. The other five are held, each for a named reason. Three net-new S&T people entered the CRM: analyst 1, associate 1, VP 1, MD 0. Each has a connection note under 300 characters. All 23 follow-ups already have text from earlier sheets, and none is recorded as sent. **The constraint now is sending, not drafting.** Send sheet: `areas/network/connect/drafts/2026-11-06.md`.

## The connect queue (part 0)

| id | move | outcome | send |
|---|---|---|---|
| christopher-topczewski | report_back | Thread re-read: unchanged since 03-17, so the 10-27 draft never went out. Same text, new call days (Tue 11/17 / Thu 11/19). | Mon 11-09 |
| allan-garcia | linkedin_note (open) | Unsent; 10/29 and 11/4 had passed. Cut from 61 to under 60 words, and the "10 minutes" ask (gate CLICHE) became a one-line question. | Mon 11-09 |
| danielle-zanzalari | ask_for_intro (open) | Intro refused again (faculty at his own school; going through a dean is a false bridge). The direct email is unchanged. | Tue 11-10 |
| mark-couch | report_back | **Held.** The report-back would be about following up with Prof. Kahn, and `amelia-kahn.md` says that email is still staged, not sent. | after Kahn |
| morgan-stanley-campus-recruiting | exchange_feature | **Held.** An inbox has no "path" to feature, and the Early Insights window closed 10-30. The real door is michelle-tong (11-16). | none |
| li:ray-brugueras | linkedin_note | **Held: no hook.** "Associate, Blackstone" names no group. His only thread is Kenneth's unanswered 2025-09 PE ask. | Kenneth reads profile |
| li:sadie-owens | linkedin_note | **Held: no hook.** Never messaged, and "Associate, Prudential" names no unit. | Kenneth reads profile |
| edward-zychowicz | affinity_open (open) | **Held**, `blocked_by: ken-freeman.md` (category saturation). Earliest 11-18, after Freeman resolves. | ≥ 11-18 |

**Follow-ups (23):** no new text. Every one has a staged follow-up on `connect/drafts/2026-11-04.md` (coverage checked by script today), so a second text would set up a double send. **Aadi Thayyar's followup-t1 is 29 days overdue and has appeared on 9 sheets.** Send it, or log the thread quiet.

## Sourced (part A)

| file | person | seat | tier | source (retrieved) | why them |
|---|---|---|---|---|---|
| [[terrell-anderson]] | Terrell Anderson | AVP, Trader, ClearBridge Investments (NYC) | associate | clearbridge.com/team/terrell-anderson | On ClearBridge's centralized trading desk since 2018, Morehouse accounting degree. Shortlisted for The TRADE's 2026 North America Rising Stars (winners named 11-19). |
| [[ryan-logan]] | Ryan Logan | VP, Trader, ClearBridge Investments (NYC) | vp | clearbridge.com/team/ryan-logan | Cross Asset Sales Trader at Cowen, then Multi-Asset Trader at Zimmer Partners, then ClearBridge in 2025. He has sat in the sales-trading seat Kenneth wants and in the buy-side seat it serves. |
| [[zeena-bazzaz]] | Zeena Bazzaz | Trading Analyst, Jupiter Asset Management | analyst | thetradenews.com 2026 Rising Stars of Trading and Execution | One of 25 Rising Stars for 2026 and one of three analyst-titled honorees. **London, no NY desk, low priority:** an informational contact, not an advocate. |

**Sourcing down the desk:** Anderson and Logan sit on the same ClearBridge desk. Head of Trading Patrick Collier (an MD) was skipped because two juniors there were reachable. Their sends are a week apart (11-10 and 11-17). **No Seton Hall alum** turned up in a junior markets seat.

**Rejected, with the field that failed:** Kristopher Vasquez, Julius Rees, Ankit Srivastava (already in the CRM). Dhawal Mehta (GS "Interest Rate Trader", on an undated Rutgers alumni page, so the title can't be dated). Echo Chang, Evan Kerich, Amy Cotton, Audrey Moore ("trader" only, no rung). Casey Fox, Elizabeth Kim, Rupanil Jain, Joseph Abramson, Kirsten Chalke, Matthew Jiang (2026 Bond Buyer Rising Stars: no desk printed, or public-finance banking rather than markets). Shawn Lasrado, Jamie Zikos and the rest of the NA Rising Stars shortlist (no title anywhere). Yash Yadav and Zhe Zhao (quant developer, not a markets seat). Aylin Erdal (summer analyst). Mari O'Hara and Daniel Lindfalk (UK-only firms). The TRADE's 2025 NA list is already worked (Persaud and Simandl are on file). **Don't re-run:** the 2026 Bond Buyer Rising Stars for markets seats.

## Drafts (part B)

Three connection notes. Full text, character counts, send dates and follow-up triggers are on the send sheet and in each contact file's `## Drafts`.
- Anderson, 267 chars, Tue 11-10. The hook is his 2018-to-now desk tenure plus the Morehouse accounting background.
- Bazzaz, 256 chars, Thu 11-12. The hook is the Rising Star award.
- Logan, 299 chars, Tue 11-17. The hook is the Cowen-to-Zimmer-to-ClearBridge path. Rewritten today because the sourcing draft scored SIGNAL 49.

**On the gate:** every text this pass scores SIGNAL 59 on `--stdin`. The only flag is ANCHOR "cannot judge: no facts on file for this recipient", which is what stdin returns because it can't see the contact file. Every hook was instead checked against the retrieved source quote in the person's file. No two texts on the sheet share a sentence (checked by script).

## Finding: the tier mix, re-derived from disk

A script counted `tier:` on all 443 `network: s-and-t` files (690 contacts in total): **md 154 | analyst 104 | vp 80 | associate 48 | c-suite 22 | empty 16 | recruiter 9 | director 5 | faculty 4 | unknown 1. MD share is 34.8%.** That is lower than the ~48% the pass brief cites, but still above the ~25% line, so the one-MD-per-pass cap stays on. The 10-05 figure in `state.md` (md 71 / analyst 62 / ...) was more than a month stale and has been replaced. Four values outside the enum (`c-suite`, `director`, `unknown`, `faculty`) now cover 32 files. The tier-mapping table that `state.md` has asked Kenneth for since 09-18 is still the fix.

## What Kenneth does next

1. Send Topczewski and Garcia Mon 11-09, Zanzalari Tue 11-10, and the three notes on their dates.
2. Send the Prof. Kahn email from SHU Outlook Drafts. That unlocks the Couch report-back.
3. Open the Brugueras and Owens profiles and read their groups. That unlocks two notes, plus Natalie Chizmadia's on the same pattern.
4. Clear the follow-up backlog: Thayyar either goes out or gets logged quiet. Run `py -3 bin/network/mark_sent.py <slug>` for anything already sent.

Nothing was sent, and no LinkedIn action of any kind was taken. `compass.md`, `memory.md` and `decisions/` were not touched.
