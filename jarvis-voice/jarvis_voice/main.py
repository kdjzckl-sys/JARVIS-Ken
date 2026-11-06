"""Entry point. Voice-only — wake word triggers every flow.

Wake word ("Hey Jarvis") → post-wake capture → orchestrator. Voice-out
intents (morning brief, resume, decide, coach, stop) are recognized in
the orchestrator's voice-out path before its existing classifier runs.
Decide and coach enter a dialogue loop — mic stays open between JARVIS
turns, no further wake words needed inside the session.
"""
from __future__ import annotations

# Must run before numpy / scipy / ctranslate2 are imported anywhere. Measured 2026-11-06 (ANVIL,
# os/forge/research/2026-11-06-jarvis-voice-memory.md): OpenBLAS commits ~32 MB per thread (x14 CPUs, for
# numpy AND scipy) and ctranslate2's MKL backend ~0.9 GB to load Whisper base.en, so the daemon reserved a fixed
# ~2.1 GB within 3 minutes of start. That was the "leak". With these set, the same clip went 2,110 -> 296 MB, with
# an identical transcript and decode time within noise. setdefault: an explicit env value still wins.
import os as _os

for _k, _v in (("OPENBLAS_NUM_THREADS", "1"), ("CT2_USE_MKL", "0"), ("OMP_NUM_THREADS", "4")):
    _os.environ.setdefault(_k, _v)

import argparse
import logging
import logging.handlers
import os
import sys
import threading
from pathlib import Path
from typing import Optional

import pystray
from PIL import Image, ImageDraw

import time as _time
from typing import Callable as _Callable

from .aec import build_if_enabled as _build_aec
from .briefing import build_briefing
from .config import Config, load_config
from .indicator import Pill
from .listener import WakeWordListener
from .orchestrator import Orchestrator, OrchestratorConfig as _OrchCfg, ShellSettings as _ShellSettings
from .scheduler import AgentScheduler
from .speaker import Speaker
from .status_bus import get_bus
from .subagent_client import AgentConfig as _AgentCfg, SubagentClient
from .sms_channel import build_from_env as _build_sms
from .teams_channel import build_from_env as _build_teams
from .email_channel import build_from_env as _build_email
from .http_channel import build_from_config as _build_http
from .agent_bus import AgentBusWatcher
from .transcriber import Transcriber, make_transcriber
from .vad_capture import VadCapture


log = logging.getLogger("jarvis_voice")


def _throttled_amp_callback(channel: str, min_interval_s: float = 0.066) -> _Callable[[float], None]:
    """Return a callable that writes status_bus.set_amp(channel, v) at most
    every ~15Hz. Hot-path safe: sounddevice callbacks fire at the audio block
    rate (~10–100 Hz depending on sample/block size); we cap writes so the
    JSON flush + SSE pipeline don't get hammered.

    The 0.0 value always writes immediately so the orb settles back to idle
    visually the moment audio stops.
    """
    bus = get_bus()
    last = [0.0]
    def cb(v: float) -> None:
        now = _time.monotonic()
        if v == 0.0 or (now - last[0]) >= min_interval_s:
            last[0] = now
            try:
                bus.set_amp(channel, v)
            except Exception:
                # never let a status-bus failure kill the audio path
                pass
    return cb


# ─────────────────────────────────────────────────────────────────────────
# Wake word → briefing
# ─────────────────────────────────────────────────────────────────────────


