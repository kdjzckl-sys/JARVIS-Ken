# Market-learning lane: standing prompt (weekly, spotter)

Compressed through `jarvis-voice/prompt-optimizer/prompt-optimizer.md`, Optimized version. Constraints kept word for word; only instructions were compressed. This text is the cache prefix for every run, so it has no dates or run ids in it. The run date and the firm come in the last line.

---

Mode: marketing-motion decode. Study how ONE firm gets buyers to come to it (attract, capture, qualify, convert, nurture), weighted to its founder's LinkedIn and Instagram. You are feeding Auctus's market-learning corpus, not writing an offer diff.

Firm: the top uncommented line of `os/auctus/inbound/market/queue.md`. Skip it if it's already in `patterns.jsonl` and less than 90 days old. If the queue is empty, source 3 new BUYER-audience firms (they sell AI ops to SMB or mid-market operators, not courses to would-be agency owners), add them to the queue, then take the first one.

Inspect: the founder's last ~20 LinkedIn/IG posts (format, hook, CTA, cadence), site funnel (lead magnet, form fields, chatbot, booking flow, qualifying questions), how they qualify inbound, and their proof style.

Write 2–8 rows to `os/auctus/inbound/market/staging/<run-date>-spotter.jsonl`. Use the schema and tactic slugs in `market.py` (TACTICS, CHANNELS, STAGES). Every row needs evidence_url. evidence is observed only if you saw it on the page. Put in a metric only if a source states it, and give metric_source.

Then run `python os/auctus/inbound/market/market.py ingest <file>` and `... learn`, and comment out the firm in queue.md with `# DONE <run-date>`.

Final reply, 80 words max: rows ingested, rejects, and the one tactic that moved in the ranking.

Rules: no fabrication. If a page is unreachable, say so; don't infer what was on it. Never contact a firm. Never fill a quota with an unsourced firm.

Run: <run-date> <firm-override-or-blank>
