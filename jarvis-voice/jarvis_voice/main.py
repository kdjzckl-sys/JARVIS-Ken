"""Entry point. Voice-only — wake word triggers every flow.

Default operation (hotkeys.enabled == False, the new default):
  Wake word ("Hey Jarvis") → post-wake capture → orchestrator. Voice-out
  intents (morning brief, resume, decide, coach, stop) are recognized in
  the orchestrator's voice-out path before its existing classifier runs.
  Decide and coach enter a dialogue loop — mic stays open between JARVIS
  turns, no further wake words needed inside the session.

Legacy hotkey path (hotkeys.enabled == True):
  Kept as an opt-in escape hatch. Quick/directed capture via ctrl+alt+j/k.
  Off by default; everything routes through voice instead.
"""
from __future__ import annotations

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
from .config import AgentEntry, Config, load_config
from .indicator import Pill
from .listener import WakeWordListener
from .notifier import Notifier, NotifierSettings
from .orchestrator import Orchestrator, OrchestratorConfig as _OrchCfg, ShellSettings as _ShellSettings
from .recorder import Recorder
from .router import route
from .scheduler import AgentScheduler
from .speaker import Speaker
from .status_bus import get_bus
from .subagent_client import AgentConfig as _AgentCfg, SubagentClient
from .text_channel import build_from_env as _build_telegram
from .slack_channel import build_from_env as _build_slack
from .sms_channel import build_from_env as _build_sms
from .email_channel import build_from_env as _build_email
from .transcriber import Transcriber, make_transcriber
from .vad_capture import VadCapture
from .vault import VaultWriteError, append, list_area_slugs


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
# Hotkey → record → transcribe → route → append
# ─────────────────────────────────────────────────────────────────────────


class CaptureDaemon:
    def __init__(
        self,
        cfg: Config,
        transcriber: Transcriber,
        pill: Pill,
        on_capture_started: Optional[threading.Event] = None,
    ) -> None:
        self.cfg = cfg
        self.transcriber = transcriber
        self.pill = pill
        self.recorder = Recorder(
            sample_rate=cfg.audio.sample_rate,
            device=cfg.audio.device,
            max_seconds=cfg.audio.max_seconds,
            amp_callback=_throttled_amp_callback("mic"),
        )
        self._lock = threading.Lock()
        self._active_mode: Optional[str] = None

    def start(self, mode: str) -> None:
        with self._lock:
            if self.recorder.is_recording:
                return
            self._active_mode = mode
            try:
                self.recorder.start()
            except Exception:
                log.exception("Failed to start recording.")
                self._active_mode = None
                return
            self.pill.show("● recording")

    def stop_and_route(self) -> None:
        with self._lock:
            if not self.recorder.is_recording:
                return
            mode = self._active_mode or "quick"
            self._active_mode = None
            audio = self.recorder.stop()
        self.pill.show("… transcribing")
        try:
            text = self.transcriber.transcribe(audio, self.cfg.audio.sample_rate)
        except Exception:
            log.exception("Transcription failed.")
            text = ""
        if not text.strip():
            log.info("Empty transcription, skipping write.")
            self.pill.show("(no speech)")
            threading.Timer(1.0, self.pill.hide).start()
            return
        result = route(
            text, mode=mode, area_slugs=list_area_slugs(self.cfg.vault_path)
        )
        try:
            written = append(self.cfg.vault_path, result.relative_path, result.entry)
            log.info("%s — wrote %s", result.note, written)
            self.pill.show(result.note)
            threading.Timer(2.0, self.pill.hide).start()
        except VaultWriteError as e:
            log.error("Write failed: %s", e)
            self.pill.show("write failed (see log)")
            threading.Timer(3.0, self.pill.hide).start()


# ─────────────────────────────────────────────────────────────────────────
# Hotkey listener
# ─────────────────────────────────────────────────────────────────────────


def make_hotkey_listener(cfg: Config, capture: CaptureDaemon):
    from pynput import keyboard  # lazy: only loaded if hotkeys are enabled
    quick_set = set(keyboard.HotKey.parse(cfg.hotkeys.quick_capture))
    directed_set = set(keyboard.HotKey.parse(cfg.hotkeys.directed_capture))
    currently_down: set = set()
    active_mode: dict[str, Optional[str]] = {"mode": None}
    lock = threading.Lock()

    listener = None  # type: Optional["keyboard.Listener"]  # noqa: F821

    def canonical(k):
        if k is None or listener is None:
            return k
        try:
            return listener.canonical(k)
        except Exception:
            return k

    def matches(combo: set) -> bool:
        return combo.issubset(currently_down)

    def on_press(key):
        c = canonical(key)
        if c is None:
            return
        with lock:
            currently_down.add(c)
            if active_mode["mode"] is None:
                if matches(quick_set):
                    active_mode["mode"] = "quick"
                    threading.Thread(
                        target=capture.start, args=("quick",), daemon=True
                    ).start()
                elif matches(directed_set):
                    active_mode["mode"] = "directed"
                    threading.Thread(
                        target=capture.start, args=("directed",), daemon=True
                    ).start()

    def on_release(key):
        c = canonical(key)
        if c is None:
            return
        with lock:
            currently_down.discard(c)
            if active_mode["mode"] is not None and not (
                matches(quick_set) or matches(directed_set)
            ):
                active_mode["mode"] = None
                threading.Thread(
                    target=capture.stop_and_route, daemon=True
                ).start()

    listener = keyboard.Listener(on_press=on_press, on_release=on_release)
    return listener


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
    ]
    if cfg.hotkeys.enabled:
        items.append(
            pystray.MenuItem(
                f"Quick: {cfg.hotkeys.quick_capture}", action=None, enabled=False
            )
        )
        items.append(
            pystray.MenuItem(
                f"Directed: {cfg.hotkeys.directed_capture}",
                action=None,
                enabled=False,
            )
        )
    items.extend(
        [
            pystray.MenuItem(f"Vault: {cfg.vault_path}", action=None, enabled=False),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem("Test briefing", lambda *_: briefing.speak_test()),
            pystray.MenuItem("Quit", lambda *_: on_quit()),
        ]
    )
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
    daemon up and use Telegram instead.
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


