# How Auctus handles a client's data (draft, 2026-11-21)

**Status: a draft for Kenneth.** Kenneth asked "how would that look" about the four promises in the playbooks: NDA, read-only access, Claude only, deletion on request. This is what keeping them looks like, step by step. Nothing here is live until he approves it.

## The four promises, kept

| Promise | What actually happens | What the client sees |
|---|---|---|
| **NDA before any access** | A one-page mutual NDA goes out with the calendar invite for the diagnostic kickoff. No data is requested until it's signed. | A DocuSign or PDF NDA, signed by both sides, before we ask for anything. |
| **Read-only exports, never logins we keep** | We ask for exports: CSVs of call logs, CRM leads, work orders and invoices, or a screen-share where they click. When a live read is needed, they create a read-only user, and we hand it back and they delete it at the end. We never store their passwords. | A short "what to export" list per system, e.g. AppFolio work orders, ServiceTitan calls report, Follow Up Boss leads. |
| **Client data goes only to Anthropic's Claude** | Files sit in one encrypted folder per client on Auctus's machine (BitLocker on). Analysis runs only through Claude under Anthropic's commercial terms, which say customer content isn't used to train models. Never a free or open-model tool, and never a third-party AI. Within JARVIS this is the Class A rule: client data never leaves Anthropic. | One line in the NDA or SOW naming Anthropic as the only AI subprocessor, with a link to its commercial terms. |
| **Deletion on request** | At the end of the engagement, or on request, the folder and any copies are deleted, and the client's read-only users are revoked. A one-paragraph deletion note confirms it with the date and what was deleted. | A signed deletion note. |

## Industry add-ons, only when they apply

- **Healthcare.** A Business Associate Agreement is signed before any protected health information is touched. Without a BAA, only de-identified call and scheduling counts are used.
- **RIAs and broker-dealers.** Service-provider terms covering Reg S-P: incident notice to the firm and safeguarding commitments. The firm's CCO reviews them first.
- **Title agencies.** A vendor agreement that fits the FTC Safeguards Rule (16 CFR 314.4(f)) and ALTA Best Practices Pillar 3 vendor oversight.
- **Law and CPA firms.** Confidentiality terms the firm's counsel signs off. For CPA firms, IRC 7216 consent when tax-return information is involved.

## What Kenneth needs to set up once

1. A mutual NDA template. A standard short form is fine; have it read once by counsel.
2. A one-page data-handling addendum for the SOW: the four promises above in contract words, with Anthropic named as the AI subprocessor.
3. An encrypted client folder on the laptop (BitLocker) and a deletion-note template.
4. A per-system "what to export" sheet for the diagnostic. The playbooks already name the systems.
5. The SOC 2 path: see `2026-11-21-soc2-path.md`. Until there's a report, these four promises plus Anthropic's own SOC 2 report are what answers a vendor questionnaire.

## The line the playbooks use

"Before we touch anything: an NDA, read-only exports, your data processed only with Anthropic's Claude, which doesn't train on it, and deleted when we're done if you ask."