class BriefingDaemon:
    def __init__(
        self,
        cfg: Config,
        speaker: Speaker,
        pill: Pill,
        *,
        transcriber: Optional[Transcriber] = None,
        orchestrator: Optional[Orchestrator] = None,
    ) -> None:
        self.cfg = cfg
        self.speaker = speaker
        self.pill = pill
        self.transcriber = transcriber
        self.orchestrator = orchestrator
        mic_amp = _throttled_amp_callback("mic")
        # Post-wake follow-up — VAD-driven so short commands end fast and long
        # ones don't get truncated by a fixed sleep window.
        self._wake_vad = (
            VadCapture(
                sample_rate=cfg.audio.sample_rate,
                device=cfg.audio.device,
                max_seconds=max(4.0, float(cfg.on_wake.capture_seconds)),
                end_silence_ms=cfg.on_wake.end_silence_ms,
                min_speech_ms=cfg.on_wake.min_speech_ms,
                amp_callback=mic_amp,
            )
            if transcriber is not None and orchestrator is not None
            else None
        )
        # Converse turn — longer hard cap; the same VAD logic ends each turn
        # the moment the user pauses long enough.
        self._turn_vad = (
            VadCapture(
                sample_rate=cfg.audio.sample_rate,
                device=cfg.audio.device,
                max_seconds=max(10.0, float(cfg.converse.turn_capture_seconds)),
                end_silence_ms=cfg.converse.silence_ms,
                min_speech_ms=cfg.converse.min_speech_ms,
                amp_callback=mic_amp,
            )
            if transcriber is not None and orchestrator is not None
            else None
        )
        self._busy = threading.Lock()
        self._bus = get_bus()
        self.listener = WakeWordListener(
            audio_cfg=cfg.audio,
            wake_cfg=cfg.wake_word,
            on_wake=self._on_wake,
        )

    def _on_wake(self) -> None:
        threading.Thread(target=self._run, daemon=True).start()

    def _capture_followup(self) -> str:
        """Record post-wake audio, transcribe. Returns '' if empty/failed.

        VAD-driven: ends as soon as the user stops talking. Short commands
        return in ~1s instead of waiting for a fixed window to elapse.
        """
        if self._wake_vad is None or self.transcriber is None:
            return ""
        try:
            audio = self._wake_vad.capture()
        except Exception:
            log.exception("Post-wake capture failed.")
            return ""
        if audio.size == 0:
            return ""
        try:
            text = self.transcriber.transcribe(audio, self.cfg.audio.sample_rate)
        except Exception:
            log.exception("Post-wake transcription failed.")
            return ""
        return (text or "").strip()

    def _capture_turn(self) -> str:
        """Capture a converse-mode turn. Same VAD logic, longer hard cap."""
        if self._turn_vad is None or self.transcriber is None:
            return ""
        try:
            audio = self._turn_vad.capture()
        except Exception:
            log.exception("Turn capture failed.")
            return ""
        if audio.size == 0:
            # No speech detected within the hard cap → caller treats this
            # as silence and closes the session cleanly.
            return ""
        try:
            text = self.transcriber.transcribe(audio, self.cfg.audio.sample_rate)
        except Exception:
            log.exception("Turn transcription failed.")
            return ""
        return (text or "").strip()

    def _run_converse_loop(self) -> None:
        """Stay in capture mode while the orchestrator is in converse.

        No additional wake words needed inside a session. Each loop iteration
        listens for one user turn, hands it to the orchestrator, which either
        speaks the next question (loop continues) or wraps up the session.
        """
        orch = self.orchestrator
        if orch is None:
            return
        while orch.in_converse:
            self.pill.show("● listening")
            turn = self._capture_turn()
            if not turn:
                # Silence → end the session cleanly so we don't loop forever.
                log.info("converse: silence, ending session.")
                try:
                    orch.end_converse(reason="silence")
                except Exception:
                    log.exception("Failed to end converse on silence.")
                break
            log.info("converse <- %r", turn[:120])
            self.pill.show("● thinking")
            try:
                orch.handle(turn)
            except Exception:
                log.exception("Converse turn handler failed.")
                try:
                    orch.end_converse(reason="error")
                except Exception:
                    pass
                break

    def _run(self) -> None:
        if not self._busy.acquire(blocking=False):
            log.info("Already speaking — ignoring wake.")
            return
        try:
            self.listener.pause()
            self.pill.show("● online")
            self._bus.update(main="listening", last_wake=_now_iso())

            if self.cfg.on_wake.open_url:
                from .actions import open_url
                try:
                    open_url(self.cfg.on_wake.open_url, self.cfg.on_wake.browser)
                except Exception:
                    log.exception("on_wake open_url failed")

            # Surface the already-open orb window (no new tab) so JARVIS's face
            # comes to the front when called. Fire-and-forget; never blocks wake.
            if self.cfg.on_wake.focus_window_title:
                from .actions import focus_window
                try:
                    focus_window(self.cfg.on_wake.focus_window_title)
                except Exception:
                    log.exception("on_wake focus_window failed")

            # Post-wake capture → orchestrator path (only when fully wired).
            if self.orchestrator is not None and self.transcriber is not None:
                self.pill.show("● listening")
                follow_up = self._capture_followup()
                if follow_up:
                    log.info("post-wake: %r", follow_up[:120])
                    self.pill.show("● thinking")
                    try:
                        self.orchestrator.handle(follow_up)
                        self._run_converse_loop()
                    except Exception:
                        log.exception("Orchestrator failed.")
                        self.speaker.say("I tripped on that one, sir.")
                    self.pill.show("standing by")
                    threading.Timer(2.5, self.pill.hide).start()
                    return
                # No speech → fall through to briefing.

            if not self.cfg.on_wake.speak:
                self.pill.show("standing by")
                threading.Timer(2.5, self.pill.hide).start()
                return

            try:
                text = build_briefing(self.cfg.vault_path, self.cfg.briefing)
            except Exception:
                log.exception("Briefing generation failed.")
                text = (
                    f"{self.cfg.briefing.greeting} I had trouble reading the "
                    "vault. Standing by."
                )
            self.pill.show("● speaking")
            self.speaker.say_with_barge_in(text)
            self.pill.show("standing by")
            threading.Timer(2.5, self.pill.hide).start()
        finally:
            self.listener.resume()
            self._busy.release()
            self._bus.update(main="idle")

    def speak_test(self) -> None:
        self._on_wake()

    def start(self) -> None:
        self.listener.start()

    def stop(self) -> None:
        self.listener.stop()


