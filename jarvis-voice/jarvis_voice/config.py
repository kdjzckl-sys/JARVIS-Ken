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
    backend: str            # "piper" | "sapi" | "elevenlabs"
    fallback_backend: Optional[str]  # used when primary fails
    piper_voice: str        # e.g. "alan", "northern", "southern-female"
    piper_length_scale: float  # < 1.0 = faster. 1.0 = default. > 1.0 = slower.
    preferred_voices: list[str]  # SAPI backend only
    rate: int               # SAPI backend only
    volume: float
    # ElevenLabs backend only -------------------------------------------------
    elevenlabs_voice_id: str        # ElevenLabs voice ID (from the voice library)
    elevenlabs_model_id: str        # e.g. "eleven_flash_v2_5" (lowest latency)
    elevenlabs_api_key_env: str     # env var holding the API key
    elevenlabs_base_url: str        # API base; override only for proxies
    elevenlabs_sample_rate: int     # PCM output rate: 16000 | 22050 | 24000 | 44100


@dataclass(frozen=True)
class ConverseConfig:
    """Dialogue mode (decide / coach). Mic stays open between JARVIS turns."""
    enabled: bool
    silence_ms: int           # end-of-turn silence trigger (drives VadCapture)
    min_speech_ms: int        # min voiced audio before silence can end the turn
    max_turns: int            # hard cap to prevent runaway
    turn_capture_seconds: float  # hard cap on a single turn's capture
    barge_in_enabled: bool    # voice interrupt mid-speech
    barge_in_threshold: float # 0.0–1.0 RMS energy; raise if JARVIS interrupts itself
    barge_in_sustain_ms: int  # energy must sustain this long to count as barge-in
    composer_provider: str    # LLM provider for question composition
    composer_model: str
    composer_api_key_env: str
    composer_base_url: str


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
    focus_window_title: Optional[str]  # if set, raise the matching window on wake
    capture_seconds: float  # hard cap on post-wake capture (was: fixed window)
    end_silence_ms: int     # trailing silence that ends the post-wake capture
    min_speech_ms: int      # minimum voiced audio before end_silence is allowed


@dataclass(frozen=True)
class OnLaunchConfig:
    """Side actions fired ONCE when the daemon starts (not per wake)."""
    open_url: Optional[str]  # opened once at launch — e.g. the jarvis-ui orb
    browser: str             # "chrome" | "default"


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
class AecSettings:
    """Acoustic echo cancellation via libspeexdsp (loaded via ctypes).

    Off by default — needs `libspeexdsp-1.dll` (Windows) or equivalent
    on disk. See aec.py for acquisition. With AEC disabled or DLL
    missing, the existing RMS-threshold barge-in path is unchanged.
    """
    enabled: bool
    frame_ms: int       # 10 or 20 typical; 20 matches the existing 20ms mic frames
    filter_ms: int      # Tail length in ms — 100–300 typical for desktop rooms
    ref_buffer_ms: int  # Max amount of reference audio buffered
    dll_path: str       # Explicit override; "" = search standard locations


@dataclass(frozen=True)
class NotifierSettingsCfg:
    """Outbound nudge schedule + check thresholds.

    Mirrors NotifierSettings in notifier.py — kept here so config.py owns
    parsing without importing apscheduler.
    """
    enabled: bool
    cron: str                        # e.g. "0 9 * * *"
    channels: list[str]              # subset of {"telegram", "voice"}
    stale_park_days: int             # 0 disables
    inbox_threshold: int             # 0 disables
    contract_required_by_hour: int   # 0–23; 0 disables the contract check


@dataclass(frozen=True)
class TelegramSettings:
    """Mobile text channel via Telegram Bot API.

    Disabled by default. To enable: create a bot with @BotFather, drop the
    token into .env as TELEGRAM_BOT_TOKEN, get your chat ID from
    @userinfobot, and add it to allowed_chat_ids.
    """
    enabled: bool
    token_env: str            # env var name holding the bot token
    allowed_chat_ids: list[int]  # whitelist of Telegram chat IDs
    poll_timeout_s: int


@dataclass(frozen=True)
class SlackSettings:
    """Off-desk text channel via Slack Socket Mode (outbound WebSocket, no
    tunnel) — the primary text doorway, replacing Telegram.

    Disabled by default. To enable: create a Slack app, turn on Socket Mode,
    add a bot token (xoxb-) and app-level token (xapp-, connections:write) to
    .env, invite the bot / DM it, add your Slack user ID to allowed_user_ids.
    """
    enabled: bool
    bot_token_env: str            # env var holding the xoxb- bot token
    app_token_env: str            # env var holding the xapp- app-level token
    allowed_user_ids: list[str]   # allowlist of Slack user IDs