def main() -> int:
    ap = argparse.ArgumentParser(
        description="jarvis-voice: wake-word → briefing, hotkey → capture"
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

    # Transcriber is needed for hotkey capture, post-wake capture, OR the
    # converse loop. With voice-only as the default, agents == orchestrator
    # wiring is the trigger.
    need_transcriber = cfg.hotkeys.enabled or bool(cfg.agents)
    transcriber: Optional[Transcriber] = None
    if need_transcriber:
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

        agent_scheduler = AgentScheduler(subagent_client, cfg.agents)

    briefing_daemon = BriefingDaemon(
        cfg, speaker, pill,
        transcriber=transcriber if orchestrator else None,
        orchestrator=orchestrator,
    )

    # Mobile text channel — off-desk reach. Only spawned if explicitly
    # enabled in config AND the bot token env var is set.
    telegram_channel = None
    if cfg.telegram.enabled and orchestrator is not None:
        telegram_channel = _build_telegram(
            cfg.telegram.token_env,
            cfg.telegram.allowed_chat_ids,
            orchestrator,
            poll_timeout_s=cfg.telegram.poll_timeout_s,
        )

    # Slack text channel — primary off-desk doorway (replaces Telegram).
    # Socket Mode: outbound WebSocket, no tunnel. Only spawned if enabled AND
    # both Slack tokens are present in env.
    slack_channel = None
    if cfg.slack.enabled and orchestrator is not None:
        slack_channel = _build_slack(
            cfg.slack.bot_token_env,
            cfg.slack.app_token_env,
            cfg.slack.allowed_user_ids,
            orchestrator,
        )

    # SMS text channel — for a phone that can't run Telegram. Only spawned if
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

    # Outbound notifier — proactive nudges on a cron. Channels are wired
    # only if their target is live (Telegram present, speaker always is).
    notifier: Optional[Notifier] = None
    if cfg.notifier.enabled:
        notifier = Notifier(
            vault_path=cfg.vault_path,
            settings=NotifierSettings(
                enabled=cfg.notifier.enabled,
                cron=cfg.notifier.cron,
                channels=list(cfg.notifier.channels),
                stale_park_days=cfg.notifier.stale_park_days,
                inbox_threshold=cfg.notifier.inbox_threshold,
                contract_required_by_hour=cfg.notifier.contract_required_by_hour,
            ),
            send_telegram=telegram_channel.broadcast if telegram_channel is not None else None,
            send_slack=slack_channel.broadcast if slack_channel is not None else None,
            send_sms=sms_channel.broadcast if sms_channel is not None else None,
            send_email=email_channel.broadcast if email_channel is not None else None,
            send_voice=speaker.say,
        )

    capture_daemon: Optional[CaptureDaemon] = None
    hotkey_listener = None  # pynput.keyboard.Listener when enabled
    if cfg.hotkeys.enabled and transcriber is not None:
        capture_daemon = CaptureDaemon(cfg, transcriber, pill)
        hotkey_listener = make_hotkey_listener(cfg, capture_daemon)

    if args.once:
        log.info("--once mode: speaking a single briefing then exiting.")
        text = build_briefing(cfg.vault_path, cfg.briefing)
        log.info("Script: %s", text)
        speaker.say(text)
        speaker.shutdown()
        pill.shutdown()
        return 0

    briefing_daemon.start()
    if hotkey_listener is not None:
        hotkey_listener.start()
        log.info(
            "Hotkeys: quick=%s  directed=%s",
            cfg.hotkeys.quick_capture,
            cfg.hotkeys.directed_capture,
        )
    else:
        log.info("Hotkeys disabled — voice-only mode.")
    if agent_scheduler is not None:
        scheduled = agent_scheduler.start()
        if scheduled:
            log.info("Scheduled refreshes: %s", [(s.codename, s.cron) for s in scheduled])
    if telegram_channel is not None:
        telegram_channel.start()
    if slack_channel is not None:
        slack_channel.start()
    if sms_channel is not None:
        sms_channel.start()
    if email_channel is not None:
        email_channel.start()
    if notifier is not None:
        notifier.start()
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
        if hotkey_listener is not None and hotkey_listener.is_alive():
            hotkey_listener.stop()
        if agent_scheduler is not None:
            agent_scheduler.stop()
        if telegram_channel is not None:
            telegram_channel.stop()
        if slack_channel is not None:
            slack_channel.stop()
        if sms_channel is not None:
            sms_channel.stop()
        if email_channel is not None:
            email_channel.stop()
        if notifier is not None:
            notifier.stop()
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
