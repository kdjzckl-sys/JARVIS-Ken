# MUSTER LinkedIn posts (10). Drafts for Kenneth to post by hand. Nothing here has been posted.

Every post is built from one real row in `prototype/data/` (actions.json unless noted). Row facts are cited in each heading, not in the post. Post only after Kenneth confirms the name and the handles. Profile disclaimer: not investment advice. Slop scores: `slop-scores.md`.

---

## 1. Boeing, P-8A (row: BA / N0001924C0025 / PZ0001 / 2026-05-27 / $3,025,924,314)
$3.03 billion. One line.

On May 27 the Navy obligated that to Boeing on contract N0001924C0025. The record reads "P-8A Lot 13 definitization," covering aircraft for Canada, Germany, the US Navy and Singapore, plus an option aircraft for Norway. It is larger than the biggest single line of any other ticker in my 90-day pull.

I am building MUSTER, a tape that maps every DoD obligation to the public company it moves. Each row links to its award page.

A&D analysts: where do you check a number like this first?

## 2. The shipyard that does not say its parent (row: GD / N0002423C2305 / P00022 / 2026-05-06 / $1,514,091,399)
Bath Iron Works got $1.51 billion on May 6 for "construction of DDG 51 ship" (contract N0002423C2305, mod P00022).

Search the recipient names for "General Dynamics" and you miss it. Bath Iron Works, Electric Boat and NASSCO carry no parent name in the record at all.

In my pull, General Dynamics shows $8.7B of obligations over 90 days when I include subsidiaries matched through USAspending's parent field. Only $2.8B if I count recipients with "General Dynamics" in their legal name. Same company. A 3x gap, created by a matching choice.

So MUSTER shows both numbers, and the source of every match.

## 3. Two shipyards, one day (row: HII / N0002423C2307 / P00026 / 2026-05-06 / $1,324,960,459)
Also May 6: Huntington Ingalls Incorporated, $1.32 billion, "construction of DDG 51 ship," contract N0002423C2307, mod P00026.

Add the Bath Iron Works line from the same day and the Navy obligated $2.84 billion across two destroyer mods. Two yards. Same day.

Obligation is the Navy committing money. It is not revenue. HII's last 10-K shows $12.5B for fiscal 2025, and that money arrives over years of construction. The gap between those two clocks is the whole reason to read obligations.

## 4. Rockets, and a trap (row: LMT / W31P4Q25F0080 / P00006 / 2026-05-29 / $1,169,654,209)
Lockheed Martin, May 29: $1.17 billion on W31P4Q25F0080 for GMLRS and the low-cost reduced-range practice rocket, "FY25 rate production lot 21 delivery."

Here is the part that cost me an hour. The same award, same day, same modification number shows up as two lines in the transaction feed. One at $0. One at $1.17 billion.

A tape that grabs the first row reports nothing happened.

I now check each row against the live API through a second endpoint before it goes on a page.

That is a rule, not a habit, because the failure is silent: the number on the page looks fine and is the wrong line, and nobody sees it until a reader checks the award page by hand.

## 5. When the description is not the money (row: NOC / SPRPA119FE31N / P00022 / 2026-06-16 / $438,315,691.84)
Northrop Grumman, June 16, Defense Logistics Agency: $438.3 million on SPRPA119FE31N, mod P00022.

The record's own description: "Admin modification to change DCMA name."

Either the text is stale, or the dollars are a funding line the modification carried along without saying so. I can't tell from the public record. I won't guess.

A tape sorted by dollars floats this row to the top, which is why MUSTER prints the description next to the amount. Descriptions are free text typed by contracting officers.

Hints. Not facts.

## 6. Palantir, two mods in 54 days (rows: PLTR / W9128Z26FA001 / P00006 / 2026-05-07 / $102,695,260.27 and P00007 / 2026-06-30 / $91,973,927.85)
Palantir USG, Army task order W9128Z26FA001, "CDAO MSS task order off of contract W519TC25D0039."

May 7: $102.7M. June 30: $92.0M. Together, $194.7M in 54 days on one task order.

For scale, not as a signal: Palantir's fiscal 2025 revenue was $4.48B, so this order is about 4% of a year. Across the 90 days to July 10 my pull shows $339M of DoD contract obligations to Palantir, all matched by the company's own name.

## 7. A small-cap's biggest line (row: AVAV / W58RGZ26F0334 / 0 / 2026-06-03 / $117,306,231.51)
AeroVironment, June 3, Army: $117.3M "in support of TUAS battalion reconnaissance UAV requirement" (W58RGZ26F0334).

Fiscal year ended April 30, 2026: $1.98B in revenue per its 10-K. One action equals 5.9% of that.

For a diversified prime, a single award rounds to nothing. For a company this size it can matter. Different scale, different tape. Here is my bet: a contract tape is more useful for the $1B to $5B names than for Lockheed. That is a hypothesis, not a result, and I wrote the test down before running it.

## 8. The $8M that counts (row: KTOS / W900KK26FA112 / 0 / 2026-06-22 / $8,310,622.60)
Kratos Unmanned Aerial Systems, June 22, Army: $8.3M for "accredited, threat representative unmanned aerial target systems" (W900KK26FA112).

Against $1.35B of fiscal 2025 revenue, that is 0.6%. Small. Still a real line, and the press release won't mention it.

I want a tape that shows the small lines too, with the same source and the same link to the award record as the billion-dollar ones, because the big ones are already in the news and the small ones mostly are not.

## 9. Four words (row: RTX / N0002424C5408 / P00006 / 2026-04-24 / $832,997,255.88)
RTX (Raytheon Company), April 24, Navy: $833.0M on N0002424C5408, mod P00006. The whole description is "GMA (MK25) C-band."

If you didn't know the program, you wouldn't know what you were reading.

Over the 30 days to July 10 my pull shows $4.3B obligated to RTX entities and $4.1B to Lockheed. Same order of magnitude. Different mix. Neither number tells you a quarter's revenue.

## 10. FMS in the record (row: TXT / N0001924C0030 / PZ0001 / 2026-04-15 / $226,462,607.91)
Bell Textron, April 15, Navy: $226.5M for "FMS AH-1Z production aircraft (qty 12)," plus systems engineering and logistics support (N0001924C0030).

FMS means foreign military sales.

The obligation is American. The customer isn't. So foreign demand shows up in the US contract record, and that is one more reason the Navy line and the revenue line move on different clocks, sometimes by years.

Everything I post comes from usaspending.gov and the SEC. That data runs about 90 days behind. I measured it, and every page of the tape shows its as-of date.
