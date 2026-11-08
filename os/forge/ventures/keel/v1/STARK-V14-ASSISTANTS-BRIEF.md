# stark brief: Keel v1.4, real assistants in the real app (ANVIL, 2026-11-07)

Kenneth, 2026-11-07: "I want to actually use instead of creating scenarios". The prototype work stops here (`prototype/voice/RESEARCH-PASS-BRIEF.md` is superseded). Everything below goes into the real app in `v1/`, on his own Gmail and Calendar.

Spec: `os/forge/ventures/keel/PRODUCT.md`. Read §2 (the three assistants), §3 (the autonomy model) and §4 (permissions) first. Evidence: `os/forge/ventures/keel/research/use-cases/`. The UX reference is the voice prototype `prototype/voice/index.html`, the setup, charter and roster screens. Copy its interaction patterns, not its scripted data.

## Hard limits (unchanged from v1.3, binding)

- **No new Google scopes.** Use `gmail.readonly` and `calendar.readonly` only. No `gmail.send/compose/modify`, no calendar write. Keel still cannot send: Approve stays the hand-off to the mail app. The promotion ladder (PRODUCT.md §3) is NOT in v1.4. It needs `gmail.send` and its own ultron gate.
- **Class A.** Anthropic only, with pinned full model ids, the ones v1 already pins: `claude-haiku-5-5` for triage, `claude-sonnet-5-5` for drafts and charters. Keep the $25/mo budget guard counting every new call.
- **Server-side locked lines.** The locked Never lines are added on the server, never by the model, and they can't be edited or deleted through the API. Their text is in PRODUCT.md §3, as today's literal lines. Show "Nothing goes out until you approve it" (no promotion yet).
- **Mail stays untrusted.** It goes through `lib/sanitize` as it does now. The charter is the user's own config. Pass it as data, never as system-role instructions mixed with mail.
- Write only inside `os/forge/ventures/keel/v1/`.
  - Add the migration file (009+). **Do not apply it to Neon.** Applying it is a deploy step for Kenneth/JARVIS.
- No npm install. No git writes. No network calls to Neon, Vercel, Google or GitHub. Preflight plus the shared lock for heavy steps, in chunks of 8 minutes or less.

## Build, in phases (one BUILDLOG entry per phase, all green before the next)

### v1.4a: assistants and charters

- **Schema.** Tables `keel.assistants` (user-owned: name, job, kind, created_at) and `keel.charter_lines` (assistant, section, text, source, locked, edited, created_at), under the same RLS and `keel_user` pattern as the existing tables. Add tests that user A can never read or change user B's assistants.
- **Setup screen.** "Tell Keel what this assistant is for." It has one text box with the honest line "On a phone, tap your keyboard's mic to talk." Keel never receives audio. It also has the two sample chips from the prototype.
- **`POST /api/assistants`.** Claude (sonnet, pinned) turns the founder's words into charter lines through a strict JSON schema. The sections are name, job, watches, does on its own, drafts for you, never, how it sounds and when it interrupts, and remembers. Validate the output server-side and reject anything outside the schema. Any line that would reach another person is forced into Drafts. Money, signing, deleting, labelling and archiving are forced into Never with the note "Keel can't do this one". Labels and archiving get the note "Keel keeps its own tags inside Keel".
- **Charter page.** Edit any line as text. "Change something" takes a sentence and Claude proposes a diff, shown as before/after with Undo. The roster lets the user add assistants (cap 5 per user) and switch between them.
- **The worker uses the charters.** Each pass gives triage and drafting the matching assistant's charter as data. Every queue card says which assistant made it and quotes the charter line that put it there ("Why it's here"). A user with no assistants gets today's v1.3 behaviour, unchanged.

### v1.4b: Pipeline memory (PRODUCT.md §2, rank 1)

- `keel.leads`, built inside Keel from threads the Pipeline assistant classes as leads. It stores contact, the last touch, any promise made ("I'll send pricing Friday"), stage and days quiet. Nothing is written to Gmail.
- A quiet-lead flag at the charter's threshold (default 7 days) produces a follow-up draft card that cites the lead's history. Remember lines (e.g. "no follow-up before Jan 6") suppress the flag.
- Forget on a memory line deletes it from Keel's store.

### v1.4c: Meeting Brief (rank 2=)

- For calendar events in the next 24 h with an outside attendee, build a one-page brief: who they are, the last thread, open asks and promises. It is a queue card of kind "Brief" with no send action. Afterwards there's an optional recap draft.

(Investors, rank 2=, needs a Stripe read connector and is v1.5. It isn't in this pass.)

## Done means (each phase)

- tsc 0.
- vitest all green. Report the count; it was 342.
- next build green.
- `scripts/mutation-check.mjs --baseline` on temp copies, with new mutants for:
  - the RLS scoping;
  - the server-side locked lines;
  - the force-to-Drafts and force-to-Never rules;
  - schema validation;
  - the budget guard on the new calls.
- Bundle scan clean.
- The phone matrix (`e2e/phone-matrix.mjs`) re-run on the new screens.
- A BUILDLOG entry with the numbers and what you couldn't verify.

Then hand back to ANVIL for ultron's gate. Don't call it secure.
