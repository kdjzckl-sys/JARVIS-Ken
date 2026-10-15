"""Config loading for FRIDAY.

One YAML file, every key defaulted. Loading never fails on a missing key —
a half-written config still boots, it just boots with the documented default.
"""
from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parent.parent          # jarvis-friday/
REPO = ROOT.parent                                      # JARVIS/


def _get(d: dict, path: str, default: Any) -> Any:
    cur: Any = d
    for part in path.split("."):
        if not isinstance(cur, dict) or part not in cur or cur[part] is None:
            return default
        cur = cur[part]
    return cur


@dataclass
class HudConfig:
    anchor: str = "top-right"
    width: int = 460
    max_height: int = 620
    margin: int = 24
    opacity: float = 0.94
    font_family: str = "Segoe UI"
    font_size: int = 11
    exclude_from_capture: bool = True
    show_when_idle: bool = False


@dataclass
class AudioConfig:
    sample_rate: int = 16000
    mic_device: Any = None
    system_device: Any = None
    system_device_hints: list[str] = field(default_factory=list)
    end_silence_ms: int = 700
    max_chunk_seconds: float = 18.0
    silence_rms: float = 0.006


@dataclass
class WhisperConfig:
    backend: str = "faster-whisper"
    model: str = "base.en"
    device: str = "cpu"
    compute_type: str = "int8"
    language: str = "en"
    vad_filter: bool = False


@dataclass
class BrainConfig:
    cli: str = "claude"
    model: str = "claude-sonnet-5"
    timeout_seconds: int = 90
    context_seconds: int = 420
    context_max_chars: int = 6000
    mcp_config: str = "../.mcp.json"
    allowed_tools: list[str] = field(default_factory=list)
    denied_tools: list[str] = field(default_factory=list)

    def mcp_config_path(self) -> Path | None:
        if not self.mcp_config:
            return None
        p = Path(self.mcp_config)
        if not p.is_absolute():
            p = (ROOT / p).resolve()
        return p if p.exists() else None


@dataclass
class FastConfig:
    """The warm lane: ONE persistent `claude -p` (stream-json in and out) that
    answers fast questions in ~1.5s instead of a 22-67s cold CLI start."""
    warm: bool = True
    warm_model: str = "claude-haiku-5-5"       # a pinned id, never a bare alias
    warm_timeout_seconds: float = 20.0          # per question, boot wait included
    warm_boot_timeout_seconds: float = 45.0     # spawn + first answer
    warm_recycle_after: int = 12                # fresh process every N questions


@dataclass
class AssistConfig:
    auto: bool = False
    min_interval_seconds: int = 45
    cues: list[str] = field(default_factory=list)


@dataclass
class TriggerConfig:
    phrases: list[str] = field(default_factory=list)
    bare_meeting_word: bool = False
    calendar_autoarm: bool = True
    calendar_lead_minutes: int = 2
    calendar_poll_seconds: int = 120


@dataclass
class ControlConfig:
    enabled: bool = True
    host: str = "127.0.0.1"
    port: int = 8360


@dataclass
class SessionConfig:
    transcript_dir: str = "sessions"
    write_recap: bool = True
    recap_to_inbox: bool = True

    def dir_path(self) -> Path:
        p = Path(self.transcript_dir)
        if not p.is_absolute():
            p = ROOT / p
        p.mkdir(parents=True, exist_ok=True)
        return p


@dataclass
class Config:
    hud: HudConfig
    audio: AudioConfig
    whisper: WhisperConfig
    brain: BrainConfig
    assist: AssistConfig
    trigger: TriggerConfig
    control: ControlConfig
    session: SessionConfig
    fast: FastConfig = field(default_factory=FastConfig)
    raw: dict = field(default_factory=dict)


