# Parked: JARVIS Voice

The last time I stepped away from this, here's what was in my head. Messy is fine. Nobody reads this but me and JARVIS.

Last parked: 2026-06-09 12:24

(Context: this session was the Odysseus parts-audit follow-through. We decided the 65k-star `pewdiepie-archdaemon/odysseus` repo is a reference/foil, not a foundation — zero lines of its code landed. What came out of it: a hardened email-triage primitive (built, not live), an XSS lint tripwire on jarvis-ui wired to CI, and a latent orb-leak fix. Full audit + spec briefs in `wiki/raw/agents/ultron/2026-06-09-*.md`.)

## What I was about to do

**Flip the email-triage agent (`hermes-mail`) live — the one real open loop.** It's built and proven (`mail_sanitizer.py` + 21 green tests + `.claude/agents/hermes-mail.md`), but deliberately NOT wired, because activation is security-gated. The 7 steps, in order, only when I decide to:

1. Register `hermes-mail` in `jarvis-voice/config.yaml` (+ `config.example.yaml`) — Cerebras or Gemini bucket (RPM headroom), **never Groq** (broken in Hermes). Copy the YAML schema from an existing same-provider profile.
2. Create `hermes-mail/.env` with only its provider key (Hermes expands `${VAR}` from the profile `.env`, not root). **Confirm gitignored before first run** — only secret in the design.
3. Set the dispatch tool allowlist EXACTLY to the 7 Gmail verbs: `search_threads, get_thread, list_labels, label_thread, label_message, create_label, create_draft` — and NOTHING else. This list IS the P1→P0 gate. No Bash, no Write, no send verb, no other MCP.
4. Create vault tree `wiki/raw/agents/hermes-mail/triage/` (+ optional `…/drafts/`). Add to `wiki/index.md` if ingest needs it.
5. Wire the sanitizer into the dispatch path — every thread field routed through `fence_untrusted_email(...)`, pass `.user_message` as a user-role message. (Call-site wiring touches the live dispatch path — not built yet.)
6. Verify with ONE real thread via `@dispatch hermes-mail` before any cron. Confirm it labels/summarizes and any draft lands in Gmail Drafts in-thread, UNSENT.
7. Only after clean manual verify: optionally add a `hermes-mail` cron for unattended cadence.

## What's worrying me

- **An untracked `jarvis-voice/jarvis_voice/semantic_index.py` (366 lines) appeared this session — not mine, not pushed.** A "semantic index" means embeddings, which directly contradicts the standing `project_recall_intent_keyword_only` stance (keyword-only, no embeddings yet). Something/someone started an embeddings recall layer. It's untracked so it didn't reach origin, but the auto-commit hook will likely sweep it next turn. **Decide deliberately whether that's a direction I'm taking before it gets committed silently — it's an architecture shift, not a chore.**
- **The auto-commit hook is pushing, not just committing locally.** Verified today: every session file except the CI workflow was already on origin before I ran a manual push. The `project_autocommit_stop_hook` memory says "locally" — that's wrong now. Risk: work reaches GitHub before I've reviewed/labeled it. Fix the memory; decide if I want push-on-every-turn.
- **The triage human-in-the-loop gate is load-bearing.** Drafts-only contains injection blast radius to "a bad draft I might send if I'm not paying attention." If I rubber-stamp drafts, the protection degrades. That's the honest limit, and why autosend is gated hard.

## What I almost forgot

- The injection bug this whole triage design prevents is real and documented: Odysseus appended untrusted email/attachment text straight into the LLM **system role** (`system_prompt += att_text`) — their own `THREAT_MODEL.md:61` calls it a bug, and their reply path shipped it anyway. My `mail_sanitizer.py` makes it unrepresentable at the type level (`FencedEmail.role` hardcoded `"user"`, `init=False`).
- `rtk pytest` reports "No tests collected" on this pytest version — a parsing quirk, NOT a real failure. Use raw `python -m pytest jarvis-voice/tests/test_mail_sanitizer.py` (21 pass, ~4.7s).
- `mail_sanitizer.py` imports `email_channel.py`'s `_strip_quotes` + `_decode` (string helpers) — do NOT duplicate them, and do NOT bolt triage onto `email_channel.py` (that's the TRUSTED inbound-command doorway; triage reads UNTRUSTED mail — opposite trust model).
- One spec deviation already made in code: `email_channel._decode_payload` takes a MIME `Message`, not a string, so it wasn't reusable — wrote a string-level `_decode_transport` that gates hard against mangling prose. Intentional.

## Threads I'm tracking

- **The Gmail-MCP dependency is fragile.** Triage rides the claude.ai Gmail connector, which only works while the daemon stays logged into my claude.ai account on THIS box. Move to a VPS and it dies. Durable fix = a dedicated Hermes Google OAuth profile (Path 2) — named, not designed.
- **If a triage draft ever gets rendered in jarvis-ui, route it through the Odysseus PART-2 HTML sanitizer first.** That vendoring is an open next-pass item (gated behind the `react/no-danger` tripwire — see jarvis-ui notes below).
- **Carried from last park, still open:** AEC `libspeexdsp-1.dll` activation; voice-converse-over-text is still a no-op; the `voice_commands.py` contraction/apostrophe sweep; notifier drift-watch additions; a jarvis-voice intent-classifier fixture suite (still zero tests outside the new sanitizer ones).

## Notes

- **jarvis-ui side is DONE and pushed — treat as closed:**
  - ESLint stood up on `jarvis-ui/apps/web` (npm-workspaces monorepo; scoped to the only React workspace). Flat config, `eslint .` (NOT deprecated `next lint`), `react/no-danger: "error"` as the tripwire. Verified firing + silent.
  - Baseline greened: fixed the `CalendarCard.tsx:18` apostrophe, removed a dead disable directive, and FIXED (not silenced) a real ref-in-cleanup leak in `AgentOrb.tsx` (captured `positionsRef.current` into a local so register/cleanup hit the same map).
  - CI: `.github/workflows/jarvis-ui-lint.yml` at repo root — Node 20, `npm ci`, `npm run lint -w apps/web`, path-scoped to `jarvis-ui/**`. Pushed. Should fire on next push/PR if Actions is enabled on `kdjzckl-sys/JARVIS-Ken`.
  - Open jarvis-ui item: no CI for typecheck or jarvis-voice pytest yet — lint-only by scope. Broader workflow held off deliberately.
- Briefs to re-read on resume (don't re-derive): `wiki/raw/agents/ultron/2026-06-09-odysseus-parts-audit.md` and `…-email-triage-hermes-agent-spec.md`.