@dataclass(frozen=True)
class SmsSettings:
    """Mobile text channel via Twilio SMS — for a phone that can't run Telegram.

    Disabled by default. To enable: create a Twilio account, buy a number, put
    TWILIO_ACCOUNT_SID + TWILIO_AUTH_TOKEN in .env, expose the daemon via a
    tunnel, point the number's inbound webhook at <tunnel>/sms, set public_url
    to that exact URL, and add your phone numbers to allowed_numbers.
    """
    enabled: bool
    account_sid_env: str          # env var holding the Twilio Account SID
    auth_token_env: str           # env var holding the Twilio Auth Token
    from_number: str              # the Twilio number JARVIS sends from (E.164)
    allowed_numbers: list[str]    # allowlist of sender numbers (E.164)
    public_url: str               # exact URL Twilio POSTs to (for signature check)
    host: str                     # local bind host (tunnel forwards here)
    port: int                     # local bind port


@dataclass(frozen=True)
class EmailSettings:
    """Mobile text channel via email (IMAP poll in, SMTP out). Zero-cost, no
    new service, no inbound exposure — for a phone that can't run Telegram.

    Disabled by default. To enable: use a dedicated mailbox, create an app
    password (Gmail: needs 2FA), put it in .env, set the address + your sender
    allowlist, set enabled: true.
    """
    enabled: bool
    address: str                  # the mailbox JARVIS owns and replies from
    password_env: str             # env var holding that mailbox's app password
    allowed_senders: list[str]    # allowlist of From addresses
    imap_host: str
    imap_port: int
    smtp_host: str
    smtp_port: int
    require_verified_sender: bool  # require DMARC/SPF pass (anti-spoof)
    poll_interval_s: int
    mailbox: str                  # IMAP folder to watch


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
    on_launch: OnLaunchConfig
    converse: ConverseConfig
    agents: dict[str, AgentEntry]
    orchestrator: OrchestratorSettings
    shell: ShellSettings
    telegram: TelegramSettings
    slack: SlackSettings
    sms: SmsSettings
    email: EmailSettings
    notifier: NotifierSettingsCfg
    aec: AecSettings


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
    ol = raw.get("on_launch", {})
    cv = raw.get("converse", {})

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
            fallback_backend=(t.get("fallback_backend") or None) or None,
            piper_voice=str(t.get("piper_voice", "northern")),
            piper_length_scale=float(t.get("piper_length_scale", 1.0)),
            preferred_voices=list(t.get("preferred_voices", ["en-GB"])),
            rate=int(t.get("rate", 175)),
            volume=float(t.get("volume", 0.95)),
            elevenlabs_voice_id=str(t.get("elevenlabs_voice_id", "") or ""),
            elevenlabs_model_id=str(t.get("elevenlabs_model_id", "eleven_flash_v2_5")),
            elevenlabs_api_key_env=str(t.get("elevenlabs_api_key_env", "ELEVENLABS_API_KEY")),
            elevenlabs_base_url=str(t.get("elevenlabs_base_url", "https://api.elevenlabs.io")),
            elevenlabs_sample_rate=int(t.get("elevenlabs_sample_rate", 24000)),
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
            enabled=bool(h.get("enabled", False)),
            quick_capture=str(h.get("quick_capture", "<ctrl>+<alt>+j")),
            directed_capture=str(h.get("directed_capture", "<ctrl>+<alt>+k")),
        ),
        on_wake=OnWakeConfig(
            speak=bool(ow.get("speak", True)),
            open_url=(ow.get("open_url") or None),
            browser=str(ow.get("browser", "chrome")),
            focus_window_title=(ow.get("focus_window_title") or None),
            capture_seconds=float(ow.get("capture_seconds", 15.0)),
            end_silence_ms=int(ow.get("end_silence_ms", 800)),
            min_speech_ms=int(ow.get("min_speech_ms", 200)),
        ),
        on_launch=OnLaunchConfig(
            open_url=(ol.get("open_url") or None),
            browser=str(ol.get("browser", "chrome")),
        ),
        converse=ConverseConfig(
            enabled=bool(cv.get("enabled", True)),
            silence_ms=int(cv.get("silence_ms", 1200)),
            min_speech_ms=int(cv.get("min_speech_ms", 250)),
            max_turns=int(cv.get("max_turns", 12)),
            turn_capture_seconds=float(cv.get("turn_capture_seconds", 30.0)),
            barge_in_enabled=bool(cv.get("barge_in_enabled", True)),
            barge_in_threshold=float(cv.get("barge_in_threshold", 0.08)),
            barge_in_sustain_ms=int(cv.get("barge_in_sustain_ms", 350)),
            composer_provider=str(cv.get("composer_provider", "groq")),
            composer_model=str(cv.get("composer_model", "llama-3.3-70b-versatile")),
            composer_api_key_env=str(cv.get("composer_api_key_env", "GROQ_API_KEY")),
            composer_base_url=str(
                cv.get("composer_base_url")
                or _PROVIDER_DEFAULTS.get(str(cv.get("composer_provider", "groq")), "")
            ),
        ),
        agents=_parse_agents(raw.get("agents", {})),
        orchestrator=_parse_orchestrator(raw.get("orchestrator", {})),
        shell=_parse_shell(raw.get("shell", {})),
        telegram=_parse_telegram(raw.get("telegram", {})),
        slack=_parse_slack(raw.get("slack", {})),
        sms=_parse_sms(raw.get("sms", {})),
        email=_parse_email(raw.get("email", {})),
        notifier=_parse_notifier(raw.get("notifier", {})),
        aec=_parse_aec(raw.get("aec", {})),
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


