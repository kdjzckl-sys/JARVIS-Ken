"""Load and validate config.yaml. Fail loud on missing required keys."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Optional

import yaml


@dataclass(frozen=True)
class WakeWordConfig:
    model: str           # openwakeword model key: "hey_jarvis", "alexa", etc.
    threshold: float     # 0–1; higher = stricter
    cooldown_s: float    # silence after fire — prevents JARVIS's own speech retriggering


@dataclass(frozen=True)
class AudioConfig:
    sample_rate: int
    device: Optional[int]
    chunk_ms: int
    max_seconds: int


@dataclass(frozen=True)
class TtsConfig:
    backend: str            # "piper" (default) or "sapi"
    piper_voice: str        # e.g. "alan", "northern", "southern-female"
    piper_length_scale: float  # < 1.0 = faster. 1.0 = default. > 1.0 = slower.
    preferred_voices: list[str]  # SAPI backend only
    rate: int               # SAPI backend only
    volume: float


@dataclass(frozen=True)
class BriefingConfig:
    greeting: str
    include_compass_bet: bool
    include_top3: bool
    include_inbox_count: bool
    include_compass_refresh_due: bool


@dataclass(frozen=True)
class WhisperConfig:
    backend: str
    model: str
    device: str
    compute_type: str
    language: str
    vad_filter: bool


@dataclass(frozen=True)
class HotkeyConfig:
    quick_capture: str
    directed_capture: str
    enabled: bool


@dataclass(frozen=True)
class OnWakeConfig:
    speak: bool             # if False, only fire side actions (no briefing)
    open_url: Optional[str] # if set, open this URL on every wake
    browser: str            # "chrome" | "default"
    capture_seconds: float  # post-wake capture window for follow-up commands


@dataclass(frozen=True)
class AgentEntry:
    """One subagent's LLM binding."""
    codename: str
    provider: str
    model: str
    api_key_env: str
    base_url: str
    multimodal: bool
    refresh_cron: Optional[str]


@dataclass(frozen=True)
class OrchestratorSettings:
    intent_mode: str          # "keyword" | "llm" | "hybrid"
    intent_model: str
    intent_api_key_env: str
    intent_base_url: str
    confirm_destructive: bool


@dataclass(frozen=True)
class ShellSettings:
    enabled: bool
    allowlist: list[str]
    confirm_before_run: bool
    timeout_s: int


@dataclass(frozen=True)
class Config:
    vault_path: Path
    wake_word: WakeWordConfig
    audio: AudioConfig
    tts: TtsConfig
    briefing: BriefingConfig
    whisper: WhisperConfig
    hotkeys: HotkeyConfig
    on_wake: OnWakeConfig
    agents: dict[str, AgentEntry]
    orchestrator: OrchestratorSettings
    shell: ShellSettings


