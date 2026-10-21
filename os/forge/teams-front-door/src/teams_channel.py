"""Microsoft Teams text channel: Bot Framework webhook in, Bot Connector REST out.

Why this exists: Kenneth wants to reach JARVIS from Teams on his phone with the
lid closed. The orchestrator is channel-agnostic
(`handle(channel=..., text_responder=...)`), so this is one more doorway into
the same brain SMS, email and the cockpit already use. It calls handle() with
channel="teams" so the orchestrator can tell a remote channel apart; today every
orchestrator check is `== "voice"` / `!= "voice"`, so "teams" gets exactly the
text-channel behaviour.

The channel adds no write, send or exec code of its own. It does NOT reduce
what an authenticated message can reach: agent dispatch (agents run Bash) and
goal run are reachable exactly as from SMS/email. The remote-channel capability
floor that closes that is an orchestrator change (ultron P1-1, 2026-10-21).

Path (DESIGN.md section 2):

    Teams -> Bot Framework -> https://<node>.ts.net:8443/<path>   (Tailscale Funnel)
      -> tailscaled (TLS ends on the box) -> 127.0.0.1:8771 TeamsChannel

Gates, in order, per request. Nothing past a failed gate runs.

  0. Route: one configured path. Anything else is 404.
  1. Size: Content-Length is required and must be <= 64 KB. Checked from the
     header BEFORE a byte of body is read. Chunked bodies are refused.
     Content-Type must be JSON.
  2. Authenticity: the Bot Framework JWT (botframework_auth). 401 / 403.
  3. Identity: type == message, 1:1 personal conversation, both tenant ids
     equal the configured tenant, from.aadObjectId on the allowlist, and the
     serviceUrl host pinned. Failure is a 200 and a silent drop with a log line
     that carries no message text. (200 stops Bot Framework retrying and tells
     a prober nothing.)
  4. Replay + volume: dedupe on activity.id (bounded LRU) and a processed-per-
     minute cap. Failure is a 200 drop.

Then the request is acked 200 straight away (Bot Framework gives up at ~15 s)
and a worker thread does the real work: a typing indicator, the sanitized text
through Orchestrator.handle, and the reply via the Bot Connector.

The bot token only ever goes to a serviceUrl whose scheme is https and whose
host is on an exact allowlist (default smba.trafficmanager.net), checked
before the token is even fetched. The JWT already binds serviceUrl, so this is
the second lock: a bug in validation still cannot send the token to an
attacker's host.

Outbound text is screened by egress_guard.scan(). Only `secret.*` findings
withhold a reply (see screen_reply for why PII/identity findings do not, and
why a guard that cannot run withholds instead of sending unscreened).

stdlib only (http.server + urllib), same no-SDK ethos as the SMS channel.

Pre-auth hardening (ultron P2-1/P2-2/P3-3, 2026-10-21): at most 32 concurrent
connections (an over-cap connection is closed in the accept loop, no thread),
a 15 s whole-request deadline plus a 5 s per-read timeout, an exclusive bind
(no SO_REUSEADDR, SO_EXCLUSIVEADDRUSE on Windows), no Server header, and every
reject / drop / handler-error log line throttled to one per window.

Limits (v1): reply-only (no proactive messages / broadcast), text only
(attachments and cards are dropped), converse mode refuses over text as on
every other text channel.
"""
from __future__ import annotations

import collections
import html
import json
import logging
import re
import socket
import sys
import threading
import time
import unicodedata
import urllib.parse
from dataclasses import dataclass
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import TYPE_CHECKING, Callable, Iterable, Optional, Tuple

from .botframework_auth import (
    AuthError,
    BotFrameworkAuthenticator,
    BotTokenClient,
    Fetcher,
    JwksCache,
    TokenError,
    default_fetcher,
    normalize_guid,
)

if TYPE_CHECKING:  # keeps the audio stack out of imports (and out of the tests)
    from .orchestrator import Orchestrator

log = logging.getLogger("jarvis_voice.teams_channel")

MAX_BODY_BYTES = 64 * 1024
MAX_INBOUND_CHARS = 4000
MAX_REPLY_CHARS = 4000
DEFAULT_SERVICE_URL_HOSTS: Tuple[str, ...] = ("smba.trafficmanager.net",)
DEFAULT_PATH = "/api/teams"
DEFAULT_PORT = 8771
RATE_PER_MIN = 20
DEDUPE_SIZE = 1024
MAX_CONNECTIONS = 32        # one user ~ one request per message; 32 is generous
REQUEST_DEADLINE_S = 15.0   # whole request, accept to close (slowloris bound)
SOCKET_TIMEOUT_S = 5.0      # per recv
LOG_WINDOW_S = 60.0         # at most one reject/drop line per bucket per window
NOT_FOUND_LOG_WINDOW_S = 10.0
_LOOPBACK = ("127.0.0.1", "localhost", "::1")

