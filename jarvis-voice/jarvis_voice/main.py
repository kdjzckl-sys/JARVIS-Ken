"""Entry point. Two parallel paths:

  1. Clap path  → wakes JARVIS, who reads the vault and speaks a briefing.
  2. Hotkey path → quick or directed capture: record while held, transcribe
     via local Whisper, route to the right vault file, write append-only.

These run concurrently. The clap path's mic is its own InputStream (continuous,
low-rate amplitude monitoring). The hotkey path opens a separate InputStream
only while the hotkey is physically held. On Windows, sounddevice handles
two streams against the same device fine.

Both paths share TTS (only the clap path actually speaks) and the same
append-only vault writer.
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

from pynput import keyboard
import pystray
from PIL import Image, ImageDraw

from .briefing import build_briefing
from .config import AgentEntry, Config, load_config
from .indicator import Pill
from .listener import WakeWordListener
from .orchestrator import Orchestrator, OrchestratorConfig as _OrchCfg, ShellSettings as _ShellSettings
from .recorder import Recorder
from .router import route
from .scheduler import AgentScheduler
from .status_bus import get_bus
from .subagent_client import AgentConfig as _AgentCfg, SubagentClient
from .transcriber import Transcriber, make_transcriber
from .tts import TTS
from .vault import VaultWriteError, append, list_area_slugs


log = logging.getLogger("jarvis_voice")


# ─────────────────────────────────────────────────────────────────────────
# Wake word → briefing
# ─────────────────────────────────────────────────────────────────────────


class BriefingDaemon:
    def __init__(
        self,
        cfg: Config,
        tts: TTS,
        pill: Pill,
        *,
        transcriber: Optional[Transcriber] = None,
        orchestrator: Optional[Orchestrator] = None,
    ) -> None:
        self.cfg = cfg
        self.tts = tts
        self.pill = pill
        self.transcriber = transcriber
        self.orchestrator = orchestrator
        self._wake_recorder = (
            Recorder(
                sample_rate=cfg.audio.sample_rate,
                device=cfg.audio.device,
                max_seconds=max(2, int(cfg.on_wake.capture_seconds) + 1),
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
        """Record post-wake audio, transcribe. Returns '' if empty/failed."""
        if self._wake_recorder is None or self.transcriber is None:
            return ""
        import time
        try:
            self._wake_recorder.start()
            time.sleep(self.cfg.on_wake.capture_seconds)
            audio = self._wake_recorder.stop()
        except Exception:
            log.exception("Post-wake capture failed.")
            return ""
        try:
            text = self.transcriber.transcribe(audio, self.cfg.audio.sample_rate)
        except Exception:
            log.exception("Post-wake transcription failed.")
            return ""
        return (text or "").strip()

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

            # Post-wake capture → orchestrator path (only when fully wired).
            if self.orchestrator is not None and self.transcriber is not None:
                self.pill.show("● listening")
                follow_up = self._capture_followup()
                if follow_up:
                    log.info("post-wake: %r", follow_up[:120])
                    self.pill.show("● thinking")
                    try:
                        self.orchestrator.handle(follow_up)
                    except Exception:
                        log.exception("Orchestrator failed.")
                        self.tts.say("I tripped on that one, sir.")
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
            self.tts.say(text)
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


def make_hotkey_listener(cfg: Config, capture: CaptureDaemon) -> keyboard.Listener:
    quick_set = set(keyboard.HotKey.parse(cfg.hotkeys.quick_capture))
    directed_set = set(keyboard.HotKey.parse(cfg.hotkeys.directed_capture))
    currently_down: set = set()
    active_mode: dict[str, Optional[str]] = {"mode": None}
    lock = threading.Lock()

    listener: Optional[keyboard.Listener] = None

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

    tts = TTS(cfg.tts)
    pill = Pill()

    # Repo root sits one level above jarvis-voice/.
    repo_root = Path(__file__).resolve().parents[2]

    # Transcriber is needed for either path — hotkey capture OR post-wake capture.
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
            subagent_client=subagent_client,
            on_speak=lambda text: tts.say(text),
        )
        log.info("Orchestrator wired with agents: %s", sorted(cfg.agents.keys()))

        agent_scheduler = AgentScheduler(subagent_client, cfg.agents)

    briefing_daemon = BriefingDaemon(
        cfg, tts, pill,
        transcriber=transcriber if orchestrator else None,
        orchestrator=orchestrator,
    )

    capture_daemon: Optional[CaptureDaemon] = None
    hotkey_listener: Optional[keyboard.Listener] = None
    if cfg.hotkeys.enabled and transcriber is not None:
        capture_daemon = CaptureDaemon(cfg, transcriber, pill)
        hotkey_listener = make_hotkey_listener(cfg, capture_daemon)

    if args.once:
        log.info("--once mode: speaking a single briefing then exiting.")
        text = build_briefing(cfg.vault_path, cfg.briefing)
        log.info("Script: %s", text)
        tts.say(text)
        tts.shutdown()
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
    if agent_scheduler is not None:
        scheduled = agent_scheduler.start()
        if scheduled:
            log.info("Scheduled refreshes: %s", [(s.codename, s.cron) for s in scheduled])
    log.info("All daemons running. Say 'Hey Jarvis', or use hotkeys to capture.")

    icon: Optional[pystray.Icon] = None

    def quit_app():
        log.info("Shutting down.")
        briefing_daemon.stop()
        if hotkey_listener is not None and hotkey_listener.is_alive():
            hotkey_listener.stop()
        if agent_scheduler is not None:
            agent_scheduler.stop()
        tts.shutdown()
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