def load_config(path: Path | str) -> Config:
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(
            f"Config not found at {path}. Copy config.example.yaml to config.yaml."
        )
    with path.open("r", encoding="utf-8") as f:
        raw = yaml.safe_load(f) or {}

    vault = Path(raw["vault_path"]).expanduser()

    ww = raw.get("wake_word", {})
    a = raw.get("audio", {})
    t = raw.get("tts", {})
    b = raw.get("briefing", {})
    w = raw.get("whisper", {})
    h = raw.get("hotkeys", {})
    ow = raw.get("on_wake", {})

    return Config(
        vault_path=vault,
        wake_word=WakeWordConfig(
            model=str(ww.get("model", "hey_jarvis")),
            threshold=float(ww.get("threshold", 0.5)),
            cooldown_s=float(ww.get("cooldown_s", 6.0)),
        ),
        audio=AudioConfig(
            sample_rate=int(a.get("sample_rate", 16000)),
            device=a.get("device", None),
            chunk_ms=int(a.get("chunk_ms", 50)),
            max_seconds=int(a.get("max_seconds", 120)),
        ),
        tts=TtsConfig(
            backend=str(t.get("backend", "piper")),
            piper_voice=str(t.get("piper_voice", "alan")),
            piper_length_scale=float(t.get("piper_length_scale", 0.88)),
            preferred_voices=list(t.get("preferred_voices", ["en-GB"])),
            rate=int(t.get("rate", 175)),
            volume=float(t.get("volume", 0.95)),
        ),
        briefing=BriefingConfig(
            greeting=str(b.get("greeting", "Good morning, sir.")),
            include_compass_bet=bool(b.get("include_compass_bet", True)),
            include_top3=bool(b.get("include_top3", True)),
            include_inbox_count=bool(b.get("include_inbox_count", True)),
            include_compass_refresh_due=bool(
                b.get("include_compass_refresh_due", True)
            ),
        ),
        whisper=WhisperConfig(
            backend=str(w.get("backend", "faster-whisper")),
            model=str(w.get("model", "base.en")),
            device=str(w.get("device", "cpu")),
            compute_type=str(w.get("compute_type", "int8")),
            language=str(w.get("language", "en")),
            vad_filter=bool(w.get("vad_filter", True)),
        ),
        hotkeys=HotkeyConfig(
            enabled=bool(h.get("enabled", True)),
            quick_capture=str(h.get("quick_capture", "<ctrl>+<alt>+j")),
            directed_capture=str(h.get("directed_capture", "<ctrl>+<alt>+k")),
        ),
        on_wake=OnWakeConfig(
            speak=bool(ow.get("speak", True)),
            open_url=(ow.get("open_url") or None),
            browser=str(ow.get("browser", "chrome")),
            capture_seconds=float(ow.get("capture_seconds", 4.0)),
        ),
        agents=_parse_agents(raw.get("agents", {})),
        orchestrator=_parse_orchestrator(raw.get("orchestrator", {})),
        shell=_parse_shell(raw.get("shell", {})),
    )


_PROVIDER_DEFAULTS = {
    "groq":     "https://api.groq.com/openai/v1",
    "google":   "https://generativelanguage.googleapis.com/v1beta/openai/",
    "mistral":  "https://api.mistral.ai/v1",
    "cerebras": "https://api.cerebras.ai/v1",
    "openai":   "https://api.openai.com/v1",
}


def _parse_agents(raw: dict) -> dict[str, AgentEntry]:
    out: dict[str, AgentEntry] = {}
    for codename, body in (raw or {}).items():
        body = body or {}
        provider = str(body.get("provider", "groq"))
        out[codename] = AgentEntry(
            codename=codename,
            provider=provider,
            model=str(body.get("model", "")),
            api_key_env=str(body.get("api_key_env", "")),
            base_url=str(body.get("base_url") or _PROVIDER_DEFAULTS.get(provider, "")),
            multimodal=bool(body.get("multimodal", False)),
            refresh_cron=body.get("refresh_cron") or None,
        )
    return out


def _parse_orchestrator(raw: dict) -> OrchestratorSettings:
    raw = raw or {}
    provider = str(raw.get("intent_provider", "groq"))
    return OrchestratorSettings(
        intent_mode=str(raw.get("intent_mode", "hybrid")),
        intent_model=str(raw.get("intent_model", "llama-3.3-70b-versatile")),
        intent_api_key_env=str(raw.get("intent_api_key_env", "GROQ_API_KEY")),
        intent_base_url=str(raw.get("intent_base_url") or _PROVIDER_DEFAULTS.get(provider, "")),
        confirm_destructive=bool(raw.get("confirm_destructive", True)),
    )


def _parse_shell(raw: dict) -> ShellSettings:
    raw = raw or {}
    return ShellSettings(
        enabled=bool(raw.get("enabled", False)),
        allowlist=list(raw.get("allowlist", [])),
        confirm_before_run=bool(raw.get("confirm_before_run", True)),
        timeout_s=int(raw.get("timeout_s", 30)),
    )
