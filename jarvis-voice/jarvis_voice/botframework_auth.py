"""Bot Framework authentication, stdlib only.

Two directions, two mechanisms:

  Inbound (Bot Connector -> us): every POST carries `Authorization: Bearer <JWT>`
  signed RS256 by a key published at Microsoft's OpenID metadata document.
  `BotFrameworkAuthenticator` runs every check Microsoft documents for that
  path (learn.microsoft.com/azure/bot-service/rest-api/
  bot-framework-rest-connector-authentication): Bearer scheme, alg == RS256,
  iss, aud, nbf/exp with 300 s skew, signature against the published key, the
  serviceUrl claim bound to the activity, and the key's endorsements bound to
  the activity's channelId. There is no switch to turn any of it off.

  Outbound (us -> Bot Connector): a single-tenant client-credentials token from
  Entra ID. `BotTokenClient` caches it in memory only, until 300 s before it
  expires, and never logs it.

Why stdlib and not PyJWT: the jarvis-voice venv has neither `PyJWT` nor
`cryptography`, and adding them is a new supply chain for ultron to clear. This
module only ever VERIFIES, with public keys, so the RSA it needs is one modular
exponentiation plus a byte comparison. That is small enough to own.

RS256 verify (RFC 8017 8.2.2, RSASSA-PKCS1-v1_5-VERIFY):
  1. len(signature) must equal the modulus length k.
  2. s = OS2IP(signature); s must be < n.
  3. m = s^e mod n; EM = I2OSP(m, k).
  4. EM' = EMSA-PKCS1-v1_5-ENCODE(SHA-256(signing input), k), built from scratch.
  5. Compare EM and EM' as whole blocks with hmac.compare_digest.
Nothing is ever parsed out of EM. Parsing the decrypted block (finding the
0x00 separator, reading the DigestInfo) is the root of the Bleichenbacher-2006
forgery class; re-encoding and comparing the whole block makes that class
unrepresentable. Keys are required to be >= 2048 bits with e == 65537. All
inputs are public, so there is no timing secret to protect; compare_digest is
used anyway so the comparison is never the thing an audit has to think about.

HTTP is injected (`Fetcher`) so the test suite runs offline. The default
fetcher refuses redirects: urllib's stock redirect handler re-sends the
Authorization header to the redirect target on a 301/302/303, which would hand
the bot token to whatever host a compromised or spoofed endpoint points at.
"""
from __future__ import annotations

import base64
import hashlib
import hmac
import json
import logging
import re
import ssl
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from typing import Callable, Dict, FrozenSet, Optional, Tuple

log = logging.getLogger("jarvis_voice.botframework_auth")

# ---------------------------------------------------------------------------
# Constants. Hardcoded on purpose: none of these is configuration.
# ---------------------------------------------------------------------------

OPENID_CONFIG_URL = "https://login.botframework.com/v1/.well-known/openidconfiguration"
# The jwks_uri the metadata document points at must live on this host, over
# https. Pinned so a tampered metadata response cannot redirect key loading.
JWKS_HOST = "login.botframework.com"
EXPECTED_ISSUER = "https://api.botframework.com"
EXPECTED_ALG = "RS256"

TOKEN_URL_TEMPLATE = "https://login.microsoftonline.com/{tenant}/oauth2/v2.0/token"
TOKEN_SCOPE = "https://api.botframework.com/.default"

CLOCK_SKEW_S = 300
JWKS_MAX_AGE_S = 24 * 3600          # scheduled refresh: at least once per 24 h
JWKS_MIN_FORCED_INTERVAL_S = 300    # unknown-kid refresh: at most once per 5 min
JWKS_HARD_EXPIRY_S = 72 * 3600      # keys older than this are dropped if refresh keeps failing
TOKEN_REFRESH_MARGIN_S = 300

MIN_RSA_BITS = 2048
REQUIRED_RSA_E = 65537
MAX_TOKEN_CHARS = 8192
MAX_RESPONSE_BYTES = 1024 * 1024

# DER prefix of DigestInfo for SHA-256 (RFC 8017 9.2, note 1).
_SHA256_DIGESTINFO_PREFIX = bytes.fromhex("3031300d060960864801650304020105000420")