def load(path: str | os.PathLike | None = None) -> Config:
    p = Path(path) if path else ROOT / "config.yaml"
    raw: dict = {}
    if p.exists():
        raw = yaml.safe_load(p.read_text(encoding="utf-8")) or {}

    return Config(
        hud=HudConfig(
            anchor=_get(raw, "hud.anchor", "top-right"),
            width=int(_get(raw, "hud.width", 460)),
            max_height=int(_get(raw, "hud.max_height", 620)),
            margin=int(_get(raw, "hud.margin", 24)),
            opacity=float(_get(raw, "hud.opacity", 0.94)),
            font_family=_get(raw, "hud.font_family", "Segoe UI"),
            font_size=int(_get(raw, "hud.font_size", 11)),
            exclude_from_capture=bool(_get(raw, "hud.exclude_from_capture", True)),
            show_when_idle=bool(_get(raw, "hud.show_when_idle", False)),
        ),
        audio=AudioConfig(
            sample_rate=int(_get(raw, "audio.sample_rate", 16000)),
            mic_device=_get(raw, "audio.mic_device", None),
            system_device=_get(raw, "audio.system_device", None),
            system_device_hints=list(_get(raw, "audio.system_device_hints", [
                "loopback", "stereo mix", "what u hear", "wave out mix",
                "cable output", "voicemeeter out",
            ])),
            end_silence_ms=int(_get(raw, "audio.end_silence_ms", 700)),
            max_chunk_seconds=float(_get(raw, "audio.max_chunk_seconds", 18.0)),
            silence_rms=float(_get(raw, "audio.silence_rms", 0.006)),
        ),
        whisper=WhisperConfig(
            backend=_get(raw, "whisper.backend", "faster-whisper"),
            model=_get(raw, "whisper.model", "base.en"),
            device=_get(raw, "whisper.device", "cpu"),
            compute_type=_get(raw, "whisper.compute_type", "int8"),
            language=_get(raw, "whisper.language", "en"),
        ),
        brain=BrainConfig(
            cli=_get(raw, "brain.cli", "claude"),
            model=_get(raw, "brain.model", "claude-sonnet-5"),
            timeout_seconds=int(_get(raw, "brain.timeout_seconds", 90)),
            context_seconds=int(_get(raw, "brain.context_seconds", 420)),
            context_max_chars=int(_get(raw, "brain.context_max_chars", 6000)),
            mcp_config=_get(raw, "brain.mcp_config", "../.mcp.json"),
            allowed_tools=list(_get(raw, "brain.allowed_tools", [])),
            denied_tools=list(_get(raw, "brain.denied_tools", [])),
        ),
        assist=AssistConfig(
            auto=bool(_get(raw, "assist.auto", False)),
            min_interval_seconds=int(_get(raw, "assist.min_interval_seconds", 45)),
            cues=[str(c).lower() for c in _get(raw, "assist.cues", [])],
        ),
        trigger=TriggerConfig(
            phrases=[str(s).lower() for s in _get(raw, "trigger.phrases", ["friday meeting", "start meeting"])],
            bare_meeting_word=bool(_get(raw, "trigger.bare_meeting_word", False)),
            calendar_autoarm=bool(_get(raw, "trigger.calendar_autoarm", True)),
            calendar_lead_minutes=int(_get(raw, "trigger.calendar_lead_minutes", 2)),
            calendar_poll_seconds=int(_get(raw, "trigger.calendar_poll_seconds", 120)),
        ),
        control=ControlConfig(
            enabled=bool(_get(raw, "control.enabled", True)),
            host=_get(raw, "control.host", "127.0.0.1"),
            port=int(_get(raw, "control.port", 8360)),
        ),
        session=SessionConfig(
            transcript_dir=_get(raw, "session.transcript_dir", "sessions"),
            write_recap=bool(_get(raw, "session.write_recap", True)),
            recap_to_inbox=bool(_get(raw, "session.recap_to_inbox", True)),
        ),
        fast=FastConfig(
            warm=bool(_get(raw, "fast.warm", True)),
            warm_model=str(_get(raw, "fast.warm_model", "claude-haiku-5-5")),
            warm_timeout_seconds=float(_get(raw, "fast.warm_timeout_seconds", 20.0)),
            warm_boot_timeout_seconds=float(_get(raw, "fast.warm_boot_timeout_seconds", 45.0)),
            warm_recycle_after=max(1, int(_get(raw, "fast.warm_recycle_after", 12))),
        ),
        raw=raw,
    )
