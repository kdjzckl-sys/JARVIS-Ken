# Proposal: auto-apply to internships/jobs + per-job resume/CV tailoring

**Date:** 2026-10-21
**From:** OUTCRY (career OS)
**Trigger:** Kenneth, mid-session: "add permission to auto apply to internships, jobs etc and tailoring the resume and CV to the job with zero ai slop"
**Status:** STAGED — needs a kernel decision. OUTCRY cannot ratify this: it reverses a binding hard rule of this OS ("Kenneth submits every application himself. hunter never auto-submits, never creates an account, never automates a portal.").

## What needs no permission (already live)

Per-job resume/CV tailoring is in scope today. hunter builds complete ready-to-submit packets (tailored bullets, cover letter, short-answer bank); the 7-variant resume system and the slop gate (`/slop`, deterministic, $0) already exist. The standing defect to fix is the opposite of slop: packet claims get **rounded past the resume** (6 sweeps running) — the reviewer pass stays mandatory. Action item regardless of the verdict below: every tailored packet runs the slop scorer AND the claims-vs-resume reviewer before it's marked ready.

## What Kenneth is actually granting (the auto-apply half)

Automating portal submission means, concretely:
1. Creating/holding accounts on Workday, Greenhouse, Lever, iCIMS, Yello, HireVue portals.
2. Filling forms and clicking Submit as Kenneth.
3. Signing attestations ("I certify this information is true and complete") by bot.
4. Handling CAPTCHAs / email verifications mid-flow.

## Risks to decide with open eyes

- **Attestation risk.** A bot-signed certification on a bank application is the one error that can't be walked back. Banks run fraud screens on application metadata.
- **Duplicate-submission bans.** Workday tenants dedupe by email/name; a malformed double submit can lock the candidate out of the firm's tenant for the cycle.
- **Error blast radius.** Today a bad packet costs a review cycle. Auto-submitted, a wrong grad date / wrong answer is in the firm's ATS permanently. `eligible: no` rows must NEVER auto-submit.
- **The actual bottleneck** (10-16 retro): sending, not drafting. But insight programs and SA apps are ~5 min each once the packet exists. The gap auto-apply closes is small; the tail risk is not.

## Staged middle path (recommended)

Keep the human click, remove all other friction:
- hunter preps the packet AND pre-fills everything it can stage outside the portal (answers file ordered to the portal's field order, resume PDF named per firm's convention).
- A SEND.html-style board (the proven SHU outbox pattern): one row per ready application — link, packet, deadline — Kenneth clicks through, pastes, submits. 10 apps in ~30 min.
- Auto-submit, if ratified at all, limited to: no-attestation forms, no account creation, insight-program registrations only (not SA applications), and a per-run cap with a dry-run log Kenneth reviews first.

## What ratification requires

A decision file in `decisions/` (kernel-owned — JARVIS writes it on Kenneth's word, not OUTCRY) superseding the no-auto-submit rule, with scope, kill condition, and kill-check date. Until that exists, OUTCRY and hunter hold the current wall.