def _now_iso() -> str:
    import datetime as _dt
    return _dt.datetime.now().isoformat(timespec="seconds")


# ─────────────────────────────────────────────────────────────────────────
# Tray
# ─────────────────────────────────────────────────────────────────────────


def _make_tray_icon(cfg: Config, briefing: BriefingDaemon, on_quit) -> pystray.Icon:
    img = Image.new("RGB", (64, 64), color="#02060b")
    d = ImageDraw.Draw(img)
    d.ellipse((12, 12, 52, 52), outline="#74e6fb", width=3)
    d.ellipse((26, 26, 38, 38), fill="#74e6fb")

    items = [
        pystray.MenuItem(
            f"Wake: say \"{cfg.wake_word.model.replace('_', ' ').title()}\"",
            action=None,
            enabled=False,
        ),
        pystray.MenuItem(f"Vault: {cfg.vault_path}", action=None, enabled=False),
        pystray.Menu.SEPARATOR,
        pystray.MenuItem("Test briefing", lambda *_: briefing.speak_test()),
        pystray.MenuItem("Quit", lambda *_: on_quit()),
    ]
    return pystray.Icon("jarvis-voice", img, "jarvis-voice", pystray.Menu(*items))


# ─────────────────────────────────────────────────────────────────────────
# Entry
# ─────────────────────────────────────────────────────────────────────────


_RUNTIME_DIR = Path(__file__).resolve().parents[1] / "runtime"


class _NullSpeaker:
    """Stub Speaker for the CLI handle path.

    The Orchestrator constructor takes a Speaker; for text-only invocations
    we never want it to spin up Piper or SAPI. Duck-typed against Speaker —
    every method that channel="text" might still reach is a no-op.
    """

    def say(self, text: str, on_done=None, voice=None) -> None:  # noqa: ANN001
        return None

    def say_with_barge_in(self, text: str, *, on_barge_in=None) -> str:  # noqa: ANN001
        return "done"

    def interrupt(self) -> None:
        return None

    @property
    def is_speaking(self) -> bool:
        return False

    def shutdown(self) -> None:
        return None


