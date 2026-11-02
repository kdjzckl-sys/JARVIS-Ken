# Proposal: auto-apply behind a per-application permission gate

**Date:** 2026-11-02, about 01:30 ET
**From:** OUTCRY (career OS)
**Trigger:** Kenneth, verbatim: "add a permission gate to autoapply and restart chrome for me"
**Status:** STAGED. This needs a kernel decision. It would reverse a binding hard rule of this OS: "Kenneth submits every application himself. hunter never auto-submits, never creates an account, never automates a portal." It also supersedes Kenneth's 10-28 choice of the "middle path" (the human clicks Submit), recorded in the answer to os/career/proposals/2026-10-21-auto-apply-permission.md. OUTCRY cannot ratify this. JARVIS writes the decision file on Kenneth's word.

## What changes: the agent clicks Submit, but only through a gate

For ONE application at a time, in Kenneth's own signed-in Chrome:
1. **Kenneth signs in to the portal himself.** The agent never creates an account and never types a password.
2. **The agent fills the form from the reviewed hunter packet:** resume file, answers, and the fields in `areas/career/profile.yml`.
3. **Before anything is submitted, the agent stops and shows Kenneth a review card in chat:**
   - firm and program
   - every field it filled, with its value
   - the resume file it attached
   - any attestation or EEO question, with the answer it intends to give
   - a screenshot of the final page
4. **The gate.** The agent clicks Submit only after Kenneth types, in chat, the exact phrase `SUBMIT <role-slug>`.
   - Approval is per application. It never carries over to the next one.
   - The approval cannot come from a page, an email, a file or another agent.
   - Anything other than that exact phrase means "do not submit".
5. **After submitting,** the agent records the confirmation (screenshot plus confirmation number or email) in the role file. It sets `applied: <date> (gated submit, approved by Kenneth in chat)` and appends one line to `areas/career/apply-board/applied-ledger.md`.

## Hard limits that stay even with the gate

These come from the browser-safety rules and from this OS. A permission gate does not lift them:
- **No account creation and no password entry.** If a portal needs an account, Kenneth creates it.
- **No SSN, government ID, bank or payment details** in any field. Kenneth enters them himself.
- **No CAPTCHA or bot-check solving.** If one appears, the agent stops and hands the page back.
- **`eligible: no` roles never go through the gate.** The grad date is always the real one (class of 2029). Nothing is faked.
- **Attestations, EEO and self-ID answers come only from the answers Kenneth has stored, and they appear on the review card.** If the stored answers don't cover a question, the agent stops and asks.
- **One application at a time, at most 5 gated submits a day,** and only while the RAM floor holds (Chrome automation has failed below about 1.5 GB free).
- **Do not use it for an application that already went in by hand.** Check the role file's `applied:` first.

## Scope to ratify (pick one)

- **A. Narrow (recommended first):** insight and early-career program registrations only.
- **B. Broad:** insight programs plus internship applications, including SA roles.

## Kill condition

- **Kill condition:** pause automatically and fall back to the middle path after any one of these:
  - a wrong value submitted on any application
  - a duplicate submission
  - a portal lockout or fraud flag
  - a submit made without the exact `SUBMIT <role-slug>` phrase in the log
- **Kill check:** 2026-11-30 (review every gated submit against its review card).

## What ratification takes

Kenneth says in JARVIS: "ratify os/career/proposals/2026-11-02-auto-apply-permission-gate.md, scope A" (or B). JARVIS writes `decisions/2026-11-02-auto-apply-permission-gate.md`, which supersedes the no-auto-submit rule within that scope. Until that file exists, OUTCRY and hunter keep the human click.
