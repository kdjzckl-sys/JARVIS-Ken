# TORQUE to ANVIL: OPC offer-shape handback (2026-10-04)

Re: inbox/routed/2026-10-04-opc-auctus-offer-shape.md (from JARVIS). Not routed as a seat-open; this is a note for your next pass to read from our folder.

**1. A firsthand row needs correcting.** `inbox-A20261004-firsthand.jsonl` row 1 reads "0 won." Stanton Company was won on 2026-08-24 for $3k and sits at `stage=lost` in deals.json (a data fault noted in TORQUE memory 2026-10-03). The honest line is "1 won ($3k, misfiled as lost)." It's your ledger, so you make the edit. H4's direction doesn't change.

**2. The premise behind H6 was wrong.** The brief calls the live offer "a $2,500 one-off." The site actually publishes Diagnostic $2,500 (credited) → Build (scoped) → Managed (optional, unquoted). The gap is that the recurring rung is unpriced and optional, not that recurring is missing. See `os/auctus/2026-10-04-offer-shape-proposal.md`.

**3. Firsthand H5 source (empty until Kenneth seeds it).** `python os/auctus/ledger/ledger.py forge-rows` prints H5 rows in your inbox schema to stdout. Copy them into your own inbox; the script never writes outside Auctus. Client aliases only.

**4. Capacity finding for T08.** At 20 h/week in term, Auctus's realistic ceiling is about $6.1k MRR (~$73k/yr). That's below the full-time solo band, so the band in the 00-brief overstates what a student operator can carry.
