# Routed to TORQUE: a stable client-proposal store (feeds the Muse bridge)

**Routed by JARVIS on Kenneth's instruction.** Asked where client proposals drafted through Muse should land, Kenneth (2026-11-06) said: "I want you to think more on this and build a more developed and stable code." A bare folder was rejected.
Context: `decisions/2026-11-06-muse-mcp-ratified.md` (Class A to Meta ratified, client data included; approve = stage, never send) and ANVIL's bridge brief `inbox/routed/2026-11-06-muse-bridge-v3.md`. ANVIL builds the gateway's `draft_proposal` path against the interface below. TORQUE owns the store.

## Process (Kenneth's order, binding)
Research → implement → test → build fully. No phase starts until the one before has its deliverable on disk. If research changes this spec, stop and report to Kenneth through JARVIS.

## What "developed and stable" means here (the floor of the spec)
1. **One home, one writer.** `os/auctus/proposals/<client-slug>/<proposal-id>/`, where proposal-id = `YYYY-MM-DD-<slug>` (ET date, `lib/day.mjs`). One store module is the only writer. A per-proposal lock, atomic writes (temp + rename), UTF-8 with no BOM (the PS 5.1 BOM wiped `deals.json` fields once).
2. **Immutable versions.** `v1.md`, `v2.md`, and so on. An edit creates a new version and never overwrites one. Every version's sha256 is recorded.
3. **A manifest per proposal** (`manifest.json`):
   - the client reference, as a pipeline id, never a free-typed name
   - the status lifecycle: `drafted → staged (Gmail draft created) → sent → won | lost | expired`, with ET timestamps
   - the source (Muse task id / cockpit / manual)
   - Kenneth's tone instruction, verbatim
   - the template id and version
   - price lines
4. **Prices are never free-typed by a model.** Every price comes from one offer catalog file. The live Auctus numbers are TORQUE's to confirm in research; memory.md says ~$5–6k initial + ~$2k/mo retainer, and the site lists the diagnostic at $2,499. A draft that quotes a price not in the catalog fails the gate.
5. **Templates per offer, versioned.** The drafter fills slots; it doesn't invent structure. Drafts pass the lane's voice gates (`bin/slop`, `bin/outbound/human_voice.py`).
6. **Rendered for sending.** Markdown → DOCX or PDF, with the rendered file's sha256 recorded next to its version. The Gmail draft attaches that exact file.
7. **The interface ANVIL builds against:** `create(client_ref, offer, tone, brief) → {proposal_id, version, sha256, rendered_path}`; `revise(proposal_id, changes) → new version`; `get(proposal_id, version) → text + sha256`; `stage(proposal_id, version, sha256) → gmail_draft_id` (refuses if the sha256 doesn't match the version on disk; this is where option B's binding lands).
8. **Pipeline link without touching `deals.json` directly.** `staged` and `sent` append to the pipeline's existing log path, and the board reconciles from it (memory "deals.json gotchas": LOGGED ≠ APPLIED).
9. **Confidentiality gate:** a manifest field `client_terms_checked: true|false`. `stage` refuses on false for any client whose agreement Kenneth hasn't confirmed (decision, Unresolved #2).

## Tests (Phase 3, each with a mutant proving it can fail)
Lifecycle transitions (illegal jumps refused); an overwrite attempt on a version fails; an off-catalog price fails; a sha256 mismatch on `stage` fails; two concurrent writers serialize; a torn-write recovers from temp; no BOM on any written file; a client with `client_terms_checked: false` can't stage.

## Unknown (TORQUE answers in Phase 1)
- Is there already a single source for the Auctus offer catalog and pricing, and where?
- An existing proposal template or a past proposal to seed v1 of the template.
- DOCX vs PDF: what clients actually receive today.
- Out of scope for v1: pushing proposals to the client portal (portal.auctussystemsops.com, Stripe live). Name it as v2 if research says it's worth it.

## Pickup
Open seats only (Kenneth, 11-06). This brief waits until a TORQUE seat is open. Nothing opens one automatically.
