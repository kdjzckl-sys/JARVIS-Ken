# hermes-mail triage logs

Operational triage output from the **hermes-mail** email-triage agent. One file
per day (`YYYY-MM-DD.md`), one table row per processed Gmail thread (urgency,
tags, one-line summary, draft?). Written by
`jarvis_voice.mail_triage_dispatch._write_triage_log` after a `claude -p` run.

This is RAW operational state, not ingested knowledge:
- It is NOT listed in `JARVIS/wiki/index.md` (that catalogs ingested `pages/`).
- It never feeds the knowledge graph; it's a review surface for Kenneth.

Security context (read before changing anything here):
- hermes-mail reads UNTRUSTED inbound mail. Every sender field is fenced through
  `jarvis_voice.mail_sanitizer.fence_untrusted_email` (user-role only) so the
  Odysseus PART-4 system-role injection bug is unrepresentable.
- The agent is drafts-only, gated to exactly 7 Gmail verbs (no send). See
  `.claude/agents/hermes-mail.md` and `mail_triage_dispatch.GMAIL_ALLOWLIST`.
- A drafted reply lands in Gmail Drafts UNSENT; Kenneth reviews before sending.
  The human gate is load-bearing.

Briefs of record: `wiki/raw/agents/ultron/2026-06-09-odysseus-parts-audit.md`
and `...-email-triage-hermes-agent-spec.md`.
