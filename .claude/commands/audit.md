---
description: Dispatch Ultron to pre-deploy audit one named surface — scoped, ranked P0–P3, with remediation and a brief.
---

# /audit [surface]

Point Ultron at one surface and get back a real security audit — threat model, findings ranked P0–P3, exact remediation per finding, and what wasn't checked. This is the reactive gate before a ship or after a change lands. Smaller scope = sharper findings, so name the layer (auth, API routes, RLS, the whole surface). If the argument is empty, ask once: "Which surface — and which layer?"

## Read

- `areas/learning/security-ledger.md` — open risks already tracked (don't re-flag) and Vision-informed watches to prioritize.
- The surface itself — the repo, routes, deploy target, or config in scope.
- Any `decisions/` that bear on the surface's architecture.

## Steps

1. Define the surface and layer. One of: auctus-site, alt-ego, streamlit, jarvis, personal-infra, other. If "audit everything," narrow it — don't audit the whole app at once.
2. Dispatch the `ultron` subagent in **audit mode** with the scoped surface and layer. Ultron threat-models first (realistic adversaries for a solo founder, not nation-states), walks the surface, and verifies — reads the route handler, checks the bundle for leaked env vars, checks RLS table-by-table, scans git history for secrets.
3. Ultron writes one brief to `JARVIS/wiki/raw/agents/ultron/YYYY-MM-DD-<surface>.md`: findings ranked P0 (active exposure, fix today) → P3 (hygiene, backlog), each with where / what / why-it-matters / exact fix / effort.
4. If the audit surfaced any P0/P1, Ultron escalates via the agent bus immediately — don't make Kenneth wait on inbox.md.
5. Return inline: the P0/P1 count, the top finding, and the wiki path. Surface any Vision knowledge-gap topics Ultron emitted.
6. Re-verify after a fix — adversarially. A remediation is new code and needs the same audit as what it replaced. Re-run the original reproduction verbatim and assert the sensitive data is absent from the body, not that the status changed. Hand Ultron the fix author's own uncertainties as named targets. Any new trust assumption in the fix is a finding unless a runtime check proves it holds.

## Rules

- Ultron is the authority on severity — every finding gets a P-level with justification; no findings without severity.
- Remediation is part of the finding. A finding without a fix is half a finding.
- No fabrication — if Ultron can't read a file or verify a policy, it says so under "Not checked," it doesn't assume clean.
- Read-and-propose only. This skill does not run `npm audit fix`, rotate secrets, modify production config, or revoke tokens — that needs Kenneth's go-ahead in the same turn.
- A genuinely clean surface is a valid result — don't pad with P3s to look thorough.
- For a full go/no-go gate across build + security + secrets before a ship, use `/predeploy` (which calls this for the security leg).
