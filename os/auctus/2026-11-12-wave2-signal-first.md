# $10MM+ wave 2: signal-first sourcing (in progress, 2026-11-12)

Kenneth: "yes do that" (run another $10MM+ wave with the strong-signal rule as a ship condition).

## What happened to the 6 reserves
Roy Rock, Bright Power, Benhar, Peak Systems, OZ Moving and Eagle Transfer each got one WebSearch. None cleared the signal gate.
- Bright Power's only item is a 2025-12-19 year-end PR previewing new MEP-design and AI services. Borderline.
- Peak Systems' May 2026 coordinator posting can't be tied to it.

Their DM names and phones were never written to disk (bmw kept them in context), so they would need re-verifying anyway. They do NOT ship.

## The method change
Sourcing first and checking signals after wastes about 95% of the work (9 strong out of 179, and 0 out of 6 here). Wave 2 starts from the signal instead:
1. Search news (NJBIZ, ROI-NJ, re-NJ, MDM, BusinessWire) for dated events at local firms.
2. Size-check each firm against the PPP file, or against public headcount.
3. The person named in the event becomes the DM.

## Candidates (signal verified via WebSearch on 2026-11-12)
| Firm | Where | Signal (date) | DM | Phone | Email | Size |
|---|---|---|---|---|---|---|
| Kuiken Brothers Company | Fair Lawn NJ | Acquired Paramus Building Supply, announced 2026-08-26, Bergenfield joined 2026-10-02 (mdm.com, kuikenbrothers.com) | Doug Kuiken, President | 201-652-1000 (own site) | none (info@ only) | 240 staff, 9 locations |
| Einhorn, Barbarito, Frost, Botwinick, Nunn & Musmanno | Parsippany NJ | Combined with Aronsohn Weiner Salerno & Kaufman (Hackensack), effective 2026-07-01 (NJBIZ) | Gary Botwinick and Matheu Nunn, co-managing partners | 973-627-7300 (own site, einhornlawyers.com; 201-487-4747 = Hackensack) | bios at einhornlawyers.com/attorneys/<name>/ still to read | PPP est. $15M, 64 jobs; 60+ attorneys |
| Everflow Supplies | Carteret NJ | Paceline Equity growth investment + new CEO Andrew Pacifico, 2025-06-04 (BusinessWire) | Andrew Pacifico, CEO | 908-436-1100 (own site) | none | PPP est. $58M, 123 jobs |
| ExtensisHR | Woodbridge NJ | Jen Morrow named President & COO, effective 2026-01-05 (BusinessWire 2026-01-07) | Jen Morrow | 888-473-6398 (published toll-free main line; 732-791-2267 unconfirmed) | none | PEO, well over $10M |
| Vitaquest International | West Caldwell NJ | Martin Gargiule named CFO, effective 2026-10-12 (citybiz) | Martin Gargiule, CFO | 973-575-9200 (2 directories; not on own site) | none | contract manufacturer, well over $10M |

Dropped:
- TreadStone Technologies: Eric Shepardson became CEO on 2026-09-01, but it's likely under $10M and no phone was found.
- Effectual: its COO hire was in 2019.

## Next
1. Read the Botwinick and Nunn bios for printed emails.
2. Write the BMW-schema CSV `JARVIS/wiki/raw/agents/bmw/2026-11-12-njny-10mm-wave2.csv`, putting an email in only if verified.
3. Ingest via `curl http://127.0.0.1:3001/api/lambo/deals`.
4. Draft emails only where an address is verified. The others are call-first.

Paused here on 2026-11-12 for Kenneth's new ask ("more value + an interesting header" on the emails), with the box at 896 MB free.