# Seton Hall's tenant (issuer of login.microsoftonline.com/shu.edu/v2.0/.well-known/
# openid-configuration, fetched by ANVIL 2026-10-21). Refused because university
# admins can reset the account that controls JARVIS, and eDiscovery would hold Class A replies.
REFUSED_TENANT_IDS = frozenset({"51f07c22-53b7-44df-b97c-a13261d71075"})
# Kenneth overrode the refusal on 2026-10-21 ("run it through shu for now"). The
# override is opt-in per tenant: this env var must hold the SAME GUID as
# teams.tenant_id, so a typo or a stray config can never route to a refused
# tenant by accident. Unset = refused, exactly as before.
ACCEPT_REFUSED_TENANT_ENV = "JARVIS_TEAMS_ACCEPT_REFUSED_TENANT"

WITHHELD_CREDENTIAL = "Reply withheld: it contained a credential pattern. Check the box."
WITHHELD_GUARD_DOWN = (
    "Reply withheld: the egress guard could not run, so the reply was not "
    "screened. Check the box."
)
TEXT_ONLY_REPLY = "Text only over Teams for now. Attachments and cards are ignored."
ERROR_REPLY = "Tripped on that one. Check the log."
_TRUNCATION_NOTE = "\n[cut at 4000 chars; the full answer is on the box]"

ScanFn = Callable[[str], object]


# ---------------------------------------------------------------------------
# Inbound text sanitizer
# ---------------------------------------------------------------------------

# Teams mention markup: <at>Name</at> (the bot's own @mention in personal chat).
_AT_RE = re.compile(r"<at\b[^<>]{0,200}>.{0,400}?</at\s*>", re.IGNORECASE | re.DOTALL)
_BR_RE = re.compile(r"<br\s*/?>", re.IGNORECASE)
# Simple formatting tags Teams wraps rich text in. Only these are stripped, so
# a literal "a < b > c" in plain text survives.
_FMT_TAG_RE = re.compile(
    r"</?(?:p|b|i|u|s|em|strong|strike|span|div|code|pre|blockquote|ul|ol|li|h[1-6])"
    r"(?:\s[^<>]{0,200})?/?>",
    re.IGNORECASE,
)
_SPACE_RUN_RE = re.compile(r"[ \t]{2,}")
_BLANK_RUN_RE = re.compile(r"\n{3,}")
# Cc controls, Cf format chars (bidi embeddings/overrides/isolates/marks,
# zero-width, BOM, soft hyphen, tag chars), surrogates, private use, unassigned.
_DROP_CATEGORIES = frozenset({"Cc", "Cf", "Cs", "Co", "Cn"})


def sanitize_inbound_text(raw: object, max_chars: int = MAX_INBOUND_CHARS) -> str:
    """Untrusted Teams text -> plain text for the orchestrator.

    Strip <at> mentions and simple formatting tags, unescape entities, NFKC,
    drop control/format/bidi characters (category-based, so isolates
    U+2066-2069 and marks U+200E/F go too), collapse whitespace, cap length.
    Attachments never reach here: only activity.text is read.
    """
    if not isinstance(raw, str):
        return ""
    t = raw[: max_chars * 4]  # bound the regex work before anything else
    t = _AT_RE.sub(" ", t)
    t = _BR_RE.sub("\n", t)
    t = _FMT_TAG_RE.sub("", t)
    t = html.unescape(t)
    t = unicodedata.normalize("NFKC", t)
    t = (t.replace("\r\n", "\n").replace("\r", "\n")
          .replace(" ", "\n").replace(" ", "\n"))
    t = "".join(
        ch for ch in t
        if ch in "\n\t" or unicodedata.category(ch) not in _DROP_CATEGORIES
    )
    t = _SPACE_RUN_RE.sub(" ", t)
    t = _BLANK_RUN_RE.sub("\n\n", t)
    t = "\n".join(line.strip() for line in t.split("\n")).strip()
    return t[:max_chars]


# ---------------------------------------------------------------------------
# Outbound screening
# ---------------------------------------------------------------------------


