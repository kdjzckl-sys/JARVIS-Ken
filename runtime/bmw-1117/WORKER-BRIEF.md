# bmw 2026-11-17 — appraisal-firm lead verification (worker brief)

You are one worker in a bmw (Auctus lead-gen) run. Do only your piece, inside `runtime/bmw-1117/`.

## The pitch these leads get sold
Mercedes brief `JARVIS/wiki/raw/agents/mercedes/2026-11-17-re-appraisal-firms.md`, Gap 3 "Appeal Season Desk":
intake + auto-quote + inspection booking + engagement-letter chase + follow-up for PRIVATE appraisal work
(property-tax grievance / tax certiorari, estate/probate, matrimonial/divorce, PMI removal), timed to the
Nassau ARC window 2027-01-04 to 2027-03-01 and NYC Tax Commission Q1 season. Expansion: "Revision Desk"
(AMC revision/stip responses). Buyer = owner / president / chief appraiser / managing partner at an
independent firm with 2+ appraisers.

## Target shape
Independent real-estate appraisal firm, 2+ credentialed appraisers, NJ/NY (CT if assigned). NOT: AMCs,
national CRE/valuation brands, banks, Farm Credit, government assessors, brokerages where appraisal is a side line.

## Verification gate — every row must clear ALL of these or be CUT (report the cut + reason)
1. DM is a real named human in the title family: Owner, President, Principal, Founder, Managing Partner,
   Managing Director, Chief Appraiser, Partner. Seniority confirmed (not a trainee/assistant).
2. DM corroborated by >=2 independent sources where possible (firm site + state license roster / ASC registry /
   LinkedIn / association directory). The NY DOS roster licensee list you were given counts as one source.
   Single-source -> say `single-source` in notes.
3. Phone: firm main line published on the firm's own site/Google listing = `main-line`. A number tied to the
   DM personally on a primary source (firm bio, ASC registry individual record, state roster) that differs
   from the main line = `verified`. NEVER guess or construct a number. No phone -> cut.
4. Email: only an address you actually saw published = `verified`; firm generic (info@) = note as generic.
   Pattern inference only if you saw >=2 employee addresses on the same pattern = `pattern-matched`.
   Otherwise blank. Never invent.
5. Fit: 2+ appraisers confirmed, independent, in shape.
6. Liveness: site or listing active in 2025-2026 (copyright year, recent post, recent reviews, active license).
   Dead/merged -> cut.
7. Signal: a DATED, cited buying signal, or explicitly `name-only (no signal)`. Dated signals that count:
   job posting (trainee/assistant appraiser, office admin, scheduler, client coordinator) with date + URL;
   dated 2025-2026 post/news on tax grievance/appeal season, UAD 3.6, new office, new hire/partner,
   acquisition/succession, award. Undated "we do tax certiorari" on a services page is a FIT indicator,
   not a signal — record it in `private_work`.

Optional phone source: ASC National Registry individual pages look like
`https://www.asc.gov/individual-appraiser-public/<id>` and carry a Telephone field. If a web search
(`site:asc.gov "individual-appraiser-public" <Last name>`) surfaces the DM's record in <=2 tries, use it;
otherwise skip. Don't burn calls on it.

LinkedIn: only the DM's personal `linkedin.com/in/...` profile, identity-matched (same name + same firm). Never a
company page; blank if unsure.

## Output (required)
Write one JSON object per cleared lead, one per line, to `runtime/bmw-1117/out-<your-id>.jsonl` with keys:
company, hq_city, hq_state, county, appraiser_count, headcount_est, decision_maker_name, title, phone,
phone_confidence, email, email_confidence, linkedin_url, website, private_work, signal, signal_date,
signal_source, fit (1-5), signal_score (1-5), reachability (1-5), dm_sources (list of URLs/roster refs), notes

Scoring: fit 5 = 4+ appraisers and markets private work (tax cert/grievance/estate/matrimonial); 4 = 2-3
appraisers with private work, or 4+ lender-only; 3 = 2-3 appraisers lender-only. signal 5 = dated pain-matching
posting/post within 90 days; 4 = dated 2026 signal; 3 = dated 2025 signal; 1 = name-only.
reachability 5 = verified direct + verified email; 4 = verified direct; 3 = main-line + published email;
2 = main-line only.

Write cuts to `runtime/bmw-1117/cuts-<your-id>.jsonl` as {company, reason}.

Final message: count worked / cleared / cut by reason, plus any segment pattern you noticed (e.g. how many firms
publish tax-cert work, how many publish an owner direct line). Under 200 words. Don't restate rows.
