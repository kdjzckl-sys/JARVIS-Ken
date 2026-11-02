# Goal: PropSignal bridge-loan radar - the receipted, lender-neutral answer to Relip's Rex (NYC first)
owner: stark
verify: ultron
gate: checklist
require_checklist: true
status: active
review: once

Opened 2026-11-02 by JARVIS on Kenneth's instruction. His words, in order: "we need to beat relip.co", then
"ok so intergrate what is structurally weak into the other builds like wso, propsignal, etc" (the "ok" answered
"Want me to start the PropSignal build on a branch now?").

Spec and measured numbers: `C:\Users\lionelke\Downloads\Prop-Signal-AI\docs\goal-2026-10-28\RELIP-WEDGES.md`.
Decision R1 (direction only): same folder, `DECISIONS.md`, section "Kenneth, 2026-11-02 (beat Relip)".
Starting code (read-only research, aggregate counts, no names printed): `docs/goal-2026-10-28/research/acris_maturity.py`
and `pierce.py` (run from a scratch dir; `acris_maturity.py` writes `targets.json`, document ids only, to the cwd).
Reuse, don't fork: `connectors/acris.py` (SODA helpers, budgets, BBL handling), `connectors/nyc_hpd_registrations.py`,
`signals.py` (`SIGNAL_TIERS`), `compliance/mail_basis.py`, the existing hand-off gate and `rentcast_listing_check`.

## Where to work
- Repo `C:\Users\lionelke\Downloads\Prop-Signal-AI`. Do NOT switch branches in the main checkout (it holds Kenneth's
  hand-off files on `goal/2026-10-28-masterpiece`). Create a worktree `C:\Users\lionelke\Downloads\propsignal-worktree-bridge`
  on a new branch `feat/bridge-radar` from `goal/2026-10-28-masterpiece`. Check `Get-PSDrive C` first: under 3 GB free,
  stop and note it here.
- Commit each verified increment locally on `feat/bridge-radar`. Never push, merge, deploy or send anything.

## Hard rules (Ultron gates these)
- Class A: SoQL queries carry doc types, dates, document ids, BBLs and registration ids only. No owner or person
  name ever goes into a URL, a search or a non-Anthropic service. Reports print counts, never names.
- No paid calls beyond the existing RentCast ledger and its reserve floor. No new accounts, no keys.
- Behind a flag (`PROPSIGNAL_BRIDGE_SIGNAL=1`, default off). `PRODUCTION_DOC_TYPES` is NOT changed: adding `MTGE`
  to production is Kenneth's ratification, not this loop's.
- Never guess a person. No HPD match = "entity only".
- Python on this box: `import pandas` can hang on WMI (see `_run_api.py`); keep the new modules pandas-free.
- RAM: run `py -3 -I C:/Users/lionelke/Downloads/JARVIS/bin/agents/ram-floor.py --check` before any heavy process.

## Checklist
- [ ] **Curated lender classifier** (pure module, tested): bank/GSE, MERS nominee, residential non-bank or public
      agency, private/bridge non-bank entity, individual. Seed the private list from the 11-02 sample (Broadview
      Capital, States Capital, Essencap Funding, Fairbridge Credit, Five Towns Funding, Manhattan Bridge Capital, BPL
      Mortgage, Emigrant Funding) and the exclusions that broke the regex (MERS short forms, United Wholesale, ICE
      Lender, FM Home Loans, HDC). Tests include each exclusion.
- [ ] **Bridge signal behind the flag**: ACRIS `MTGE` from a private/bridge lender to an entity borrower, recorded
      9-24 months before the run day, no `SAT`/`SATI`/`PSAT` on the lot after it -> `"Private Loan Maturing"`, added
      to `SIGNAL_TIERS` with a provisional tier flagged for Kenneth. Receipts on the row: document_id, CRFN, lender,
      amount, recorded date, payoff-check timestamp. Offline fixtures; a mutant of each filter clause fails a test.
- [ ] **LLC -> person via HPD** (existing connector): HeadOfficer / IndividualOwner / Officer / JointOwner with first
      and last name -> named owner with the registration id as receipt; otherwise "entity only".
- [ ] **Still-true recheck at hand-off**: the existing hand-off gate refuses a bridge row whose lot gained a
      satisfaction since its `checked_at`, alongside the existing listing and DOS-zone rechecks. Test proves it.
- [ ] **Exclusivity ledger**: key = owner (person when known, else entity) x client x territory, with a window
      (30 days: Kenneth said yes to exclusivity 11-02, decision R2); hand-off refuses a key already handed to
      another client inside it.
- [ ] **Coverage report script**: reproduces the 11-02 funnel (monthly MTGE volume, private share, entity share,
      still open, named via HPD) for any month, counts only; result written to `docs/goal-2026-10-28/BRIDGE-RADAR.md`.
- [ ] **Ultron audit** of the branch (Class A egress, no-name-in-URL, flag default off, gate clauses) - GO before
      any row from it goes to a hand-off.

## Kenneth's hands (the loop builds around these)
1. ~~Hand-audit 30 bridge rows~~ Kenneth handed the audit to JARVIS 11-02 (decision R3). JARVIS runs it on the
   research sample first, then re-runs it on the branch's own rows. Kill condition unchanged: under 90%
   open-confirmed, under 30% named, or the lender says it's the wrong lead.
2. Ratify: the signal's tier and adding `MTGE` to production doc types. (Exclusivity: ratified, 30 days.)
3. Tell TORQUE what a lead for the commercial-lender prospect must contain (one of the 5 `[K: ...]` facts).