def screen_reply(text: str, scan_fn: ScanFn) -> Tuple[str, str]:
    """Return (text_to_send, outcome). outcome: clean | credential | degraded | disabled.

    Only `secret.*` findings withhold. The guard also blocks on identity terms
    ("jarvis", "auctus"), PII and operator paths, because it was written for
    third-party egress. Here the recipient is Kenneth, in his own tenant, and
    nearly every JARVIS reply names one of those things; honouring them would
    withhold every reply. A credential is different: it must never land in M365
    retention, so it withholds.

    Degraded (node missing, shim error, timeout, guard.* internal finding):
    withhold and say so. The channel stays usable (Kenneth gets a message
    telling him to look at the box) and nothing unscreened leaves. Sending
    unscreened "with a loud log" was rejected: the log is on the box, the
    credential would already be in Microsoft's retention.
    Disabled (JARVIS_EGRESS_GUARD=off): send. That is the operator's explicit
    kill switch and egress_guard logs it loudly itself.
    """
    try:
        v = scan_fn(text)
    except Exception:  # noqa: BLE001 - a guard that throws is a guard that did not run
        log.error("teams egress screen raised; withholding reply.")
        return WITHHELD_GUARD_DOWN, "degraded"
    if getattr(v, "disabled", False):
        return text, "disabled"
    if getattr(v, "degraded", False):
        return WITHHELD_GUARD_DOWN, "degraded"
    findings = getattr(v, "findings", None) or []
    rules = [str(f.get("rule", "")) for f in findings if isinstance(f, dict)]
    if any(r.startswith("secret.") for r in rules):
        return WITHHELD_CREDENTIAL, "credential"
    if any(r.startswith("guard.") for r in rules):
        return WITHHELD_GUARD_DOWN, "degraded"
    if not getattr(v, "ok", True) and not rules:
        return WITHHELD_GUARD_DOWN, "degraded"
    return text, "clean"


def _default_scan(text: str) -> object:
    from .egress_guard import scan  # lazy: node shim, only needed at reply time
    return scan(text)


def _cap_reply(text: str) -> str:
    if len(text) <= MAX_REPLY_CHARS:
        return text
    return text[: MAX_REPLY_CHARS - len(_TRUNCATION_NOTE)] + _TRUNCATION_NOTE


# ---------------------------------------------------------------------------
# Small validators
# ---------------------------------------------------------------------------


def _printable_ascii(s: str) -> bool:
    return all(0x21 <= ord(c) <= 0x7E for c in s)


def _safe_id(v: object, max_len: int = 512) -> Optional[str]:
    if isinstance(v, str) and 0 < len(v) <= max_len and _printable_ascii(v):
        return v
    return None


def _normalize_path(path: str) -> str:
    p = (path or "").strip()
    if (not p.startswith("/") or len(p) > 128 or not _printable_ascii(p)
            or any(c in p for c in "?#%\\")):
        return ""
    if len(p) > 1:
        p = p.rstrip("/")
    return p


def _log_safe(s: object, n: int = 80) -> str:
    text = str(s)[:n]
    return "".join(c if 0x20 <= ord(c) <= 0x7E else "?" for c in text)


@dataclass(frozen=True)
class _Job:
    service_url: str
    conversation_id: str
    activity_id: str
    text: str
    has_attachments: bool


def _tenant_key(value: object) -> str:
    """Case- and brace-insensitive form of a tenant id, for the refusal list only."""
    return str(value or "").strip().strip("{}").strip().lower()


# ---------------------------------------------------------------------------
# Listener: bounded, deadline-enforced, exclusive bind
# ---------------------------------------------------------------------------


def _hard_close(request: socket.socket) -> None:
    # Unblocks a handler stuck in recv(): the read returns EOF and the thread ends.
    try:
        request.shutdown(socket.SHUT_RDWR)
    except OSError:
        pass


class _CappedServer(ThreadingHTTPServer):
    """ThreadingHTTPServer with a connection cap and a whole-request deadline.

    Everything reaching it comes from 127.0.0.1 (tailscaled), so per-IP limits
    are impossible here; the cap is global. Over cap, the connection is closed
    in the accept loop and no handler thread is started.
    """

    daemon_threads = True
    allow_reuse_address = False  # P3-3: another local process must not share the port
    request_queue_size = 16

    def __init__(self, server_address, handler, *, max_connections: int,
                 deadline_s: float, on_refused: Callable[[], None],
                 on_error: Callable[[BaseException], None]) -> None:
        self._slots = threading.BoundedSemaphore(max_connections)
        self._max = max_connections
        self._deadline_s = float(deadline_s)
        self._on_refused = on_refused
        self._on_error = on_error
        self._active_lock = threading.Lock()
        self.active = 0
        super().__init__(server_address, handler)

    def server_bind(self) -> None:
        if hasattr(socket, "SO_EXCLUSIVEADDRUSE"):  # Windows
            self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
        super().server_bind()

    def _release(self) -> None:
        with self._active_lock:
            self.active -= 1
        self._slots.release()

    def process_request(self, request, client_address) -> None:  # noqa: ANN001
        if not self._slots.acquire(blocking=False):
            self.shutdown_request(request)  # over cap: closed here, no thread
            self._on_refused()
            return
        with self._active_lock:
            self.active += 1
        try:
            super().process_request(request, client_address)
        except BaseException:
            self._release()
            raise

    def process_request_thread(self, request, client_address) -> None:  # noqa: ANN001
        timer = threading.Timer(self._deadline_s, _hard_close, args=(request,))
        timer.daemon = True
        timer.name = "teams-deadline"
        timer.start()
        try:
            super().process_request_thread(request, client_address)
        finally:
            timer.cancel()
            self._release()

    def handle_error(self, request, client_address) -> None:  # noqa: ANN001
        # Stock handle_error prints a traceback to stderr per failing
        # connection; on an internet listener that is an unthrottled log.
        self._on_error(sys.exc_info()[1] or RuntimeError("unknown"))


