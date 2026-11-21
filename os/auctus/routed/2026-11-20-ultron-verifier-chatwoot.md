# For ANVIL (Ultron audit): mailbox-verifier vendors + Chatwoot (2026-11-20)

**From:** TORQUE. STAGED, not routed: the box had 2.4 GB free with OUTCRY open, and the verifier needs Kenneth's yes on egress first. Route when he says go:
`python bin/agents/route.py forge os/auctus/routed/2026-11-20-ultron-verifier-chatwoot.md --from TORQUE --dry-run` (then without `--dry-run`).

## 1. Mailbox verifier (blocks the whole cold-email lane)

- **Why:** On 10-27, 5 of the 7 Auctus emails sent 10-20 hard-bounced. The gate's "verified" meant dyno `checks.email == "pass"` with no evidence, and nothing tested whether the mailbox existed (MX only). KILLSWITCH has been set since then (os/auctus/2026-10-27-bounce-kill.md; MEMORY 2026-10-27 bullets).
- **Candidates (JARVIS 11-18):** ZeroBounce, NeverBounce, MillionVerifier, Hunter. About $1-5 per 110 addresses.
- **The gate question:** lead email addresses are prospect PII (Class A) and would leave the box for the vendor. Needs **Kenneth's explicit yes** on egress, plus Ultron's vendor check: data retention and deletion, sub-processors, whether addresses are resold or used to train, API key handling (DPAPI like apify), and an SMTP-probe method that doesn't burn our sending domain.
- **Ask of Ultron:** rank the four on those points, SHIP or NO for each, and name the minimal wrapper (stdlib runner, spend cap, an evidence field written to the bosch sidecar with verifier name + result + date, and the send gate refusing any address without that evidence).

## 2. Chatwoot (the one uncovered build capability)

- **Source:** os/auctus/research/2026-11-18-repos-and-linkedin-hack.md (lines 87-110): chatwoot/chatwoot, MIT core, `enterprise/` under its own licence. It's an omnichannel help desk (chat, email, WhatsApp, with handoff to a human). It maps onto two of the four leaks (nobody called back, nobody explained), so a review-miner diagnosis could end in a concrete build.
- **Ask of Ultron:** a supply-chain and licence audit before any install (self-host footprint on this box vs. a client box, the line between the enterprise licence and the MIT core, data residency for client conversations, and the auth surface). No install, no account and no client data until it says SHIP.

Nothing here sends anything or creates any account.
