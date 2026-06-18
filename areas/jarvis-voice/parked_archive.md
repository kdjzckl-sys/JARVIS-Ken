# Parked archive: JARVIS Voice

Older parked.md snapshots, newest appended at the bottom.

---

## Archived 2026-06-09 12:24

# Parked: JARVIS Voice

The last time I stepped away from this, here's what was in my head. Messy is fine. Nobody reads this but me and JARVIS.

Last parked: 2026-05-23 (work done 2026-05-22)

## What I was about to do

Three concrete activations are pending — none of them require more code, all of them require ~5–30 min of manual setup:

1. **AEC (highest leverage for the voice path).** Drop `libspeexdsp-1.dll` into `jarvis-voice/vendor/`, flip `aec.enabled: true` in `config.yaml`, restart daemon. Confirm the startup log shows `AEC online — frame=320 samples (20ms)...`. Path:
   ```powershell
   git clone https://github.com/microsoft/vcpkg && cd vcpkg
   .\bootstrap-vcpkg.bat
   .\vcpkg install speexdsp:x64-windows
   copy installed\x64-windows\bin\libspeexdsp-1.dll <repo>\jarvis-voice\vendor\
   ```

2. **Telegram (mobile reach).** @BotFather → /newbot → token. @userinfobot → chat ID. Add `TELEGRAM_BOT_TOKEN=...` to `jarvis-voice/.env`, set `telegram.enabled: true` + `allowed_chat_ids: [<id>]` in `config.yaml`. Restart daemon.

3. **Notifier (outbound nudges).** Set `notifier.enabled: true` in `config.yaml`. Defaults are sane (9am cron, 10am contract cutoff, 14-day stale park, 10-item inbox). Requires Telegram for `channels: ["telegram"]` to do anything visible.

After those land, restart the daemon and verify with `python -m jarvis_voice.main --once` from `jarvis-voice/`.

## What's worrying me

- **`vendor/libspeexdsp-1.dll` is the joker.** If vcpkg's prebuilt DLL has runtime issues against Python 3.14 ctypes, the AEC won't work and I'll need to either rebuild from source (MSVC + cmake) or fall back to the pure-numpy NLMS option I rejected earlier. The DLL load path is verified end-to-end (logs "libspeexdsp not found" cleanly when absent), so the test cycle is fast.
- **Voice converse over text is still a no-op.** Telegram and `/jarvis` refuse `decide`/`coach` with a "voice-only for now" message. If I want decide-via-Telegram, it needs orchestrator changes — converse session needs a channel field and per-message turn semantics. Out of scope for the current rework but flagged.
- **The Obsidian Git Plugin auto-commit is still on.** It bundled my Phase 4 work into a "Commits" message before I could label it; I had to amend + force-push. Same risk for any future jarvis-voice work — beat the timer or accept the bad message.

## What I almost forgot

- The `vendor/README.md` already documents the full Windows DLL acquisition path (vcpkg / MSYS2). Don't re-derive it.
- The `--handle` CLI is wired as `/jarvis` skill in `.claude/commands/jarvis.md`. The skill body has the right cwd now (`cd jarvis-voice && ...`); was wrong on first try, fixed in commit `ec41b87`.
- `runtime/jarvis.pid` is stale from my CLI smoke tests. No live daemon running. Safe to delete or ignore.
- Smoke test pollution was caught and cleaned: `areas/alt-ego/parked.md` had "revisit the wake word later" injected, now removed.

## Threads I'm tracking

- **Whisper transcription quality for typed-input parity.** Voice produces "what's today" with a curly apostrophe; my apostrophe-loose matcher (commit `ec41b87`) handles that and the typed "whats today" case. But other contractions (i'm, let's, can't) probably leak the same way through other phrase matchers in `voice_commands.py`. Worth a sweep when I have time — search for `'` in the phrase lists.
- **The notifier checks are minimal.** Four checks today. The drift-watch signals in `CLAUDE.md §5` (top-3 misses, intent/output divergence, non-negotiable violations) would all make good additions to `notifier.py` — they're vault-readable.
- **CI for jarvis-voice.** Zero tests, all verification was manual smoke tests this round. The orchestrator's intent classifier in particular would benefit from a small fixture suite — input phrase → expected action — so future matcher changes don't silently regress.

## Notes

- Architecture primitive added: `Orchestrator.handle(utterance, *, channel="voice"|"text", text_responder=...)`. All three doorways (voice, Telegram, CLI `--handle`) use the same orchestrator. This is the unification work from Phase 3.
- The three modules added are intentionally small and independent: `vad_capture.py`, `text_channel.py`, `notifier.py`, `aec.py`. Each can be ripped out without breaking the others — the channel/AEC parameters are all Optional.
- I created this area (`areas/jarvis-voice/`) fresh — there was no existing home for voice-daemon work. `jarvis-ui` is the cockpit web UI, separate concern.

## Archived 2026-06-18 15:44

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