# ---------------------------------------------------------------------------
# Channel
# ---------------------------------------------------------------------------


class TeamsChannel:
    """Teams bridge for the JARVIS orchestrator.

    Parameters
    ----------
    app_id, app_password
        The bot's Entra app registration (single-tenant). The app id is the JWT
        audience; the password mints the outbound token. Both required.
    tenant_id
        Kenneth's tenant GUID. Inbound activities must carry it twice
        (conversation.tenantId and channelData.tenant.id); it also scopes the
        token endpoint.
    allowed_aad_object_ids
        Entra object ids allowed to talk to JARVIS. Empty = refuse to start.
    service_url_hosts
        Exact hosts the bot token may be sent to. Default smba.trafficmanager.net.
    host, port, path
        Loopback bind and the single path that answers. Non-loopback hosts are
        refused. The path must match what Tailscale Funnel forwards.
    fetcher, scan_fn, clock, jwks, rate_per_min, max_connections,
    request_deadline_s, read_timeout_s
        Injection seams for tests; production uses the defaults.
    """

    def __init__(
        self,
        *,
        app_id: str,
        app_password: str,
        tenant_id: str,
        allowed_aad_object_ids: Iterable[str],
        orchestrator: "Orchestrator",
        service_url_hosts: Iterable[str] = DEFAULT_SERVICE_URL_HOSTS,
        host: str = "127.0.0.1",
        port: int = DEFAULT_PORT,
        path: str = DEFAULT_PATH,
        fetcher: Optional[Fetcher] = None,
        scan_fn: Optional[ScanFn] = None,
        clock: Callable[[], float] = time.time,
        jwks: Optional[JwksCache] = None,
        rate_per_min: int = RATE_PER_MIN,
        dedupe_size: int = DEDUPE_SIZE,
        max_connections: int = MAX_CONNECTIONS,
        request_deadline_s: float = REQUEST_DEADLINE_S,
        read_timeout_s: float = SOCKET_TIMEOUT_S,
        accept_refused_tenant: str = "",
    ) -> None:
        self.app_id = (app_id or "").strip()
        self._tenant_raw_key = _tenant_key(tenant_id)
        self.tenant_id = normalize_guid(tenant_id)
        self._accept_refused = normalize_guid(accept_refused_tenant or "")
        self.allowed = frozenset(
            g for g in (normalize_guid(str(x)) for x in (allowed_aad_object_ids or [])) if g
        )
        self.service_url_hosts = frozenset(
            str(h).strip().lower() for h in (service_url_hosts or []) if str(h).strip()
        )
        self.orchestrator = orchestrator
        self.host = host
        self.port = int(port)
        self.path = _normalize_path(path)
        self._paths = frozenset({self.path, self.path + "/"}) if self.path else frozenset()
        self._fetch: Fetcher = fetcher or default_fetcher()
        self._scan: ScanFn = scan_fn or _default_scan
        self._clock = clock
        self._rate_per_min = max(1, int(rate_per_min))
        self._dedupe_size = max(16, int(dedupe_size))
        self._max_connections = max(1, int(max_connections))
        self._deadline_s = max(0.1, float(request_deadline_s))
        self._read_timeout_s = max(0.1, float(read_timeout_s))

        self._auth: Optional[BotFrameworkAuthenticator] = None
        self._tokens: Optional[BotTokenClient] = None
        if self.app_id:
            self._auth = BotFrameworkAuthenticator(
                self.app_id, jwks or JwksCache(self._fetch, clock=clock), clock=clock,
            )
        password = (app_password or "").strip()
        if self.app_id and password and self.tenant_id:
            self._tokens = BotTokenClient(
                tenant_id=self.tenant_id, app_id=self.app_id, app_password=password,
                fetcher=self._fetch, clock=clock,
            )

        self._state_lock = threading.Lock()
        self._seen: "collections.OrderedDict[str, None]" = collections.OrderedDict()
        self._processed: "collections.deque[float]" = collections.deque()
        self._last_log: dict = {}
        self._suppressed: "collections.Counter[str]" = collections.Counter()
        self.stats: "collections.Counter[str]" = collections.Counter()
        self._server: Optional[_CappedServer] = None
        self._thread: Optional[threading.Thread] = None

    def __repr__(self) -> str:
        return (f"TeamsChannel(host={self.host}, port={self.port}, path={self.path}, "
                f"allowlist={len(self.allowed)})")

    # ------------------------------------------------------------------
    # Lifecycle
    # ------------------------------------------------------------------

    def _refusal(self) -> Optional[str]:
        if self._tenant_raw_key in REFUSED_TENANT_IDS or self.tenant_id in REFUSED_TENANT_IDS:
            overridden = (
                bool(self._accept_refused)
                and self.tenant_id
                and self._accept_refused == self.tenant_id
            )
            if not overridden:
                return ("teams.tenant_id is the Seton Hall tenant; refused (its admins can "
                        "reset the account, and eDiscovery would hold the replies). Use a "
                        f"tenant you own, or set {ACCEPT_REFUSED_TENANT_ENV} to this exact GUID")
        if self.host not in _LOOPBACK:
            return f"refusing non-loopback bind {self.host!r}; keep teams.host on 127.0.0.1"
        if not self.app_id or self._auth is None:
            return "no app id (JWT audience unknown, cannot validate inbound)"
        if self._tokens is None:
            return "no app password or no valid tenant_id GUID (cannot mint reply tokens)"
        if not self.tenant_id:
            return "teams.tenant_id is not a GUID"
        if not self.allowed:
            return "teams.allowed_aad_object_ids is empty (nobody could talk to it)"
        if not self.service_url_hosts:
            return "teams.service_url_hosts is empty (replies could go nowhere safe)"
        if not self.path:
            return "teams.path is invalid (must start with / and be plain ASCII)"
        return None

    def start(self) -> bool:
        if self._thread is not None and self._thread.is_alive():
            return True
        why = self._refusal()
        if why:
            log.error("Teams channel NOT starting: %s. Refusing to run fail-open.", why)
            return False
        handler = self._make_handler()
        try:
            self._server = _CappedServer(
                (self.host, self.port), handler,
                max_connections=self._max_connections, deadline_s=self._deadline_s,
                on_refused=self._note_cap, on_error=self._note_handler_error,
            )
        except OSError:
            log.exception("Teams channel could not bind %s:%d.", self.host, self.port)
            self._server = None
            return False
        self._thread = threading.Thread(
            target=self._server.serve_forever, name="teams-webhook", daemon=True,
        )
        self._thread.start()
        log.info(
            "Teams channel listening on %s:%d (path=%s, allowlist=%d, reply hosts=%s).",
            self.host, self.bound_port, self.path, len(self.allowed),
            ",".join(sorted(self.service_url_hosts)),
        )
        return True

    def stop(self) -> None:
        if self._server is not None:
            try:
                self._server.shutdown()
                self._server.server_close()
            except Exception:
                log.exception("Teams channel shutdown failed.")
            self._server = None
        self._thread = None

    @property
    def bound_port(self) -> int:
        if self._server is not None:
            return int(self._server.server_address[1])
        return self.port

    # ------------------------------------------------------------------
    # HTTP handler
    # ------------------------------------------------------------------

    def _make_handler(self):
        channel = self

        class _Handler(BaseHTTPRequestHandler):
            # HTTP/1.0 (the default): one request per connection, no keep-alive pinning.
            server_version = ""
            sys_version = ""
            timeout = channel._read_timeout_s  # per recv; the server adds the whole-request deadline
            # stdlib's default error page names http.server; keep error bodies generic.
            error_message_format = "%(code)d\n"
            error_content_type = "text/plain; charset=utf-8"

            def log_message(self, fmt, *args):  # noqa: ANN001
                return

            def send_response(self, code, message=None):  # noqa: ANN001
                # P3-2: no Server header at all (stock send_response always adds one).
                self.log_request(code)
                self.send_response_only(code, message)
                self.send_header("Date", self.date_time_string())

            def _respond(self, code: int, text: str = "") -> None:
                payload = text.encode("utf-8")
                self.send_response(code)
                self.send_header("Content-Type", "text/plain; charset=utf-8")
                self.send_header("Content-Length", str(len(payload)))
                self.end_headers()
                try:
                    if payload:
                        self.wfile.write(payload)
                except Exception:
                    pass

            def _route_ok(self) -> bool:
                route = self.path.split("?", 1)[0]
                if route in channel._paths:
                    return True
                channel._note_404(route)
                self._respond(404, "not found")
                return False

            def do_GET(self):  # noqa: N802
                # Health check for the tailnet test. Says nothing about what it is.
                if self._route_ok():
                    self._respond(200, "ok")

            def do_POST(self):  # noqa: N802
                if not self._route_ok():
                    return
                # Gate 1: size, from headers only, before reading anything.
                if "chunked" in (self.headers.get("Transfer-Encoding") or "").lower():
                    channel._count("reject_chunked")
                    self._respond(411, "length required")
                    return
                cl = self.headers.get_all("Content-Length") or []
                if len(cl) != 1:
                    channel._count("reject_no_length")
                    self._respond(411, "length required")
                    return
                if not re.fullmatch(r"[0-9]{1,9}", cl[0].strip()):
                    channel._count("reject_bad_length")
                    self._respond(400, "bad request")
                    return
                length = int(cl[0].strip())
                if length > MAX_BODY_BYTES:
                    channel._count("reject_oversize")
                    self._respond(413, "too large")
                    return
                if length == 0:
                    channel._count("reject_empty")
                    self._respond(400, "bad request")
                    return
                ctype = (self.headers.get("Content-Type") or "").split(";", 1)[0].strip().lower()
                if ctype != "application/json":
                    channel._count("reject_content_type")
                    self._respond(415, "unsupported media type")
                    return
                try:
                    raw = self.rfile.read(length)
                except Exception:
                    channel._count("reject_read")
                    return
                if len(raw) != length:
                    channel._count("reject_short_body")
                    self._respond(400, "bad request")
                    return
                try:
                    activity = json.loads(raw.decode("utf-8"))
                except (ValueError, UnicodeDecodeError, RecursionError):
                    # RecursionError: a deeply nested body ("[[[[..."), P3-1.
                    channel._count("reject_json")
                    self._respond(400, "bad request")
                    return
                if not isinstance(activity, dict):
                    channel._count("reject_json")
                    self._respond(400, "bad request")
                    return

                # Gate 2: authenticity.
                auths = self.headers.get_all("Authorization") or []
                try:
                    if len(auths) != 1:
                        raise AuthError(401, "authorization_header_count")
                    channel._auth.authenticate(auths[0], activity)  # type: ignore[union-attr]
                except AuthError as e:
                    channel._note_reject(e.reason, e.status)
                    self._respond(e.status, "unauthorized" if e.status == 401 else "forbidden")
                    return
                except Exception:
                    channel._note_auth_error()
                    self._respond(401, "unauthorized")
                    return

                # Gates 3 + 4 decide; the answer is 200 either way.
                job = channel._admit(activity)
                self._respond(200)
                if job is not None:
                    channel._dispatch_async(job)

        return _Handler

    # -- throttled logging (P2-2) ---------------------------------------
    # Anything an unauthenticated caller can trigger writes at most one line
    # per bucket per window; the line carries how many were suppressed. A
    # flood can no longer rotate jarvis.log (2 MB x 4) out from under JARVIS.

    def _throttle(self, bucket: str, window: float = LOG_WINDOW_S) -> Optional[int]:
        """None = stay quiet. Else the number of events suppressed since the last line."""
        now = self._clock()
        with self._state_lock:
            last = self._last_log.get(bucket)
            if last is not None and now - last < window:
                self._suppressed[bucket] += 1
                return None
            self._last_log[bucket] = now
            return self._suppressed.pop(bucket, 0)

    def _note_404(self, route: str) -> None:
        self._count("not_found")
        n = self._throttle("404", NOT_FOUND_LOG_WINDOW_S)
        if n is None:
            return
        log.info("Teams 404 path=%s (listener path is %s; %d more since the last line).",
                 _log_safe(route), self.path, n)

    def _note_reject(self, reason: str, status: int) -> None:
        self._count("auth_" + reason)
        n = self._throttle("reject")
        if n is None:
            return
        with self._state_lock:
            totals = {k: v for k, v in sorted(self.stats.items()) if k.startswith("auth_")}
        log.warning("Teams rejected (latest %s, %d; %d more since the last line): totals %s",
                    _log_safe(reason, 60), int(status), n, totals)

    def _note_auth_error(self) -> None:
        self._count("auth_error")
        n = self._throttle("auth_error")
        if n is None:
            return
        log.error("Teams auth raised; rejecting (%d more since the last line).", n, exc_info=True)

    def _note_cap(self) -> None:
        self._count("conn_refused_cap")
        n = self._throttle("cap")
        if n is None:
            return
        log.warning("Teams connection cap (%d) hit; refused a connection (%d more since the "
                    "last line).", self._max_connections, n)

    def _note_handler_error(self, exc: BaseException) -> None:
        self._count("handler_error")
        n = self._throttle("handler_error")
        if n is None:
            return
        log.warning("Teams handler error: %s (%d more since the last line).",
                    type(exc).__name__, n)

    def _count(self, key: str) -> None:
        with self._state_lock:
            self.stats[key] += 1

    # ------------------------------------------------------------------
    # Gates 3 + 4
    # ------------------------------------------------------------------

    def _drop(self, reason: str, extra: str = "") -> None:
        self._count("drop_" + reason)
        n = self._throttle("drop_" + reason)  # reasons are a fixed set, so buckets are bounded
        if n is None:
            return None
        # Never the message text.
        log.info("Teams drop: %s%s (%d more since the last line)", reason,
                 (" " + extra) if extra else "", n)
        return None

    def _admit(self, activity: dict) -> Optional[_Job]:
        atype = activity.get("type")
        if atype != "message":
            self._count("ignored_type")
            n = self._throttle("ignored_type")
            if n is not None:
                log.info("Teams ignored activity type=%s (%d more since the last line).",
                         _log_safe(atype, 40), n)
            return None
        conv = activity.get("conversation") if isinstance(activity.get("conversation"), dict) else {}
        if conv.get("conversationType") != "personal":
            return self._drop("not_personal")
        if normalize_guid(str(conv.get("tenantId") or "")) != self.tenant_id:
            return self._drop("tenant")
        cd = activity.get("channelData") if isinstance(activity.get("channelData"), dict) else {}
        cd_tenant = cd.get("tenant") if isinstance(cd.get("tenant"), dict) else {}
        if normalize_guid(str(cd_tenant.get("id") or "")) != self.tenant_id:
            return self._drop("tenant")
        frm = activity.get("from") if isinstance(activity.get("from"), dict) else {}
        sender = normalize_guid(str(frm.get("aadObjectId") or ""))
        if sender not in self.allowed:
            # The object id is an identifier, not content; logging it is what
            # lets Kenneth fix a wrong allowlist entry during setup.
            return self._drop("sender", f"aadObjectId={sender or '?'}")
        service_url = activity.get("serviceUrl")
        if not self._service_url_ok(service_url):
            if self._throttle("service_url") is not None:
                try:
                    host = urllib.parse.urlsplit(service_url).netloc if isinstance(service_url, str) else "?"
                except ValueError:
                    host = "?"
                log.error("Teams serviceUrl host %s is not in teams.service_url_hosts; "
                          "no reply will be sent to it.", _log_safe(host))
            return self._drop("service_url_host")
        conv_id = _safe_id(conv.get("id"))
        act_id = _safe_id(activity.get("id"))
        if conv_id is None or act_id is None:
            return self._drop("bad_ids")

        now = self._clock()
        with self._state_lock:
            if act_id in self._seen:
                self._seen.move_to_end(act_id)
                dup = True
            else:
                dup = False
                self._seen[act_id] = None
                while len(self._seen) > self._dedupe_size:
                    self._seen.popitem(last=False)
            if not dup:
                while self._processed and now - self._processed[0] >= 60:
                    self._processed.popleft()
                over = len(self._processed) >= self._rate_per_min
                if not over:
                    self._processed.append(now)
        if dup:
            return self._drop("duplicate")
        if over:
            return self._drop("rate_cap")

        text = sanitize_inbound_text(activity.get("text"))
        attachments = activity.get("attachments")
        self._count("accepted")
        return _Job(
            service_url=service_url,  # type: ignore[arg-type]
            conversation_id=conv_id,
            activity_id=act_id,
            text=text,
            has_attachments=bool(attachments),
        )

    def _service_url_ok(self, url: object) -> bool:
        if not isinstance(url, str) or not url or len(url) > 512:
            return False
        if not _printable_ascii(url) or any(c in url for c in "?#@\\"):
            return False
        parts = urllib.parse.urlsplit(url)
        return parts.scheme == "https" and parts.netloc.lower() in self.service_url_hosts

    # ------------------------------------------------------------------
    # Worker
    # ------------------------------------------------------------------

    def _dispatch_async(self, job: _Job) -> None:
        def responder(reply: str) -> None:
            try:
                if reply:
                    self._send_text(job, reply)
            except Exception:
                log.exception("Teams responder send failed.")

        def work() -> None:
            if not job.text:
                if job.has_attachments:
                    self._send_text(job, TEXT_ONLY_REPLY)
                else:
                    self._count("drop_empty_text")
                return
            log.info("teams <- (%d chars)", len(job.text))
            self._post_activity(job, {"type": "typing"})
            try:
                # "teams", not "text": lets the orchestrator apply a remote-channel
                # floor (ultron P1-1). Every orchestrator check today is == / != "voice".
                result = self.orchestrator.handle(
                    job.text, channel="teams", text_responder=responder,
                )
            except Exception:
                log.exception("Orchestrator failed on Teams message.")
                self._send_text(job, ERROR_REPLY)
                return
            reply = _format_reply(result)
            if reply:
                self._send_text(job, reply)

        threading.Thread(target=work, name="teams-work", daemon=True).start()

    # ------------------------------------------------------------------
    # Outbound (Bot Connector REST)
    # ------------------------------------------------------------------

    def _send_text(self, job: _Job, text: str) -> bool:
        capped = _cap_reply(text)
        to_send, outcome = screen_reply(capped, self._scan)
        self._count("egress_" + outcome)
        if outcome == "credential":
            log.error("Teams reply withheld: egress guard found a credential pattern.")
        elif outcome == "degraded":
            log.error("Teams reply withheld: egress guard degraded or unavailable.")
        ok = self._post_activity(job, {
            "type": "message",
            "text": to_send,
            "textFormat": "plain",
            "replyToId": job.activity_id,
        })
        if ok:
            log.info("teams -> (%d chars, %s)", len(to_send), outcome)
        return ok

    def _reply_url(self, job: _Job) -> str:
        base = job.service_url if job.service_url.endswith("/") else job.service_url + "/"
        return (base + "v3/conversations/" + urllib.parse.quote(job.conversation_id, safe="")
                + "/activities/" + urllib.parse.quote(job.activity_id, safe=""))

    def _post_activity(self, job: _Job, payload: dict) -> bool:
        # Second lock on the token: re-checked here, before a token is fetched.
        if not self._service_url_ok(job.service_url):
            self._count("send_blocked_host")
            log.error("Teams send blocked: serviceUrl host not allowlisted.")
            return False
        if self._tokens is None:
            return False
        url = self._reply_url(job)
        body = json.dumps(payload).encode("utf-8")
        for attempt in (0, 1):
            try:
                token = self._tokens.get_token(force=attempt == 1)
            except TokenError as e:
                self._count("send_token_error")
                log.error("Teams reply token: %s", e)
                return False
            try:
                status, _ = self._fetch(
                    "POST", url,
                    {"Authorization": "Bearer " + token, "Content-Type": "application/json"},
                    body, 15.0,
                )
            except Exception as e:  # noqa: BLE001
                self._count("send_transport_error")
                log.error("Teams reply transport failed: %s", type(e).__name__)
                return False
            if 200 <= status < 300:
                self._count("send_ok")
                return True
            if status == 401 and attempt == 0:
                self._count("send_401_retry")
                log.warning("Teams reply got 401; refreshing the token once.")
                continue
            self._count("send_http_error")
            log.warning("Teams reply HTTP %d.", status)
            return False
        return False