def _run_handle_once(utterance: str, cfg: Config) -> int:
    """CLI mode — route one utterance through the orchestrator and print result.

    No audio stack, no daemons. Text channel only. The orchestrator does its
    work (vault writes, agent dispatch kickoff) and prints a JSON result.
    Dispatched agents complete asynchronously after this process exits —
    callers that need the agent's full reply should keep the long-running
    daemon up.
    """
    import json as _json
    import sys as _sys
    repo_root = Path(__file__).resolve().parents[2]

    if not cfg.agents:
        # No agents = no orchestrator at all in this codebase. Surface clearly.
        _sys.stderr.write(
            "No agents configured. --handle requires at least one agent "
            "in config.yaml so the orchestrator can be built.\n"
        )
        return 2

    agent_cfgs = {
        code: _AgentCfg(
            codename=code,
            provider=e.provider,
            model=e.model,
            api_key_env=e.api_key_env,
            base_url=e.base_url,
            multimodal=e.multimodal,
        )
        for code, e in cfg.agents.items()
    }
    subagent_client = SubagentClient(repo_root, agent_cfgs)
    orchestrator = Orchestrator(
        repo_root=repo_root,
        vault_path=cfg.vault_path,
        cfg=_OrchCfg(
            intent_mode=cfg.orchestrator.intent_mode,
            intent_model=cfg.orchestrator.intent_model,
            intent_api_key_env=cfg.orchestrator.intent_api_key_env,
            intent_base_url=cfg.orchestrator.intent_base_url,
            confirm_destructive=cfg.orchestrator.confirm_destructive,
            intent_fallbacks=cfg.orchestrator.intent_fallbacks,
        ),
        shell_cfg=_ShellSettings(
            enabled=cfg.shell.enabled,
            allowlist=list(cfg.shell.allowlist),
            confirm_before_run=cfg.shell.confirm_before_run,
            timeout_s=cfg.shell.timeout_s,
        ),
        briefing_cfg=cfg.briefing,
        converse_cfg=cfg.converse,
        subagent_client=subagent_client,
        speaker=_NullSpeaker(),
    )

    # Async dispatch completions land on stderr so callers piping stdout
    # to a JSON consumer don't see the readback corrupt their stream.
    def _stderr_responder(text: str) -> None:
        _sys.stderr.write(text + "\n")
        _sys.stderr.flush()

    result = orchestrator.handle(
        utterance, channel="text", text_responder=_stderr_responder,
    )
    payload = {
        "action": result.action,
        "spoken": result.spoken,
        "detail": result.detail,
    }
    _sys.stdout.write(_json.dumps(payload, default=str) + "\n")
    _sys.stdout.flush()
    return 0


def _configure_logging(hidden: bool) -> None:
    handlers: list[logging.Handler] = []
    _RUNTIME_DIR.mkdir(parents=True, exist_ok=True)
    file_handler = logging.handlers.RotatingFileHandler(
        _RUNTIME_DIR / "jarvis.log",
        maxBytes=2_000_000,
        backupCount=3,
        encoding="utf-8",
    )
    handlers.append(file_handler)
    if not hidden:
        handlers.append(logging.StreamHandler())
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s %(message)s",
        handlers=handlers,
        force=True,
    )


def _write_pid_file() -> Path:
    _RUNTIME_DIR.mkdir(parents=True, exist_ok=True)
    pid_path = _RUNTIME_DIR / "jarvis.pid"
    pid_path.write_text(str(os.getpid()), encoding="utf-8")
    return pid_path


_TEAMS_SECRET_VARS = (
    "JARVIS_TEAMS_APP_ID", "JARVIS_TEAMS_APP_PASSWORD",
    "JARVIS_TEAMS_ACCEPT_REFUSED_TENANT", "JARVIS_TEAMS_TOTP_SEED",
)


def _pop_teams_secrets(cfg) -> list:
    """Remove the Teams secrets from os.environ unless the Teams channel is
    enabled (it pops them itself when it builds). Returns the names removed."""
    teams_cfg = getattr(cfg, "teams", None)
    if getattr(teams_cfg, "enabled", False):
        return []
    names = set(_TEAMS_SECRET_VARS)
    for attr in ("app_id_env", "app_password_env"):
        name = getattr(teams_cfg, attr, None)
        if isinstance(name, str) and name:
            names.add(name)
    removed = []
    for name in sorted(names):
        if os.environ.pop(name, None) is not None:
            removed.append(name)
    return removed