_B64URL_RE = re.compile(r"^[A-Za-z0-9_-]*$")
_GUID_RE = re.compile(r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$")


# ---------------------------------------------------------------------------
# HTTP seam
# ---------------------------------------------------------------------------

# fetcher(method, url, headers, body, timeout_s) -> (status, body_bytes)
# Must NOT raise on a non-2xx status (return it); may raise on transport error.
Fetcher = Callable[[str, str, Dict[str, str], Optional[bytes], float], Tuple[int, bytes]]


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    """Refuse every redirect. A 3xx comes back to the caller as a status code."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):  # noqa: ANN001
        return None


def default_fetcher() -> Fetcher:
    """urllib-backed fetcher: system TLS verification, no redirects, capped read."""
    ctx = ssl.create_default_context()
    opener = urllib.request.build_opener(
        _NoRedirect(),
        urllib.request.HTTPSHandler(context=ctx),
    )

    def fetch(method: str, url: str, headers: Dict[str, str],
              body: Optional[bytes], timeout_s: float) -> Tuple[int, bytes]:
        if not url.startswith("https://"):
            raise ValueError("fetcher refuses non-https URL")
        req = urllib.request.Request(url, data=body, headers=dict(headers), method=method)
        try:
            with opener.open(req, timeout=timeout_s) as resp:
                return resp.status, resp.read(MAX_RESPONSE_BYTES)
        except urllib.error.HTTPError as e:
            try:
                data = e.read(MAX_RESPONSE_BYTES)
            except Exception:
                data = b""
            return e.code, data

    return fetch


# ---------------------------------------------------------------------------
# Errors
# ---------------------------------------------------------------------------


class AuthError(Exception):
    """Inbound authentication failure.

    `status` is the HTTP status to return (401 = could not authenticate,
    403 = authenticated token, but it is not bound to this request).
    `reason` is a short fixed code that is safe to log: it never contains token
    bytes or claim values.
    """

    def __init__(self, status: int, reason: str) -> None:
        super().__init__(reason)
        self.status = status
        self.reason = reason


class TokenError(Exception):
    """Outbound token acquisition failed. Message never carries the secret."""


# ---------------------------------------------------------------------------
# Encoding helpers
# ---------------------------------------------------------------------------


def b64url_decode(segment: str) -> bytes:
    """Strict base64url decode of a JWS segment: url-safe alphabet, no padding."""
    if not isinstance(segment, str) or not _B64URL_RE.match(segment):
        raise ValueError("not base64url")
    if len(segment) % 4 == 1:
        raise ValueError("bad base64url length")
    pad = "=" * (-len(segment) % 4)
    return base64.urlsafe_b64decode(segment + pad)


def _b64url_uint(value: str) -> int:
    raw = b64url_decode(value)
    if not raw:
        raise ValueError("empty integer")
    return int.from_bytes(raw, "big")


# ---------------------------------------------------------------------------
# RSA verify-only
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class RsaPublicKey:
    kid: str
    n: int
    e: int
    endorsements: FrozenSet[str] = field(default_factory=frozenset)

    @property
    def size_bytes(self) -> int:
        return (self.n.bit_length() + 7) // 8


def emsa_pkcs1_v15_sha256(message: bytes, k: int) -> bytes:
    """EMSA-PKCS1-v1_5-ENCODE(M, k) with SHA-256 (RFC 8017 9.2)."""
    t = _SHA256_DIGESTINFO_PREFIX + hashlib.sha256(message).digest()
    if k < len(t) + 11:
        raise ValueError("intended encoded message length too short")
    return b"\x00\x01" + b"\xff" * (k - len(t) - 3) + b"\x00" + t


def rsa_pkcs1v15_sha256_verify(key: RsaPublicKey, message: bytes, signature: bytes) -> bool:
    """RSASSA-PKCS1-v1_5-VERIFY with SHA-256. Re-encode and compare, never parse."""
    if key.e != REQUIRED_RSA_E or key.n.bit_length() < MIN_RSA_BITS:
        return False
    k = key.size_bytes
    if len(signature) != k:
        return False
    s = int.from_bytes(signature, "big")
    if s >= key.n:
        return False
    m = pow(s, key.e, key.n)
    em = m.to_bytes(k, "big")
    try:
        expected = emsa_pkcs1_v15_sha256(message, k)
    except ValueError:
        return False
    return hmac.compare_digest(em, expected)


def parse_jwk(jwk: object) -> Optional[RsaPublicKey]:
    """Turn one JWKS entry into a key, or None if it is not acceptable."""
    if not isinstance(jwk, dict):
        return None
    kid = jwk.get("kid")
    if not isinstance(kid, str) or not kid or len(kid) > 256:
        return None
    if jwk.get("kty") != "RSA":
        return None
    use = jwk.get("use")
    if use is not None and use != "sig":
        return None
    try:
        n = _b64url_uint(jwk.get("n", ""))
        e = _b64url_uint(jwk.get("e", ""))
    except (ValueError, TypeError):
        return None
    if e != REQUIRED_RSA_E or n.bit_length() < MIN_RSA_BITS:
        log.warning("JWKS key %s rejected: e=%d bits=%d.", kid[:40], e, n.bit_length())
        return None
    raw_end = jwk.get("endorsements") or []
    if not isinstance(raw_end, list):
        raw_end = []
    endorsements = frozenset(x for x in raw_end if isinstance(x, str))
    return RsaPublicKey(kid=kid, n=n, e=e, endorsements=endorsements)


# ---------------------------------------------------------------------------
# JWKS cache
# ---------------------------------------------------------------------------


class JwksCache:
    """Signing keys from the hardcoded OpenID document.

    Refreshed on first use, whenever the cached set is older than 24 h, and at
    most once per 5 minutes when a token names a kid we do not have (key
    rollover). If a scheduled refresh fails, the previous keys keep serving
    (they are still Microsoft's keys) until they are 72 h old; after that the
    cache empties and every request fails closed.
    """

    def __init__(
        self,
        fetcher: Fetcher,
        *,
        clock: Callable[[], float] = time.time,
        max_age_s: float = JWKS_MAX_AGE_S,
        min_forced_interval_s: float = JWKS_MIN_FORCED_INTERVAL_S,
        hard_expiry_s: float = JWKS_HARD_EXPIRY_S,
        timeout_s: float = 10.0,
    ) -> None:
        self._fetch = fetcher
        self._clock = clock
        self._max_age = max_age_s
        self._min_forced = min_forced_interval_s
        self._hard_expiry = hard_expiry_s
        self._timeout = timeout_s
        self._lock = threading.Lock()
        self._keys: Dict[str, RsaPublicKey] = {}
        self._loaded_at: Optional[float] = None      # last SUCCESSFUL load
        self._last_attempt: Optional[float] = None   # last attempt of any kind
        self._last_forced: Optional[float] = None
        self.refresh_count = 0                       # successful + failed attempts

    def get_key(self, kid: str) -> Optional[RsaPublicKey]:
        with self._lock:
            now = self._clock()
            due = self._loaded_at is None or (now - self._loaded_at) >= self._max_age
            # After a failed scheduled refresh, do not hammer: retry at most
            # once per min_forced interval.
            throttled = (
                self._last_attempt is not None
                and self._loaded_at != self._last_attempt
                and (now - self._last_attempt) < self._min_forced
            )
            refreshed = False
            if due and not throttled:
                self._refresh_locked(now)
                refreshed = True
            if self._loaded_at is not None and (now - self._loaded_at) >= self._hard_expiry:
                if self._keys:
                    log.error("JWKS keys are older than %ds and refresh keeps failing; "
                              "dropping them. Inbound Teams requests will fail closed.",
                              int(self._hard_expiry))
                self._keys = {}
            key = self._keys.get(kid)
            if key is None and not refreshed:
                if self._last_forced is None or (now - self._last_forced) >= self._min_forced:
                    self._last_forced = now
                    self._refresh_locked(now)
                    key = self._keys.get(kid)
            return key

    def _refresh_locked(self, now: float) -> None:
        self._last_attempt = now
        self.refresh_count += 1
        try:
            keys = self._load()
        except Exception as e:  # noqa: BLE001 - any failure keeps the old set
            log.error("JWKS refresh failed (%s); keeping %d cached key(s).",
                      type(e).__name__, len(self._keys))
            return
        self._keys = keys
        self._loaded_at = now
        self._last_attempt = now
        log.info("JWKS refreshed: %d usable key(s).", len(keys))

    def _get_json(self, url: str) -> object:
        status, body = self._fetch("GET", url, {"Accept": "application/json"}, None, self._timeout)
        if status != 200:
            raise RuntimeError(f"HTTP {status}")
        return json.loads(body.decode("utf-8"))

    def _load(self) -> Dict[str, RsaPublicKey]:
        meta = self._get_json(OPENID_CONFIG_URL)
        if not isinstance(meta, dict):
            raise ValueError("metadata is not an object")
        jwks_uri = meta.get("jwks_uri")
        if not isinstance(jwks_uri, str):
            raise ValueError("metadata has no jwks_uri")
        parts = urllib.parse.urlsplit(jwks_uri)
        if parts.scheme != "https" or parts.netloc.lower() != JWKS_HOST:
            raise ValueError("jwks_uri is not on the pinned host")
        doc = self._get_json(jwks_uri)
        raw_keys = doc.get("keys") if isinstance(doc, dict) else None
        if not isinstance(raw_keys, list):
            raise ValueError("JWKS has no keys array")
        out: Dict[str, RsaPublicKey] = {}
        for jwk in raw_keys:
            k = parse_jwk(jwk)
            if k is not None:
                out[k.kid] = k
        if not out:
            raise ValueError("JWKS had no usable keys")
        return out


# ---------------------------------------------------------------------------
# Inbound JWT verification
# ---------------------------------------------------------------------------


class BotFrameworkAuthenticator:
    """Validates the Bot Connector's bearer token against one activity."""

    def __init__(
        self,
        app_id: str,
        jwks: JwksCache,
        *,
        expected_channel_id: str = "msteams",
        clock: Callable[[], float] = time.time,
        skew_s: int = CLOCK_SKEW_S,
    ) -> None:
        if not app_id:
            raise ValueError("app_id is required")
        self.app_id = app_id
        self.jwks = jwks
        self.expected_channel_id = expected_channel_id
        self._clock = clock
        self._skew = skew_s

    def authenticate(self, authorization: Optional[str], activity: dict) -> dict:
        """Return the verified claims, or raise AuthError. Never returns on failure."""
        token = self._bearer(authorization)
        parts = token.split(".")
        if len(parts) != 3:
            raise AuthError(401, "malformed_token")
        h_b64, p_b64, s_b64 = parts
        try:
            header = json.loads(b64url_decode(h_b64).decode("utf-8"))
            payload = json.loads(b64url_decode(p_b64).decode("utf-8"))
            signature = b64url_decode(s_b64)
        except (ValueError, UnicodeDecodeError):
            raise AuthError(401, "malformed_token") from None
        if not isinstance(header, dict) or not isinstance(payload, dict):
            raise AuthError(401, "malformed_token")

        # Header: exactly RS256. Rejects "none", HS256 (alg-confusion) and the
        # rest before any key is looked up.
        if header.get("alg") != EXPECTED_ALG:
            raise AuthError(401, "bad_alg")
        if "crit" in header:
            raise AuthError(401, "crit_unsupported")
        # Never take a key from the token itself.
        if any(x in header for x in ("jwk", "jku", "x5u")):
            raise AuthError(401, "embedded_key_refused")
        typ = header.get("typ")
        if typ is not None and str(typ).upper() != "JWT":
            raise AuthError(401, "bad_typ")
        kid = header.get("kid")
        if not isinstance(kid, str) or not kid:
            raise AuthError(401, "no_kid")

        key = self.jwks.get_key(kid)
        if key is None:
            raise AuthError(401, "unknown_kid")

        signing_input = (h_b64 + "." + p_b64).encode("ascii")
        if not rsa_pkcs1v15_sha256_verify(key, signing_input, signature):
            raise AuthError(401, "bad_signature")

        # Claims. Only read after the signature holds.
        now = self._clock()
        exp = payload.get("exp")
        if not _is_number(exp):
            raise AuthError(401, "no_exp")
        if now > float(exp) + self._skew:
            raise AuthError(401, "expired")
        nbf = payload.get("nbf")
        if nbf is not None:
            if not _is_number(nbf):
                raise AuthError(401, "bad_nbf")
            if now < float(nbf) - self._skew:
                raise AuthError(401, "not_yet_valid")

        if payload.get("iss") != EXPECTED_ISSUER:
            raise AuthError(403, "bad_issuer")
        aud = payload.get("aud")
        # Plain equality: the app id is public and these claims are already
        # signature-verified. (compare_digest raises on non-ASCII str.)
        if isinstance(aud, str):
            aud_ok = aud == self.app_id
        elif isinstance(aud, list):
            aud_ok = any(isinstance(a, str) and a == self.app_id for a in aud)
        else:
            aud_ok = False
        if not aud_ok:
            raise AuthError(403, "bad_audience")

        activity_service_url = activity.get("serviceUrl") if isinstance(activity, dict) else None
        claim_service_url = payload.get("serviceUrl")
        if (not isinstance(claim_service_url, str) or not isinstance(activity_service_url, str)
                or claim_service_url != activity_service_url):
            raise AuthError(403, "service_url_mismatch")

        channel_id = activity.get("channelId") if isinstance(activity, dict) else None
        if channel_id != self.expected_channel_id:
            raise AuthError(403, "bad_channel")
        if channel_id not in key.endorsements:
            raise AuthError(403, "endorsement_missing")

        return payload

    @staticmethod
    def _bearer(authorization: Optional[str]) -> str:
        if not authorization or not isinstance(authorization, str):
            raise AuthError(401, "no_authorization")
        if len(authorization) > MAX_TOKEN_CHARS + 16:
            raise AuthError(401, "token_too_large")
        scheme, _, token = authorization.partition(" ")
        if scheme.lower() != "bearer" or not token or token != token.strip() or " " in token:
            raise AuthError(401, "not_bearer")
        return token


def _is_number(v: object) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool)


# ---------------------------------------------------------------------------
# Outbound token client
# ---------------------------------------------------------------------------


def normalize_guid(value: str) -> str:
    """Lowercase + strip a GUID; return "" if it is not one."""
    v = (value or "").strip().lower()
    return v if _GUID_RE.match(v) else ""


class BotTokenClient:
    """Single-tenant client-credentials token for the Bot Connector.

    In memory only. Valid until TOKEN_REFRESH_MARGIN_S before `expires_in`
    runs out; `get_token(force=True)` drops the cache (used once after a 401).
    The lock is held across the fetch on purpose: concurrent callers wait for
    one request instead of each minting a token.
    """

    def __init__(
        self,
        *,
        tenant_id: str,
        app_id: str,
        app_password: str,
        fetcher: Fetcher,
        clock: Callable[[], float] = time.time,
        timeout_s: float = 15.0,
    ) -> None:
        tid = normalize_guid(tenant_id)
        if not tid:
            raise ValueError("tenant_id must be a GUID")
        if not app_id or not app_password:
            raise ValueError("app_id and app_password are required")
        self._tenant = tid
        self._app_id = app_id
        self._secret = app_password
        self._fetch = fetcher
        self._clock = clock
        self._timeout = timeout_s
        self._lock = threading.Lock()
        self._token: Optional[str] = None
        self._valid_until = 0.0
        self.fetch_count = 0

    def __repr__(self) -> str:
        return f"BotTokenClient(tenant={self._tenant}, cached={'yes' if self._token else 'no'})"

    __str__ = __repr__

    def get_token(self, *, force: bool = False) -> str:
        with self._lock:
            now = self._clock()
            if not force and self._token and now < self._valid_until:
                return self._token
            self._token = None
            self._valid_until = 0.0
            token, expires_in = self._request()
            if expires_in > TOKEN_REFRESH_MARGIN_S:
                self._token = token
                self._valid_until = now + expires_in - TOKEN_REFRESH_MARGIN_S
            return token

    def invalidate(self) -> None:
        with self._lock:
            self._token = None
            self._valid_until = 0.0

    def _request(self) -> Tuple[str, float]:
        self.fetch_count += 1
        url = TOKEN_URL_TEMPLATE.format(tenant=self._tenant)
        body = urllib.parse.urlencode({
            "grant_type": "client_credentials",
            "client_id": self._app_id,
            "client_secret": self._secret,
            "scope": TOKEN_SCOPE,
        }).encode("ascii")
        try:
            status, raw = self._fetch(
                "POST", url,
                {"Content-Type": "application/x-www-form-urlencoded", "Accept": "application/json"},
                body, self._timeout,
            )
        except Exception as e:  # noqa: BLE001
            raise TokenError(f"token request failed: {type(e).__name__}") from None
        try:
            data = json.loads(raw.decode("utf-8")) if raw else {}
        except (ValueError, UnicodeDecodeError):
            data = {}
        if not isinstance(data, dict):
            data = {}
        if status != 200:
            # AAD's `error` is a fixed code like invalid_client; keep only that.
            code = str(data.get("error") or "")
            code = code if re.fullmatch(r"[a-z_]{1,40}", code) else "unknown"
            raise TokenError(f"token endpoint HTTP {status} ({code})")
        token = data.get("access_token")
        expires_in = data.get("expires_in")
        if isinstance(expires_in, str) and expires_in.isdigit():
            expires_in = int(expires_in)
        if not isinstance(token, str) or not token or not _is_number(expires_in):
            raise TokenError("token endpoint returned no usable token")
        return token, float(expires_in)