def _format_reply(result) -> Optional[str]:
    """Pick the user-visible reply from an OrchestratorResult (spoken first,
    then a voice-out script). Mirrors the other channels' selection."""
    if getattr(result, "spoken", ""):
        return result.spoken
    detail = getattr(result, "detail", None) or {}
    if isinstance(detail, dict) and isinstance(detail.get("script"), str):
        return detail["script"]
    return None


def remote_floor_present(orchestrator: object) -> bool:
    """True only if the orchestrator's module classifies 'teams' as remote and
    'voice' as local, i.e. os/forge/remote-floor is applied. Fails closed."""
    import sys as _sys
    mod = _sys.modules.get(type(orchestrator).__module__)
    fn = getattr(mod, "_is_remote", None)
    tools = getattr(mod, "_REMOTE_AGENT_TOOLS", "")
    deny = getattr(mod, "_REMOTE_DENY", ())
    try:
        return (
            callable(fn) and fn("teams") is True and fn("voice") is False
            and isinstance(tools, str) and "Bash" not in tools.split()
            and "Bash" in deny and "WebFetch" in deny
        )
    except Exception:
        return False


def build_from_env(
    app_id_env: str,
    app_password_env: str,
    tenant_id: str,
    allowed_aad_object_ids: Iterable[str],
    orchestrator: "Orchestrator",
    *,
    service_url_hosts: Iterable[str] = DEFAULT_SERVICE_URL_HOSTS,
    host: str = "127.0.0.1",
    port: int = DEFAULT_PORT,
    path: str = DEFAULT_PATH,
    require_remote_floor: bool = True,
) -> Optional[TeamsChannel]:
    """Return a TeamsChannel if the bot credentials are in env; else None.

    Both variables are popped from os.environ once read (ultron P2-3): every
    agent and app_bridge child is spawned with the daemon's environment, and an
    injected agent that can run `env` must not get the bot secret. Nothing else
    reads them; a restart re-reads .env.

    Interlock (P1-1): the channel is not built unless the orchestrator it feeds
    carries the remote-channel capability floor (os/forge/remote-floor). A Teams
    message must never reach agent dispatch with Bash. Tests that use a stub
    orchestrator pass require_remote_floor=False.
    """
    import os
    app_id = (os.environ.pop(app_id_env, None) or "").strip()
    password = (os.environ.pop(app_password_env, None) or "").strip()
    accept_refused = (os.environ.pop(ACCEPT_REFUSED_TENANT_ENV, None) or "").strip()
    if not app_id or not password:
        log.warning(
            "Teams enabled but %s / %s not both set in env; channel not built.",
            app_id_env, app_password_env,
        )
        return None
    if require_remote_floor and not remote_floor_present(orchestrator):
        log.error(
            "Teams channel NOT built: the orchestrator has no remote-channel capability "
            "floor (apply os/forge/remote-floor first). A Teams message would reach Bash."
        )
        return None
    if accept_refused:
        log.warning(
            "Teams: %s is set; a refused tenant is accepted if it matches teams.tenant_id "
            "exactly (Kenneth override 2026-10-21).", ACCEPT_REFUSED_TENANT_ENV,
        )
    return TeamsChannel(
        accept_refused_tenant=accept_refused,
        app_id=app_id,
        app_password=password,
        tenant_id=tenant_id,
        allowed_aad_object_ids=list(allowed_aad_object_ids or []),
        orchestrator=orchestrator,
        service_url_hosts=list(service_url_hosts or []),
        host=host,
        port=port,
        path=path,
    )
