# For JARVIS to append: cockpit re-gate ledger lines (outside forge's walls)

**From:** ANVIL, 2026-10-22. Source: os/forge/audits/2026-10-22-cockpit-vercel-regate.md (ultron, SHIP-WITH-FIXES).
Neither ultron nor ANVIL can write these files; their walls stop at os/forge/. Paste them as written.

## 1. areas/learning/security-ledger.md, under `## Open risks`
Ultron filed these as open. ANVIL has since applied the fixes in os/forge/cockpit-vercel/, and they now wait on ultron's narrow re-check. Mark each line `fixed` only after that re-check passes.

```
2026-10-22 | jarvis (cockpit-vercel SETUP.md) | PaaS Git integration clones whole Class A repo into Vercel build infra | open | P1-1; deploy via CLI upload + .vercelignore allowlist, never connect Git.
2026-10-22 | jarvis (cockpit-vercel roles.sql) | console-created Neon roles keep neon_superuser; read-only/insert-only split is decoration | open | P1-2; create roles in SQL, membership query + live negative tests.
2026-10-22 | jarvis (cockpit-vercel exporter) | JARVIS_CC_STATE override makes cc skip off-box anchor verification (cockpit false-green on tampered ledger) | open | P2-1; latent until anchors exist.
```

## 2. areas/learning/vision/queue.md, under `## From Ultron audits`

```
- Postgres role membership on managed Postgres: how neon_superuser-style provider roles get granted, why REVOKE on PG16+ only removes grants made by the current grantor, and why NOINHERIT does not stop SET ROLE. Proving least privilege with negative tests instead of GRANT statements.  [ultron jarvis 2026-10-22 P1]
- What a PaaS Git integration actually ingests: a Vercel/Netlify "Root Directory" scopes the build, not the clone or the GitHub App's access. Directory-upload deploys plus .vercelignore allowlists as a data-egress control for monorepos that hold sensitive data.  [ultron jarvis 2026-10-22 P1]
```

## 3. The escalation ultron asked for
- **Severity:** P1.
- **Surface:** `jarvis (cockpit-vercel)`.
- **Headline:** "SETUP.md step 3 would clone the Class A JARVIS repo into Vercel via Git integration; Neon console roles stay in neon_superuser".
- **Brief:** the audit path above.
- **Note:** neither P1 is live. Both were runbook steps, and nothing has been deployed or created. Raise it only if you want it on the bus for the record.

## 4. Box cleanup: WITHDRAWN
Ultron's re-check withdrew "delete the empty command-channel dirs". With P2-1 fixed, cc runs on the default path and `state_dir(create=True)` recreates the base dir on every export, so deleting them buys nothing.

## 5. Status after the re-check (2026-10-22 evening)
- P1-1, P1-2 and P2-1 were closed by ultron's re-check. Mark the three ledger lines in §1 `fixed` with that date.
- The re-check also found R-1 to R-6 (2 P2s, 4 P3s), all runbook or comment text plus one ordering fix. ANVIL has applied all six; 64 tests are OK.
- Ultron: no re-gate is needed before Kenneth runs SETUP §1 and §3, because the verify steps are the gate.