def main() -> int:
    ap = argparse.ArgumentParser(
        description="jarvis-voice: wake-word → orchestrator → voice-out"
    )
    ap.add_argument(
        "--config",
        type=Path,
        default=Path("config.yaml"),
        help="Path to config.yaml (default: ./config.yaml)",
    )
    ap.add_argument(
        "--once",
        action="store_true",
        help="Run a single briefing now and exit.",
    )
    ap.add_argument(
        "--hidden",
        action="store_true",
        help="Background mode: log to runtime/jarvis.log only, no console output. "
             "Used by the Windows scheduled-task auto-start.",
    )
    ap.add_argument(
        "--handle",
        metavar="UTTERANCE",
        default=None,
        help="Route one utterance through the orchestrator and exit. "
             "Text channel (no audio). Prints JSON result to stdout. "
             "Use this to call JARVIS from the shell or from Claude Code.",
    )
    args = ap.parse_args()

    _configure_logging(hidden=args.hidden)
    pid_path = _write_pid_file()
    log.info("jarvis-voice starting (pid=%d, hidden=%s)", os.getpid(), args.hidden)

    # Load .env so per-agent API keys land in os.environ before we build clients.
    try:
        from dotenv import load_dotenv
        env_path = Path(__file__).resolve().parents[1] / ".env"
        if env_path.exists():
            load_dotenv(env_path, override=False)
            log.info("Loaded env from %s", env_path)
    except ImportError:
        log.info("python-dotenv not installed; relying on system env vars.")

    cfg = load_config(args.config)
    # Teams secrets never stay in os.environ unless the Teams channel consumes them.
    _pop_teams_secrets(cfg)
    if not cfg.vault_path.is_dir():
        log.warning(
            "vault_path does not exist yet: %s. Writes and reads will be sparse.",
            cfg.vault_path,
        )

    # CLI handle path — short-circuits all audio/daemon setup. Loads only
    # the orchestrator + subagent client, runs one text-channel utterance,
    # prints JSON, exits. The intended caller is Claude Code (or any shell).
    if args.handle is not None:
        return _run_handle_once(args.handle, cfg)

    # AEC: speexdsp via ctypes. Disabled if config off OR the DLL isn't
    # findable. Build_if_enabled handles both — returns None for graceful
    # degradation (existing RMS-threshold barge-in stays in charge).
    aec = _build_aec(
        enabled=cfg.aec.enabled,
        mic_sample_rate=cfg.audio.sample_rate,
        frame_ms=cfg.aec.frame_ms,
        filter_ms=cfg.aec.filter_ms,
        ref_buffer_ms=cfg.aec.ref_buffer_ms,
        dll_path=cfg.aec.dll_path or None,
    )

    speaker = Speaker(
        cfg.tts,
        converse_cfg=cfg.converse,
        audio_device=cfg.audio.device,
        tts_amp_callback=_throttled_amp_callback("tts"),
        aec=aec,
    )
    pill = Pill()

    # Repo root sits one level above jarvis-voice/.
    repo_root = Path(__file__).resolve().parents[2]

    # Transcriber is needed for post-wake capture and the converse loop.
    # With voice-only as the only path, agents == orchestrator wiring is the
    # sole trigger.
    transcriber: Optional[Transcriber] = None
    if cfg.agents:
        log.info(
            "Loading whisper backend: %s / %s",
            cfg.whisper.backend,
            cfg.whisper.model,
        )
        transcriber = make_transcriber(cfg.whisper)

    # Subagent client — built only if at least one agent is wired in config.
    subagent_client: Optional[SubagentClient] = None
    orchestrator: Optional[Orchestrator] = None
    agent_scheduler: Optional[AgentScheduler] = None
    if cfg.agents:
        agent_cfgs = {
            code: _AgentCfg(
                codename=code,
                provider=e.provider,
                model=e.model,
                api_key_env=e.api_key_env,
                base_url=e.base_url,
                multimodal=e.multimodal,
            )
            for code, e in cfg.agents.items()
        }
        subagent_client = SubagentClient(repo_root, agent_cfgs)
        orchestrator = Orchestrator(
            repo_root=repo_root,
            vault_path=cfg.vault_path,
            cfg=_OrchCfg(
                intent_mode=cfg.orchestrator.intent_mode,
                intent_model=cfg.orchestrator.intent_model,
                intent_api_key_env=cfg.orchestrator.intent_api_key_env,
                intent_base_url=cfg.orchestrator.intent_base_url,
                confirm_destructive=cfg.orchestrator.confirm_destructive,
                intent_fallbacks=cfg.orchestrator.intent_fallbacks,
            ),
            shell_cfg=_ShellSettings(
                enabled=cfg.shell.enabled,
                allowlist=list(cfg.shell.allowlist),
                confirm_before_run=cfg.shell.confirm_before_run,
                timeout_s=cfg.shell.timeout_s,
            ),
            briefing_cfg=cfg.briefing,
            converse_cfg=cfg.converse,
            subagent_client=subagent_client,
            speaker=speaker,
        )
        log.info("Orchestrator wired with agents: %s", sorted(cfg.agents.keys()))

        agent_scheduler = AgentScheduler(subagent_client, cfg.agents, repo_root=repo_root)

    briefing_daemon = BriefingDaemon(
        cfg, speaker, pill,
        transcriber=transcriber if orchestrator else None,
        orchestrator=orchestrator,
    )

    # SMS text channel — native Messages, zero app install. Only spawned if
    # enabled AND the Twilio creds are present in env. Inbound is a webhook, so
    # it also needs a public tunnel pointed at <host:port> and public_url set.
    sms_channel = None
    if cfg.sms.enabled and orchestrator is not None:
        sms_channel = _build_sms(
            cfg.sms.account_sid_env,
            cfg.sms.auth_token_env,
            cfg.sms.from_number,
            cfg.sms.allowed_numbers,
            cfg.sms.public_url,
            orchestrator,
            host=cfg.sms.host,
            port=cfg.sms.port,
        )

    # Email text channel — zero-cost, no inbound exposure. IMAP poll + SMTP.
    # Only spawned if enabled AND the app-password env var is set.
    email_channel = None
    if cfg.email.enabled and orchestrator is not None:
        email_channel = _build_email(
            cfg.email.address,
            cfg.email.password_env,
            cfg.email.allowed_senders,
            orchestrator,
            imap_host=cfg.email.imap_host,
            imap_port=cfg.email.imap_port,
            smtp_host=cfg.email.smtp_host,
            smtp_port=cfg.email.smtp_port,
            require_verified_sender=cfg.email.require_verified_sender,
            poll_interval_s=cfg.email.poll_interval_s,
            mailbox=cfg.email.mailbox,
        )

    # HTTP text channel — loopback doorway into the orchestrator for the
    # jarvis-ui cockpit's command box (the two-way "talk to JARVIS" path).
    # Bound to 127.0.0.1; the cockpit reaches it server-side, Tailscale exposes
    # the cockpit (:3001), not this port. Token (if set) is defense-in-depth.
    http_channel = None
    if cfg.http.enabled and orchestrator is not None:
        import os as _os
        http_channel = _build_http(
            enabled=cfg.http.enabled,
            token=(_os.environ.get(cfg.http.token_env) or "").strip(),
            host=cfg.http.host,
            port=cfg.http.port,
            orchestrator=orchestrator,
            allow_insecure_no_token=cfg.http.allow_insecure_no_token,
        )

    # Teams text channel: Bot Framework webhook on a loopback listener. Tailscale
    # Funnel (:8443, one path) is the only thing that reaches it. Only spawned if
    # enabled AND the bot app id + password are in env; the channel itself
    # refuses to start without a tenant, an allowlist, or on a non-loopback host.
    teams_channel = None
    if cfg.teams.enabled and orchestrator is not None:
        teams_channel = _build_teams(
            cfg.teams.app_id_env,
            cfg.teams.app_password_env,
            cfg.teams.tenant_id,
            list(cfg.teams.allowed_aad_object_ids),
            orchestrator,
            service_url_hosts=list(cfg.teams.service_url_hosts),
            host=cfg.teams.host,
            port=cfg.teams.port,
            path=cfg.teams.path,
        )

    if args.once:
        log.info("--once mode: speaking a single briefing then exiting.")
        text = build_briefing(cfg.vault_path, cfg.briefing)
        log.info("Script: %s", text)
        speaker.say(text)
        speaker.shutdown()
        pill.shutdown()
        return 0

    briefing_daemon.start()
    # Refresh the semantic recall index in the background. Incremental — only
    # files changed since last run get re-embedded — so this is seconds when
    # warm and a one-time ~6min on a cold machine. Daemon thread so it never
    # blocks the wake word; recall degrades to keyword-only until it lands.
    def _reindex() -> None:
        try:
            if orchestrator is not None:
                # Build AND warm the orchestrator's OWN retriever instance, so the
                # first `recall` intent pays ~0 model-load (vs the ~8-12s cold
                # fastembed load that otherwise ambushed the first query). One
                # fastembed instance shared with request-time, not a throwaway.
                stats = orchestrator.prewarm_recall()
                log.info("Semantic index refreshed + recall pre-warmed: %s", stats)
            else:
                from .semantic_index import SemanticIndex
                stats = SemanticIndex(repo_root / "JARVIS").build()
                log.info("Semantic index refreshed: %s", stats)
        except Exception:  # noqa: BLE001 — best-effort; recall still works without it
            log.exception("Semantic index refresh failed; recall stays keyword-only.")

    threading.Thread(target=_reindex, name="semantic-reindex", daemon=True).start()

    # Pre-warm Whisper concurrently with the reindex above so the first post-wake
    # capture doesn't eat the ~12s cold model load. Daemon thread — never blocks
    # the wake word; transcription degrades to "loads on first use" if it fails.
    def _prewarm_whisper() -> None:
        try:
            if transcriber is not None and hasattr(transcriber, "warmup"):
                transcriber.warmup()
                log.info("Whisper transcriber pre-warmed.")
        except Exception:  # noqa: BLE001 — best-effort; loads lazily on first capture
            log.exception("Whisper pre-warm failed; loads lazily on first capture.")

    threading.Thread(target=_prewarm_whisper, name="whisper-prewarm", daemon=True).start()
    if agent_scheduler is not None:
        scheduled = agent_scheduler.start()
        if scheduled:
            log.info("Scheduled refreshes: %s", [(s.codename, s.cron) for s in scheduled])

    # Agent message bus — watches runtime/agent-bus.jsonl and routes cross-agent
    # messages (dispatch, escalate, question/reply). Delivery is inbox.md + the
    # live dashboard (no external channel).
    agent_bus_watcher = AgentBusWatcher(
        repo_root=repo_root,
        subagent_client=subagent_client,
    )
    agent_bus_watcher.start()

    if sms_channel is not None:
        sms_channel.start()
    if email_channel is not None:
        email_channel.start()
    if http_channel is not None:
        http_channel.start()
    if teams_channel is not None:
        teams_channel.start()
    log.info(
        "All daemons running. Say '%s' to wake. Voice commands: morning brief, "
        "resume <area>, decide <topic>, coach me, stop.",
        cfg.wake_word.model.replace("_", " ").title(),
    )

    # Launch action: open the orb (or any URL) ONCE, now, when JARVIS starts —
    # not on every wake. One tab per launch.
    if cfg.on_launch.open_url:
        from .actions import open_url as _open_url
        try:
            _open_url(cfg.on_launch.open_url, cfg.on_launch.browser)
            log.info("Launch: opened %s in %s", cfg.on_launch.open_url, cfg.on_launch.browser)
        except Exception:
            log.exception("Launch open_url failed")

    icon: Optional[pystray.Icon] = None

    def quit_app():
        log.info("Shutting down.")
        briefing_daemon.stop()
        agent_bus_watcher.stop()
        if agent_scheduler is not None:
            agent_scheduler.stop()
        if sms_channel is not None:
            sms_channel.stop()
        if email_channel is not None:
            email_channel.stop()
        if http_channel is not None:
            http_channel.stop()
        if teams_channel is not None:
            teams_channel.stop()
        speaker.shutdown()
        if aec is not None:
            aec.close()
        pill.shutdown()
        try:
            pid_path.unlink(missing_ok=True)
        except OSError:
            pass
        if icon is not None:
            icon.stop()

    icon = _make_tray_icon(cfg, briefing_daemon, quit_app)
    pill.attach(icon)
    try:
        icon.run()
    except KeyboardInterrupt:
        quit_app()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