def _parse_aec(raw: dict) -> AecSettings:
    raw = raw or {}
    return AecSettings(
        enabled=bool(raw.get("enabled", False)),
        frame_ms=int(raw.get("frame_ms", 20)),
        filter_ms=int(raw.get("filter_ms", 200)),
        ref_buffer_ms=int(raw.get("ref_buffer_ms", 800)),
        dll_path=str(raw.get("dll_path", "") or ""),
    )


def _parse_notifier(raw: dict) -> NotifierSettingsCfg:
    raw = raw or {}
    channels_raw = raw.get("channels", ["telegram"]) or []
    channels = [str(c).lower() for c in channels_raw if c]
    return NotifierSettingsCfg(
        enabled=bool(raw.get("enabled", False)),
        cron=str(raw.get("cron", "0 9 * * *")),
        channels=channels,
        stale_park_days=int(raw.get("stale_park_days", 14)),
        inbox_threshold=int(raw.get("inbox_threshold", 10)),
        contract_required_by_hour=int(raw.get("contract_required_by_hour", 10)),
    )


def _parse_telegram(raw: dict) -> TelegramSettings:
    raw = raw or {}
    ids_raw = raw.get("allowed_chat_ids", []) or []
    # Coerce strings/floats to int; skip blanks so a stray "" in YAML doesn't
    # poison the allowlist with a 0 that matches nobody (or worse, matches).
    ids: list[int] = []
    for x in ids_raw:
        try:
            ids.append(int(x))
        except (TypeError, ValueError):
            continue
    return TelegramSettings(
        enabled=bool(raw.get("enabled", False)),
        token_env=str(raw.get("token_env", "TELEGRAM_BOT_TOKEN")),
        allowed_chat_ids=ids,
        poll_timeout_s=int(raw.get("poll_timeout_s", 25)),
    )


def _parse_slack(raw: dict) -> SlackSettings:
    raw = raw or {}
    ids_raw = raw.get("allowed_user_ids", []) or []
    ids = [str(u).strip() for u in ids_raw if str(u).strip()]
    return SlackSettings(
        enabled=bool(raw.get("enabled", False)),
        bot_token_env=str(raw.get("bot_token_env", "SLACK_BOT_TOKEN")),
        app_token_env=str(raw.get("app_token_env", "SLACK_APP_TOKEN")),
        allowed_user_ids=ids,
    )


def _parse_sms(raw: dict) -> SmsSettings:
    raw = raw or {}
    nums_raw = raw.get("allowed_numbers", []) or []
    nums = [str(n).strip() for n in nums_raw if str(n).strip()]
    return SmsSettings(
        enabled=bool(raw.get("enabled", False)),
        account_sid_env=str(raw.get("account_sid_env", "TWILIO_ACCOUNT_SID")),
        auth_token_env=str(raw.get("auth_token_env", "TWILIO_AUTH_TOKEN")),
        from_number=str(raw.get("from_number", "") or ""),
        allowed_numbers=nums,
        public_url=str(raw.get("public_url", "") or ""),
        host=str(raw.get("host", "127.0.0.1")),
        port=int(raw.get("port", 8770)),
    )


def _parse_email(raw: dict) -> EmailSettings:
    raw = raw or {}
    senders_raw = raw.get("allowed_senders", []) or []
    senders = [str(a).strip() for a in senders_raw if str(a).strip()]
    return EmailSettings(
        enabled=bool(raw.get("enabled", False)),
        address=str(raw.get("address", "") or ""),
        password_env=str(raw.get("password_env", "JARVIS_EMAIL_PASSWORD")),
        allowed_senders=senders,
        imap_host=str(raw.get("imap_host", "imap.gmail.com")),
        imap_port=int(raw.get("imap_port", 993)),
        smtp_host=str(raw.get("smtp_host", "smtp.gmail.com")),
        smtp_port=int(raw.get("smtp_port", 587)),
        require_verified_sender=bool(raw.get("require_verified_sender", True)),
        poll_interval_s=int(raw.get("poll_interval_s", 20)),
        mailbox=str(raw.get("mailbox", "INBOX")),
    )
