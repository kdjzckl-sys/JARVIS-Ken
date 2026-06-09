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
