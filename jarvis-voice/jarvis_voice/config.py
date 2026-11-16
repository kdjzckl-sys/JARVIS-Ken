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
    backend: str            # "piper" | "elevenlabs"
    piper_voice: str        # e.g. "alan", "northern", "southern-female"
    piper_length_scale: float  # < 1.0 = faster. 1.0 = default. > 1.0 = slower.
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
    # Per-agent task fired on the cron. None → the scheduler's generic pulse.
    refresh_task: Optional[str] = None


@dataclass(frozen=True)
class OrchestratorSettings:
    intent_mode: str          # "keyword" | "llm" | "hybrid"
    intent_model: str
    intent_api_key_env: str
    intent_base_url: str
    confirm_destructive: bool
    # Ordered ((model, base_url, api_key_env), ...) tried when the primary is
    # rate-limited/unreachable.
    intent_fallbacks: tuple[tuple[str, str, str], ...] = ()
    # The web orb's own LLM (jarvis-tts/brain.py: the command/conversation gate
    # AND the spoken conversational reply). Each empty field falls back to the
    # intent_* value. Split out 2026-11-16: Mistral's free tier went to 0 req/min
    # and blocks mistral-large (403 tier_not_allowed), so the voice runs on its
    # own provider while the daemon's classifier keeps its Mistral + fallbacks.
    converse_model: str = ""
    converse_api_key_env: str = ""
    converse_base_url: str = ""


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
class SmsSettings:
    """Mobile text channel via Twilio SMS — native Messages, zero app install.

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
    new service, no inbound exposure — native Mail, zero app install.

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
class HttpSettings:
    """Loopback HTTP doorway into the orchestrator — the two-way text path for
    the jarvis-ui cockpit (and, over Tailscale, a phone browser).

    Disabled by default. Bound to 127.0.0.1 ONLY: the cockpit's Next route
    reaches it server-side from the same box, and Tailscale exposes the cockpit
    (:3001), never this port. It can drive shell + vault writes, so set
    token_env (a shared secret in .env) as defense-in-depth.
    """
    enabled: bool
    token_env: str                # env var holding the bearer token
    host: str                     # bind host — keep 127.0.0.1
    port: int                     # bind port
    allow_insecure_no_token: bool # opt-in to run tokenless (localhost dev only)


@dataclass(frozen=True)
class TeamsSettings:
    """Microsoft Teams text channel (Bot Framework): reach JARVIS from Teams.

    Disabled by default. The listener binds 127.0.0.1 only; Tailscale Funnel on
    :8443 forwards one path to it. The bot's app id and password live in env
    (jarvis-voice/.env), never in config.yaml. The channel refuses to start
    without tenant_id, at least one allowed AAD object id, and a loopback host.
    Setup: os/forge/teams-front-door/SETUP.md.
    """
    enabled: bool
    app_id_env: str                          # env var holding the bot's Entra app (client) id
    app_password_env: str                    # env var holding the bot's client secret
    tenant_id: str                           # tenant GUID (single-tenant bot)
    allowed_aad_object_ids: tuple[str, ...]  # Entra object ids allowed to talk to JARVIS
    service_url_hosts: tuple[str, ...]       # exact hosts the bot token may be sent to
    host: str                                # bind host: loopback only
    port: int                                # bind port (Funnel :8443 forwards here)
    path: str                                # the one path that answers


_TEAMS_DEFAULT_HOSTS: tuple[str, ...] = ("smba.trafficmanager.net",)

_TEAMS_DISABLED = TeamsSettings(
    enabled=False,
    app_id_env="JARVIS_TEAMS_APP_ID",
    app_password_env="JARVIS_TEAMS_APP_PASSWORD",
    tenant_id="",
    allowed_aad_object_ids=(),
    service_url_hosts=_TEAMS_DEFAULT_HOSTS,
    host="127.0.0.1",
    port=8771,
    path="/api/teams",
)


@dataclass(frozen=True)
class Config:
    vault_path: Path
    wake_word: WakeWordConfig
    audio: AudioConfig
    tts: TtsConfig
    briefing: BriefingConfig
    whisper: WhisperConfig
    on_wake: OnWakeConfig
    on_launch: OnLaunchConfig
    converse: ConverseConfig
    agents: dict[str, AgentEntry]
    orchestrator: OrchestratorSettings
    shell: ShellSettings
    sms: SmsSettings
    email: EmailSettings
    http: HttpSettings
    aec: AecSettings
    teams: TeamsSettings = _TEAMS_DISABLED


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
            piper_voice=str(t.get("piper_voice", "northern")),
            piper_length_scale=float(t.get("piper_length_scale", 1.0)),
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
            composer_provider=_require_provider(
                cv, "composer_provider", "converse.composer",
                required=bool(cv.get("enabled", True)),
            ),
            composer_model=str(cv.get("composer_model", "") or ""),
            composer_api_key_env=_require_provider(
                cv, "composer_api_key_env", "converse.composer",
                required=bool(cv.get("enabled", True)),
            ),
            composer_base_url=str(
                cv.get("composer_base_url")
                or _PROVIDER_DEFAULTS.get(str(cv.get("composer_provider") or ""), "")
            ),
        ),
        agents=_parse_agents(raw.get("agents", {})),
        orchestrator=_parse_orchestrator(raw.get("orchestrator", {})),
        shell=_parse_shell(raw.get("shell", {})),
        sms=_parse_sms(raw.get("sms", {})),
        email=_parse_email(raw.get("email", {})),
        http=_parse_http(raw.get("http", {})),
        aec=_parse_aec(raw.get("aec", {})),
        teams=_parse_teams(raw.get("teams", {})),
    )



class ProviderNotConfigured(ValueError):
    """Raised when an inference path has no explicit provider configured.

    Ultron P1-4 (2026-08-23). These fields used to default to groq +
    GROQ_API_KEY. That meant deleting a line from config.yaml did not disable a
    third-party path -- it silently moved traffic onto a known-compromised key.
    A missing provider is now a startup error, because the failure this prevents
    is invisible and the failure it causes is not.
    """


def _require_provider(src: dict, key: str, where: str, *, required: bool = True) -> str:
    """Read an inference provider field, refusing to invent a default.

    `required=False` is for a DISABLED surface. The error below has always told
    the reader to "set it explicitly, or disable {where}" — but the caller ran
    unconditionally, so actually disabling the surface and nulling the provider
    raised at config load and took down the whole daemon, not just the surface.
    Honouring `enabled: false` is what that sentence always promised.
    """
    val = str((src or {}).get(key, "") or "").strip()
    if not val:
        if not required:
            return ""
        raise ProviderNotConfigured(
            f"{where}.{key} is not set in config.yaml. It has no default: an "
            f"unset inference provider used to fall back to groq, which is the "
            f"exact silent-third-party-egress path Ultron P1-4 closed. Set it "
            f"explicitly, or disable {where}."
        )
    return val


_PROVIDER_DEFAULTS = {
    "nvidia":   "https://integrate.api.nvidia.com/v1",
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
        # Documentation only -- Hermes owns model/provider/keys for these
        # (see subagent_client.py). Defaulted to "" rather than a real provider:
        # until 2026-08-23 this said "groq", which made an agent with no provider
        # field read as a Groq agent in every dump and diagnostic. It never routed
        # anywhere, but it made the config lie about where traffic went.
        provider = str(body.get("provider", ""))
        out[codename] = AgentEntry(
            codename=codename,
            provider=provider,
            model=str(body.get("model", "")),
            api_key_env=str(body.get("api_key_env", "")),
            base_url=str(body.get("base_url") or _PROVIDER_DEFAULTS.get(provider, "")),
            multimodal=bool(body.get("multimodal", False)),
            refresh_cron=body.get("refresh_cron") or None,
            refresh_task=body.get("refresh_task") or None,
        )
    return out


def _parse_orchestrator(raw: dict) -> OrchestratorSettings:
    raw = raw or {}
    provider = _require_provider(raw, "intent_provider", "orchestrator")
    return OrchestratorSettings(
        intent_mode=str(raw.get("intent_mode", "hybrid")),
        intent_model=str(raw.get("intent_model", "llama-3.3-70b-versatile")),
        intent_api_key_env=_require_provider(raw, "intent_api_key_env", "orchestrator"),
        intent_base_url=str(raw.get("intent_base_url") or _PROVIDER_DEFAULTS.get(provider, "")),
        confirm_destructive=bool(raw.get("confirm_destructive", True)),
        intent_fallbacks=_parse_intent_fallbacks(raw.get("intent_fallbacks")),
        converse_model=str(raw.get("converse_model") or ""),
        converse_api_key_env=str(raw.get("converse_api_key_env") or ""),
        converse_base_url=str(
            raw.get("converse_base_url")
            or _PROVIDER_DEFAULTS.get(str(raw.get("converse_provider") or ""), "")
        ),
    )


def _parse_intent_fallbacks(raw: object) -> tuple[tuple[str, str, str], ...]:
    """YAML list of {provider|base_url, model, api_key_env} → ordered tuple.

    Entries missing a model or a key env are dropped rather than raising — a
    typo'd fallback must not stop the daemon from booting.
    """
    if not isinstance(raw, list):
        return ()
    out: list[tuple[str, str, str]] = []
    for item in raw:
        if not isinstance(item, dict):
            continue
        model = str(item.get("model") or "").strip()
        key_env = str(item.get("api_key_env") or "").strip()
        base_url = str(
            item.get("base_url")
            or _PROVIDER_DEFAULTS.get(str(item.get("provider", "")), "")
        ).strip()
        if model and key_env and base_url:
            out.append((model, base_url, key_env))
    return tuple(out)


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


def _parse_http(raw: dict) -> HttpSettings:
    raw = raw or {}
    return HttpSettings(
        enabled=bool(raw.get("enabled", False)),
        token_env=str(raw.get("token_env", "JARVIS_HTTP_TOKEN")),
        host=str(raw.get("host", "127.0.0.1")),
        port=int(raw.get("port", 8765)),
        allow_insecure_no_token=bool(raw.get("allow_insecure_no_token", False)),
    )


def _teams_str_tuple(v: object) -> tuple[str, ...]:
    if not isinstance(v, (list, tuple)):
        return ()
    return tuple(str(x).strip() for x in v if x is not None and str(x).strip())


def _parse_teams(raw: dict) -> TeamsSettings:
    raw = raw or {}
    hosts_raw = raw.get("service_url_hosts")
    return TeamsSettings(
        enabled=bool(raw.get("enabled", False)),
        app_id_env=str(raw.get("app_id_env", "JARVIS_TEAMS_APP_ID")),
        app_password_env=str(raw.get("app_password_env", "JARVIS_TEAMS_APP_PASSWORD")),
        tenant_id=str(raw.get("tenant_id", "") or "").strip(),
        allowed_aad_object_ids=_teams_str_tuple(raw.get("allowed_aad_object_ids")),
        # Absent -> the one default host. Present (even empty) -> exactly what
        # was written; an empty list makes the channel refuse to start.
        service_url_hosts=(_TEAMS_DEFAULT_HOSTS if hosts_raw is None
                           else _teams_str_tuple(hosts_raw)),
        host=str(raw.get("host", "127.0.0.1")),
        port=int(raw.get("port", 8771)),
        path=str(raw.get("path", "/api/teams") or "/api/teams"),
    )
