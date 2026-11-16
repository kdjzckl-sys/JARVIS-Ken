# bosch -- memory

Owned by TORQUE (auctus). Written by bosch only, under the close ritual in its agent file (.claude/agents/bosch.md, AGENT-HOME block). One dated fact per bullet. Superseded bullets are rewritten in place; dead ones move to MEMORY-archive.md, never deleted.

## Live

- 2026-11-15: 29-lead PE/RIA batch (os/auctus/2026-11-15-pe-vc-niches) not in deals.json; keyed sidecar by slug(company); record_email.py refuses unknown ids so wrote via scratch script. Result: 5 verified emails/29 (Dewees, Conzo, Peltz, Van Dusen, Wang); RIA team pages rarely publish DM email; 'verified' from WebFetch summaries must be re-read raw (curl + html.unescape/unquote decode).
- 2026-11-15: Crawlee lane (bin/enrich/crawlee/README.md) is in the toolkit: order profile_hunt.py -> harvest.mjs+match.py -> only then search. Find the domain from Form ADV Item 1.I (pdftotext on reports.adviserinfo.sec.gov/reports/ADV/<CRD>/PDF/<CRD>.pdf); the CSV's "website" in notes can be a social URL. Pass 2 on 11 no-domain PE/RIA leads: 2 verified (Fusion j.blau@ via mailto, Threadline Justin@ via Cloudflare-decoded Email link in CEO card); the rest show role inboxes only. Harvest "emails" can be form placeholders (you@yours.com, test@test.com). Cloudflare-challenged sites (marideawealth.com) can't be read at all; Maridea downgraded to pattern-matched.
