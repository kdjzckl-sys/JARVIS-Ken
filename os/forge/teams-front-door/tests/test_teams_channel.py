"""Offline tests for the Teams front door (stdlib unittest, no network).

Run (Python 3.11, the jarvis-voice venv):
    jarvis-voice\\.venv\\Scripts\\python.exe -I -B os\\forge\\teams-front-door\\tests\\test_teams_channel.py

By default the modules are loaded from ../src. To test an INSTALLED copy after
apply.py, point TEAMS_FRONT_DOOR_SRC at jarvis-voice/jarvis_voice.

RSA keys are generated in-process (pure-Python Miller-Rabin), so nothing here
depends on openssl or on any third-party package. Every HTTP call the code
makes goes to FakeNet, which records it; every listener binds 127.0.0.1:0.
"""
from __future__ import annotations

import base64
import collections
import hashlib
import hmac
import http.client
import importlib
import json
import logging
import os
import re
import secrets
import socket
import sys
import threading
import time
import types
import unittest
from pathlib import Path
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
SRC = Path(os.environ.get("TEAMS_FRONT_DOOR_SRC") or (HERE.parent / "src")).resolve()
PKG = "teams_front_door_under_test"


def _load():
    if PKG not in sys.modules:
        pkg = types.ModuleType(PKG)
        pkg.__path__ = [str(SRC)]  # relative imports resolve inside SRC
        sys.modules[PKG] = pkg
    return (importlib.import_module(PKG + ".botframework_auth"),
            importlib.import_module(PKG + ".teams_channel"))


bfa, tc = _load()

# ---------------------------------------------------------------------------
# Test fixtures: identities
# ---------------------------------------------------------------------------

APP_ID = "0f1e2d3c-4b5a-6978-8796-a5b4c3d2e1f0"
APP_PASSWORD = "app-password-DO-NOT-LOG-7Qx9"
TENANT = "aaaaaaaa-bbbb-4ccc-8ddd-eeeeeeeeeeee"
OTHER_TENANT = "99999999-8888-4777-8666-555555555555"
USER = "12345678-1234-4234-8234-123456789abc"
OTHER_USER = "87654321-4321-4321-8321-cba987654321"
SERVICE_URL = "https://smba.trafficmanager.net/amer/"
EVIL_SERVICE_URL = "https://evil.example.net/amer/"
JWKS_URI = "https://login.botframework.com/v1/.well-known/keys"
T0 = 1_800_000_000.0

# ---------------------------------------------------------------------------
# Pure-Python RSA key generation + signing (test-only; the code under test
# only ever verifies)
# ---------------------------------------------------------------------------


def _small_primes(limit=2000):
    sieve = bytearray([1]) * limit
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
    return [i for i in range(limit) if sieve[i]]


_SMALL = _small_primes()


def _probable_prime(n, rounds=20):
    for p in _SMALL:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for _ in range(rounds):
        a = secrets.randbelow(n - 3) + 2
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True


def _prime(bits):
    while True:
        c = secrets.randbits(bits) | (1 << (bits - 1)) | (1 << (bits - 2)) | 1
        if _probable_prime(c):
            return c


class TestKey:
    def __init__(self, kid, bits=2048, endorsements=("msteams", "skype"), e=65537):
        while True:
            p, q = _prime(bits // 2), _prime(bits // 2)
            if p == q:
                continue
            n = p * q
            if n.bit_length() != bits:
                continue
            try:
                d = pow(e, -1, (p - 1) * (q - 1))
            except ValueError:
                continue
            break
        self.kid, self.n, self.e, self.d = kid, n, e, d
        self.k = (n.bit_length() + 7) // 8
        self.endorsements = list(endorsements)

    def jwk(self, **over):
        j = {
            "kty": "RSA", "use": "sig", "kid": self.kid,
            "n": b64(self.n.to_bytes(self.k, "big")),
            "e": b64(self.e.to_bytes((self.e.bit_length() + 7) // 8, "big")),
            "x5t": self.kid, "endorsements": self.endorsements,
        }
        j.update(over)
        return j

    def raw_sign(self, em: bytes) -> bytes:
        return pow(int.from_bytes(em, "big"), self.d, self.n).to_bytes(self.k, "big")

    def sign(self, msg: bytes) -> bytes:
        return self.raw_sign(bfa.emsa_pkcs1_v15_sha256(msg, self.k))


def b64(raw: bytes) -> str:
    return base64.urlsafe_b64encode(raw).rstrip(b"=").decode("ascii")


def b64j(obj) -> str:
    return b64(json.dumps(obj, separators=(",", ":")).encode("utf-8"))


def make_token(key, claims, *, header=None, kid=None, signer=None):
    h = {"alg": "RS256", "typ": "JWT", "kid": kid or key.kid, "x5t": kid or key.kid}
    if header:
        h.update(header)
    hp = b64j(h) + "." + b64j(claims)
    sig = (signer or key).sign(hp.encode("ascii"))
    return hp + "." + b64(sig)


def claims(now, **over):
    c = {"iss": "https://api.botframework.com", "aud": APP_ID, "serviceUrl": SERVICE_URL,
         "nbf": now - 10, "exp": now + 3600, "iat": now - 10}
    c.update(over)
    return c


def activity(**over):
    a = {
        "type": "message", "id": "1729000000001", "channelId": "msteams",
        "serviceUrl": SERVICE_URL, "timestamp": "2026-10-21T12:00:00Z",
        "from": {"id": "29:1abcdef", "aadObjectId": USER, "name": "K"},
        "conversation": {"conversationType": "personal", "tenantId": TENANT, "id": "a:1convid"},
        "recipient": {"id": "28:" + APP_ID, "name": "JARVIS"},
        "text": "status", "textFormat": "plain",
        "channelData": {"tenant": {"id": TENANT}},
    }
    for k, v in over.items():
        a[k] = v
    return a


KEYS = {}


def setUpModule():  # noqa: N802
    # Keep expected warnings off stderr; TestHttpChannel attaches its own capture.
    logging.getLogger("jarvis_voice").addHandler(logging.NullHandler())
    t = time.time()
    KEYS["a"] = TestKey("kA")                                   # published, msteams-endorsed
    KEYS["b"] = TestKey("kB", endorsements=("telephony",))      # published, NOT msteams
    KEYS["rot"] = TestKey("kRot")                               # published later (rollover)
    KEYS["other"] = TestKey("kOther")                           # never published
    KEYS["small"] = TestKey("kSmall", bits=1024)                # too small, must be refused
    sys.stderr.write(f"[keys generated in {time.time() - t:.1f}s] ")


# ---------------------------------------------------------------------------
# Fakes
# ---------------------------------------------------------------------------


class FakeNet:
    """Records every request; answers OpenID, JWKS, AAD token and connector."""

    def __init__(self):
        self.lock = threading.Lock()
        self.calls = []
        self.keys = [KEYS["a"].jwk(), KEYS["b"].jwk(), KEYS["small"].jwk(),
                     KEYS["a"].jwk(kid="kWeakE", e=b64(b"\x03"))]
        self.jwks_uri = JWKS_URI
        self.token_n = 0
        self.token_status = 200
        self.message_statuses = collections.deque()
        self.jwks_fail = False

    def __call__(self, method, url, headers, body, timeout):
        with self.lock:
            self.calls.append(SimpleNamespace(method=method, url=url, headers=dict(headers), body=body))
        if url == bfa.OPENID_CONFIG_URL:
            if self.jwks_fail:
                raise OSError("offline")
            return 200, json.dumps({"issuer": "https://api.botframework.com",
                                    "jwks_uri": self.jwks_uri}).encode()
        if url == JWKS_URI:
            return 200, json.dumps({"keys": self.keys}).encode()
        if url.startswith("https://login.microsoftonline.com/"):
            if self.token_status != 200:
                return self.token_status, json.dumps({
                    "error": "invalid_client",
                    "error_description": "AADSTS7000215: Invalid client secret provided."}).encode()
            with self.lock:
                self.token_n += 1
                n = self.token_n
            return 200, json.dumps({"token_type": "Bearer", "expires_in": 3599,
                                    "access_token": f"SECRET-TOKEN-{n}-eyJhbGciOi"}).encode()
        payload = json.loads(body.decode()) if body else {}
        if payload.get("type") == "message":
            with self.lock:
                status = self.message_statuses.popleft() if self.message_statuses else 201
            return status, b"{}"
        return 201, b"{}"

    def count(self, url):
        with self.lock:
            return sum(1 for c in self.calls if c.url == url)

    def connector(self, kind=None):
        with self.lock:
            out = [c for c in self.calls
                   if not c.url.startswith("https://login.")]
        if kind:
            out = [c for c in out if json.loads(c.body.decode()).get("type") == kind]
        return out

    def token_calls(self):
        with self.lock:
            return [c for c in self.calls if c.url.startswith("https://login.microsoftonline.com/")]


class FakeOrch:
    def __init__(self, reply="All green, sir.", interim=None, raises=False):
        self.reply, self.interim, self.raises = reply, interim, raises
        self.calls = []
        self.lock = threading.Lock()

    def handle(self, text, *, channel, text_responder=None):
        with self.lock:
            self.calls.append((text, channel))
        if self.raises:
            raise RuntimeError("boom")
        if self.interim and text_responder:
            text_responder(self.interim)
        return SimpleNamespace(action="self_answer", spoken=self.reply, detail={})


class FakeScan:
    def __init__(self, verdict=None, by_text=None):
        self.verdict = verdict
        self.by_text = by_text or {}
        self.texts = []

    def __call__(self, text):
        self.texts.append(text)
        for needle, v in self.by_text.items():
            if needle in text:
                return v
        return self.verdict or SimpleNamespace(ok=True, findings=[], warnings=[],
                                               degraded=False, disabled=False)


def wait_for(pred, timeout=5.0):
    end = time.time() + timeout
    while time.time() < end:
        if pred():
            return True
        time.sleep(0.02)
    return pred()


class Clock:
    def __init__(self, t=T0):
        self.t = t

    def __call__(self):
        return self.t


# ---------------------------------------------------------------------------
# JWT / RSA
# ---------------------------------------------------------------------------


class TestJwtVerification(unittest.TestCase):
    def setUp(self):
        self.net = FakeNet()
        self.clock = Clock()
        self.jwks = bfa.JwksCache(self.net, clock=self.clock)
        self.auth = bfa.BotFrameworkAuthenticator(APP_ID, self.jwks, clock=self.clock)

    def check(self, token, act=None):
        return self.auth.authenticate("Bearer " + token, act or activity())

    def assertAuth(self, status, reason, token, act=None, header_value=None):
        with self.assertRaises(bfa.AuthError) as cm:
            if header_value is not None:
                self.auth.authenticate(header_value, act or activity())
            else:
                self.check(token, act)
        self.assertEqual((cm.exception.status, cm.exception.reason), (status, reason))

    def test_valid_token_passes(self):
        c = self.check(make_token(KEYS["a"], claims(T0)))
        self.assertEqual(c["aud"], APP_ID)

    def test_alg_none_rejected(self):
        tok = b64j({"alg": "none", "kid": "kA"}) + "." + b64j(claims(T0)) + "."
        self.assertAuth(401, "bad_alg", tok)

    def test_alg_hs256_confusion_rejected(self):
        # Classic alg confusion: HMAC keyed with the public modulus.
        hp = b64j({"alg": "HS256", "kid": "kA", "typ": "JWT"}) + "." + b64j(claims(T0))
        mac = hmac.new(KEYS["a"].n.to_bytes(256, "big"), hp.encode(), hashlib.sha256).digest()
        self.assertAuth(401, "bad_alg", hp + "." + b64(mac))

    def test_alg_rs512_rejected(self):
        self.assertAuth(401, "bad_alg", make_token(KEYS["a"], claims(T0), header={"alg": "RS512"}))

    def test_wrong_issuer(self):
        self.assertAuth(403, "bad_issuer",
                        make_token(KEYS["a"], claims(T0, iss="https://sts.windows.net/x/")))

    def test_wrong_audience(self):
        self.assertAuth(403, "bad_audience", make_token(KEYS["a"], claims(T0, aud=OTHER_USER)))

    def test_audience_list_containing_app_id_passes(self):
        self.check(make_token(KEYS["a"], claims(T0, aud=[APP_ID])))

    def test_expired(self):
        self.assertAuth(401, "expired", make_token(KEYS["a"], claims(T0, exp=T0 - 301)))

    def test_expired_within_skew_passes(self):
        self.check(make_token(KEYS["a"], claims(T0, exp=T0 - 299)))

    def test_missing_exp(self):
        c = claims(T0)
        del c["exp"]
        self.assertAuth(401, "no_exp", make_token(KEYS["a"], c))

    def test_nbf_in_future(self):
        self.assertAuth(401, "not_yet_valid", make_token(KEYS["a"], claims(T0, nbf=T0 + 301)))

    def test_nbf_within_skew_passes(self):
        self.check(make_token(KEYS["a"], claims(T0, nbf=T0 + 299)))

    def test_bad_signature_other_key(self):
        self.assertAuth(401, "bad_signature",
                        make_token(KEYS["a"], claims(T0), signer=KEYS["other"]))

    def test_tampered_payload(self):
        tok = make_token(KEYS["a"], claims(T0))
        h, _, s = tok.split(".")
        self.assertAuth(401, "bad_signature", h + "." + b64j(claims(T0, aud=APP_ID, x=1)) + "." + s)

    def test_signature_length_mismatch(self):
        h, p, s = make_token(KEYS["a"], claims(T0)).split(".")
        raw = bfa.b64url_decode(s)
        self.assertAuth(401, "bad_signature", h + "." + p + "." + b64(raw[1:]))
        self.assertAuth(401, "bad_signature", h + "." + p + "." + b64(b"\x00" + raw))

    def test_signature_ge_modulus_rejected(self):
        h, p, _ = make_token(KEYS["a"], claims(T0)).split(".")
        self.assertAuth(401, "bad_signature", h + "." + p + "." + b64(b"\xff" * 256))

    def test_lenient_parser_forgeries_rejected(self):
        # Blocks a parsing verifier might accept; a re-encode+compare must not.
        key = KEYS["a"]
        hp = (b64j({"alg": "RS256", "kid": "kA"}) + "." + b64j(claims(T0))).encode()
        digest = hashlib.sha256(hp).digest()
        t = bfa._SHA256_DIGESTINFO_PREFIX + digest
        garbage_tail = b"\x00\x01" + b"\xff" * 8 + b"\x00" + t
        garbage_tail += b"\x41" * (key.k - len(garbage_tail))
        sha1_prefix = bytes.fromhex("3021300906052b0e03021a05000414")
        sha1_t = sha1_prefix + hashlib.sha1(hp).digest()
        sha1_block = b"\x00\x01" + b"\xff" * (key.k - len(sha1_t) - 3) + b"\x00" + sha1_t
        bt2 = b"\x00\x02" + b"\xff" * (key.k - len(t) - 3) + b"\x00" + t
        for em in (garbage_tail, sha1_block, bt2):
            self.assertEqual(len(em), key.k)
            sig = key.raw_sign(em)
            self.assertFalse(bfa.rsa_pkcs1v15_sha256_verify(
                bfa.RsaPublicKey("kA", key.n, key.e, frozenset({"msteams"})), hp, sig))
        # Control: the correct encoding with the same key verifies.
        self.assertTrue(bfa.rsa_pkcs1v15_sha256_verify(
            bfa.RsaPublicKey("kA", key.n, key.e), hp, key.sign(hp)))

    def test_unknown_kid_triggers_exactly_one_refresh(self):
        self.check(make_token(KEYS["a"], claims(T0)))          # primes the cache
        base = self.net.count(JWKS_URI)
        self.assertEqual(base, 1)
        rot = make_token(KEYS["rot"], claims(T0))
        self.assertAuth(401, "unknown_kid", rot)
        self.assertEqual(self.net.count(JWKS_URI), base + 1)
        self.assertAuth(401, "unknown_kid", rot)               # rate-limited: no fetch
        self.assertAuth(401, "unknown_kid", make_token(KEYS["other"], claims(T0)))
        self.assertEqual(self.net.count(JWKS_URI), base + 1)
        self.net.keys.append(KEYS["rot"].jwk())                # Microsoft rolls a key
        self.clock.t += 301
        rot2 = make_token(KEYS["rot"], claims(self.clock.t))
        self.check(rot2)
        self.assertEqual(self.net.count(JWKS_URI), base + 2)

    def test_scheduled_refresh_after_24h_and_stale_fallback(self):
        self.check(make_token(KEYS["a"], claims(T0)))
        self.assertEqual(self.net.count(JWKS_URI), 1)
        self.clock.t += 24 * 3600 + 1
        self.check(make_token(KEYS["a"], claims(self.clock.t)))
        self.assertEqual(self.net.count(JWKS_URI), 2)
        # Metadata goes offline: cached keys keep serving...
        self.net.jwks_fail = True
        self.clock.t += 24 * 3600 + 1
        self.check(make_token(KEYS["a"], claims(self.clock.t)))
        # ...until they are 72 h old, then everything fails closed.
        self.clock.t += 48 * 3600
        self.assertAuth(401, "unknown_kid", make_token(KEYS["a"], claims(self.clock.t)))

    def test_missing_endorsement_403(self):
        self.assertAuth(403, "endorsement_missing", make_token(KEYS["b"], claims(T0)))

    def test_channel_not_msteams_403(self):
        self.assertAuth(403, "bad_channel", make_token(KEYS["a"], claims(T0)),
                        act=activity(channelId="skype"))

    def test_service_url_claim_mismatch_403(self):
        self.assertAuth(403, "service_url_mismatch",
                        make_token(KEYS["a"], claims(T0, serviceUrl="https://smba.trafficmanager.net/emea/")))
        c = claims(T0)
        del c["serviceUrl"]
        self.assertAuth(403, "service_url_mismatch", make_token(KEYS["a"], c))

    def test_small_key_and_weak_exponent_never_loaded(self):
        self.check(make_token(KEYS["a"], claims(T0)))
        self.assertAuth(401, "unknown_kid", make_token(KEYS["small"], claims(T0)))
        self.assertIsNone(bfa.parse_jwk(KEYS["small"].jwk()))
        self.assertIsNone(bfa.parse_jwk(KEYS["a"].jwk(e=b64(b"\x03"))))
        self.assertIsNone(bfa.parse_jwk(KEYS["a"].jwk(kty="EC")))
        self.assertIsNone(bfa.parse_jwk(KEYS["a"].jwk(use="enc")))

    def test_header_problems(self):
        self.assertAuth(401, "no_authorization", "", header_value="")
        self.assertAuth(401, "not_bearer", "", header_value="Basic abc")
        self.assertAuth(401, "not_bearer", "", header_value="Bearer  two  spaces")
        self.assertAuth(401, "malformed_token", "a.b")
        self.assertAuth(401, "malformed_token", "a=.b.c")
        self.assertAuth(401, "embedded_key_refused",
                        make_token(KEYS["a"], claims(T0), header={"jku": "https://evil/keys"}))
        self.assertAuth(401, "crit_unsupported",
                        make_token(KEYS["a"], claims(T0), header={"crit": ["exp"]}))
        self.assertAuth(401, "no_kid", b64j({"alg": "RS256"}) + "." + b64j(claims(T0)) + ".AA")

    def test_jwks_uri_off_pinned_host_refused(self):
        self.net.jwks_uri = "https://evil.example.net/keys"
        self.assertAuth(401, "unknown_kid", make_token(KEYS["a"], claims(T0)))
        self.assertFalse(any("evil" in c.url for c in self.net.calls))


# ---------------------------------------------------------------------------
# Token client
# ---------------------------------------------------------------------------


class TestTokenClient(unittest.TestCase):
    def setUp(self):
        self.net = FakeNet()
        self.clock = Clock()
        self.tc = bfa.BotTokenClient(tenant_id=TENANT.upper(), app_id=APP_ID,
                                     app_password=APP_PASSWORD, fetcher=self.net, clock=self.clock)

    def test_request_shape_and_cache(self):
        t1 = self.tc.get_token()
        t2 = self.tc.get_token()
        self.assertEqual(t1, t2)
        calls = self.net.token_calls()
        self.assertEqual(len(calls), 1)
        self.assertEqual(calls[0].url,
                         f"https://login.microsoftonline.com/{TENANT}/oauth2/v2.0/token")
        form = dict(x.split("=", 1) for x in calls[0].body.decode().split("&"))
        self.assertEqual(form["grant_type"], "client_credentials")
        self.assertEqual(form["scope"], "https%3A%2F%2Fapi.botframework.com%2F.default")

    def test_refresh_at_exp_minus_300(self):
        self.tc.get_token()
        self.clock.t += 3599 - 300 - 1
        self.tc.get_token()
        self.assertEqual(len(self.net.token_calls()), 1)
        self.clock.t += 2
        self.tc.get_token()
        self.assertEqual(len(self.net.token_calls()), 2)

    def test_force_refresh(self):
        a = self.tc.get_token()
        b = self.tc.get_token(force=True)
        self.assertNotEqual(a, b)

    def test_error_never_carries_secret(self):
        self.net.token_status = 401
        with self.assertRaises(bfa.TokenError) as cm:
            self.tc.get_token()
        msg = str(cm.exception)
        self.assertIn("invalid_client", msg)
        self.assertNotIn(APP_PASSWORD, msg)
        self.assertNotIn("AADSTS", msg)
        self.assertNotIn(APP_PASSWORD, repr(self.tc))

    def test_thread_safe_single_fetch(self):
        out = []
        ths = [threading.Thread(target=lambda: out.append(self.tc.get_token())) for _ in range(12)]
        for t in ths:
            t.start()
        for t in ths:
            t.join()
        self.assertEqual(len(set(out)), 1)
        self.assertEqual(len(self.net.token_calls()), 1)
        self.assertNotIn("SECRET-TOKEN", repr(self.tc))

    def test_tenant_must_be_guid(self):
        for bad in ("", "common", "../evil", "contoso.onmicrosoft.com"):
            with self.assertRaises(ValueError):
                bfa.BotTokenClient(tenant_id=bad, app_id=APP_ID, app_password="x",
                                   fetcher=self.net)


# ---------------------------------------------------------------------------
# Sanitizer + egress screen
# ---------------------------------------------------------------------------


class TestSanitizer(unittest.TestCase):
    def test_strips_mentions_bidi_control(self):
        raw = "<at>JARVIS</at> sta‮tus⁦‏ \x07ok\x1b[31m​﻿"
        self.assertEqual(tc.sanitize_inbound_text(raw), "status ok[31m")

    def test_nfkc_and_tags(self):
        self.assertEqual(tc.sanitize_inbound_text("<p>ｓｔａｔｕｓ</p>"), "status")
        self.assertEqual(tc.sanitize_inbound_text("a<br>b"), "a\nb")
        self.assertEqual(tc.sanitize_inbound_text("1 < 2 and 3 > 2"), "1 < 2 and 3 > 2")
        self.assertEqual(tc.sanitize_inbound_text("x &amp; y"), "x & y")

    def test_tag_characters_and_cap(self):
        self.assertEqual(tc.sanitize_inbound_text("hi\U000e0041\U000e0042"), "hi")
        self.assertEqual(len(tc.sanitize_inbound_text("a" * 9000)), 4000)
        self.assertEqual(tc.sanitize_inbound_text(None), "")
        self.assertEqual(tc.sanitize_inbound_text({"x": 1}), "")


class TestScreenReply(unittest.TestCase):
    def v(self, **kw):
        d = dict(ok=True, findings=[], warnings=[], degraded=False, disabled=False)
        d.update(kw)
        return SimpleNamespace(**d)

    def test_outcomes(self):
        s = tc.screen_reply
        self.assertEqual(s("hi", lambda t: self.v()), ("hi", "clean"))
        pii = self.v(ok=False, findings=[{"rule": "identity.term"}, {"rule": "pii.email"},
                                         {"rule": "host.winpath"}])
        self.assertEqual(s("Auctus pipeline", lambda t: pii), ("Auctus pipeline", "clean"))
        cred = self.v(ok=False, findings=[{"rule": "pii.email"}, {"rule": "secret.github"}])
        self.assertEqual(s("x", lambda t: cred), (tc.WITHHELD_CREDENTIAL, "credential"))
        self.assertEqual(s("x", lambda t: self.v(ok=False, degraded=True,
                                                 findings=[{"rule": "guard.nonode"}])),
                         (tc.WITHHELD_GUARD_DOWN, "degraded"))
        self.assertEqual(s("x", lambda t: self.v(ok=False, findings=[{"rule": "guard.shim"}])),
                         (tc.WITHHELD_GUARD_DOWN, "degraded"))
        self.assertEqual(s("x", lambda t: self.v(disabled=True)), ("x", "disabled"))

        def boom(t):
            raise RuntimeError("x")
        self.assertEqual(s("x", boom), (tc.WITHHELD_GUARD_DOWN, "degraded"))


# ---------------------------------------------------------------------------
# HTTP: the real ThreadingHTTPServer on 127.0.0.1:0
# ---------------------------------------------------------------------------


class _LogCapture(logging.Handler):
    def __init__(self):
        super().__init__(level=logging.DEBUG)
        self.lines = []

    def emit(self, record):
        try:
            text = record.getMessage()
        except Exception:
            text = str(record.msg)
        if record.exc_info:
            text += "\n" + logging.Formatter().formatException(record.exc_info)
        self.lines.append(text)


class TestHttpChannel(unittest.TestCase):
    def setUp(self):
        self.capture = _LogCapture()
        self.jv_logger = logging.getLogger("jarvis_voice")
        self.jv_logger.addHandler(self.capture)
        self.old_level = self.jv_logger.level
        self.jv_logger.setLevel(logging.DEBUG)
        self.net = FakeNet()
        self.orch = FakeOrch()
        self.scan = FakeScan()
        self.channels = []
        self.ch = self.make_channel()

    def tearDown(self):
        for ch in self.channels:
            ch.stop()
        self.jv_logger.removeHandler(self.capture)
        self.jv_logger.setLevel(self.old_level)

    def make_channel(self, **over):
        kw = dict(app_id=APP_ID, app_password=APP_PASSWORD, tenant_id=TENANT,
                  allowed_aad_object_ids=[USER.upper()], orchestrator=self.orch,
                  port=0, fetcher=self.net, scan_fn=self.scan)
        kw.update(over)
        ch = tc.TeamsChannel(**kw)
        self.channels.append(ch)
        self.assertTrue(ch.start())
        return ch

    # -- helpers ---------------------------------------------------------

    def token(self, key=None, **claim_over):
        return make_token(key or KEYS["a"], claims(time.time(), **claim_over))

    def post(self, act, *, token=None, ch=None, path="/api/teams", headers=None, raw_body=None):
        ch = ch or self.ch
        body = raw_body if raw_body is not None else json.dumps(act).encode()
        h = {"Content-Type": "application/json"}
        if token is not False:
            h["Authorization"] = "Bearer " + (token or self.token(serviceUrl=act.get("serviceUrl")))
        h.update(headers or {})
        conn = http.client.HTTPConnection("127.0.0.1", ch.bound_port, timeout=5)
        try:
            conn.request("POST", path, body, h)
            r = conn.getresponse()
            return r.status, r.read()
        finally:
            conn.close()

    def raw(self, request_bytes, ch=None):
        ch = ch or self.ch
        s = socket.create_connection(("127.0.0.1", ch.bound_port), timeout=3)
        t = time.time()
        try:
            s.sendall(request_bytes)
            data = s.recv(4096)
        finally:
            s.close()
        return data, time.time() - t

    def messages(self):
        return [json.loads(c.body.decode()) for c in self.net.connector("message")]

    # -- happy path ------------------------------------------------------

    def test_valid_message_processed(self):
        status, _ = self.post(activity(text="<at>JARVIS</at> status"))
        self.assertEqual(status, 200)
        self.assertTrue(wait_for(lambda: len(self.net.connector("message")) == 1))
        # P1-1: Teams identifies itself as "teams", never as the generic "text".
        self.assertEqual(self.orch.calls, [("status", "teams")])
        calls = self.net.connector()
        self.assertEqual(json.loads(calls[0].body)["type"], "typing")
        msg = calls[-1]
        self.assertEqual(msg.url, SERVICE_URL + "v3/conversations/a%3A1convid/activities/1729000000001")
        self.assertEqual(msg.headers["Authorization"], "Bearer SECRET-TOKEN-1-eyJhbGciOi")
        body = json.loads(msg.body)
        self.assertEqual((body["type"], body["text"], body["textFormat"], body["replyToId"]),
                         ("message", "All green, sir.", "plain", "1729000000001"))
        self.assertEqual(self.scan.texts, ["All green, sir."])

    def test_interim_text_responder_is_screened_and_sent(self):
        self.orch.interim = "On it."
        self.post(activity())
        self.assertTrue(wait_for(lambda: len(self.net.connector("message")) == 2))
        self.assertEqual([m["text"] for m in self.messages()], ["On it.", "All green, sir."])
        self.assertEqual(self.scan.texts, ["On it.", "All green, sir."])

    def test_long_reply_capped(self):
        self.orch.reply = "x" * 9000
        self.post(activity())
        self.assertTrue(wait_for(lambda: len(self.net.connector("message")) == 1))
        self.assertEqual(len(self.messages()[0]["text"]), 4000)

    def test_attachment_only_gets_text_only_reply(self):
        self.post(activity(text="", attachments=[{"contentType": "image/png", "contentUrl": "https://x"}]))
        self.assertTrue(wait_for(lambda: len(self.net.connector("message")) == 1))
        self.assertEqual(self.messages()[0]["text"], tc.TEXT_ONLY_REPLY)
        self.assertEqual(self.orch.calls, [])

    def test_orchestrator_failure_sends_error_reply(self):
        self.orch.raises = True
        self.post(activity())
        self.assertTrue(wait_for(lambda: len(self.net.connector("message")) == 1))
        self.assertEqual(self.messages()[0]["text"], tc.ERROR_REPLY)

    # -- gate 0/1 --------------------------------------------------------

    def test_wrong_path_404(self):
        status, _ = self.post(activity(), path="/api/other")
        self.assertEqual(status, 404)
        conn = http.client.HTTPConnection("127.0.0.1", self.ch.bound_port, timeout=5)
        conn.request("GET", "/")
        self.assertEqual(conn.getresponse().status, 404)
        conn.close()
        self.assertEqual(self.orch.calls, [])

    def test_get_health(self):
        conn = http.client.HTTPConnection("127.0.0.1", self.ch.bound_port, timeout=5)
        conn.request("GET", "/api/teams")
        r = conn.getresponse()
        self.assertEqual((r.status, r.read()), (200, b"ok"))
        self.assertNotIn("Python", r.getheader("Server") or "")
        conn.close()

    def test_oversize_rejected_before_body_read(self):
        req = (b"POST /api/teams HTTP/1.1\r\nHost: x\r\nContent-Type: application/json\r\n"
               b"Content-Length: 70000\r\nAuthorization: Bearer x\r\n\r\n")
        data, elapsed = self.raw(req)            # no body ever sent
        self.assertTrue(data.startswith(b"HTTP/1.0 413"), data[:40])
        self.assertLess(elapsed, 2.0)
        self.assertEqual(self.net.calls, [])     # did not even reach JWKS

    def test_missing_content_length_411(self):
        data, _ = self.raw(b"POST /api/teams HTTP/1.1\r\nHost: x\r\nContent-Type: application/json\r\n\r\n")
        self.assertTrue(data.startswith(b"HTTP/1.0 411"), data[:40])

    def test_chunked_411(self):
        data, _ = self.raw(b"POST /api/teams HTTP/1.1\r\nHost: x\r\nContent-Type: application/json\r\n"
                           b"Transfer-Encoding: chunked\r\n\r\n5\r\nhello\r\n0\r\n\r\n")
        self.assertTrue(data.startswith(b"HTTP/1.0 411"), data[:40])

    def test_bad_content_type_and_json(self):
        st, _ = self.post(activity(), headers={"Content-Type": "text/plain"})
        self.assertEqual(st, 415)
        st, _ = self.post(None, raw_body=b"not json", token="x.y.z")
        self.assertEqual(st, 400)
        st, _ = self.post(None, raw_body=b"[1,2]", token="x.y.z")
        self.assertEqual(st, 400)

    # -- gate 2 over the wire -------------------------------------------

    def test_auth_failures_over_http(self):
        st, _ = self.post(activity(), token=False)
        self.assertEqual(st, 401)
        st, _ = self.post(activity(), token=make_token(KEYS["a"], claims(time.time()),
                                                       signer=KEYS["other"]))
        self.assertEqual(st, 401)
        st, _ = self.post(activity(), token=self.token(KEYS["b"]))
        self.assertEqual(st, 403)
        st, _ = self.post(activity(), token=self.token(aud=OTHER_USER))
        self.assertEqual(st, 403)
        self.assertEqual(self.orch.calls, [])
        self.assertEqual(self.net.connector(), [])

    # -- gate 3 ----------------------------------------------------------

    def assertDropped(self, act, stat):
        status, body = self.post(act)
        self.assertEqual((status, body), (200, b""))
        self.assertEqual(self.ch.stats["drop_" + stat], 1, dict(self.ch.stats))
        time.sleep(0.2)
        self.assertEqual(self.orch.calls, [])
        self.assertEqual(self.net.connector(), [])
        self.assertEqual(self.net.token_calls(), [])

    def test_wrong_conversation_tenant(self):
        a = activity()
        a["conversation"]["tenantId"] = OTHER_TENANT
        self.assertDropped(a, "tenant")

    def test_wrong_channeldata_tenant(self):
        self.assertDropped(activity(channelData={"tenant": {"id": OTHER_TENANT}}), "tenant")

    def test_wrong_aad_object_id(self):
        self.assertDropped(activity(**{"from": {"id": "29:x", "aadObjectId": OTHER_USER}}), "sender")
        self.assertFalse(any("status" in line for line in self.capture.lines))

    def test_group_chat_dropped(self):
        a = activity()
        a["conversation"]["conversationType"] = "groupChat"
        self.assertDropped(a, "not_personal")

    def test_channel_conversation_dropped(self):
        a = activity()
        a["conversation"]["conversationType"] = "channel"
        self.assertDropped(a, "not_personal")

    def test_install_events_acked_and_ignored(self):
        for t in ("conversationUpdate", "installationUpdate", "messageReaction"):
            st, _ = self.post(activity(type=t, id="ev-" + t))
            self.assertEqual(st, 200)
        self.assertEqual(self.ch.stats["ignored_type"], 3)
        self.assertEqual(self.orch.calls, [])

    def test_service_url_host_not_allowlisted_no_token_ever_sent(self):
        st, _ = self.post(activity(serviceUrl=EVIL_SERVICE_URL))   # JWT claim matches it
        self.assertEqual(st, 200)
        self.assertEqual(self.ch.stats["drop_service_url_host"], 1)
        # Second lock: even a job that skipped admission cannot carry the token there.
        job = tc._Job(EVIL_SERVICE_URL, "a:1convid", "1", "status", False)
        self.assertFalse(self.ch._post_activity(job, {"type": "message", "text": "x"}))
        self.assertFalse(self.ch._send_text(job, "x"))
        for url in ("http://smba.trafficmanager.net/amer/",
                    "https://smba.trafficmanager.net@evil.example.net/",
                    "https://smba.trafficmanager.net.evil.example.net/",
                    "https://smba.trafficmanager.net:8443/",
                    "https://evil.example.net/?h=smba.trafficmanager.net"):
            self.assertFalse(self.ch._service_url_ok(url), url)
        time.sleep(0.2)
        self.assertEqual(self.orch.calls, [])
        self.assertFalse(any("evil" in c.url for c in self.net.calls))
        self.assertFalse(any("Authorization" in c.headers for c in self.net.calls
                             if not c.url.startswith("https://login.")))
        self.assertEqual(self.net.token_calls(), [])

    # -- gate 4 ----------------------------------------------------------

    def test_replay_dedupe(self):
        a = activity()
        self.post(a)
        self.assertTrue(wait_for(lambda: len(self.net.connector("message")) == 1))
        st, _ = self.post(a)
        self.assertEqual(st, 200)
        time.sleep(0.3)
        self.assertEqual(len(self.orch.calls), 1)
        self.assertEqual(self.ch.stats["drop_duplicate"], 1)

    def test_rate_cap(self):
        ch = self.make_channel(rate_per_min=2)
        for i in range(3):
            st, _ = self.post(activity(id=f"r{i}"), ch=ch)
            self.assertEqual(st, 200)
        self.assertTrue(wait_for(lambda: len(self.net.connector("message")) == 2))
        time.sleep(0.3)
        self.assertEqual(len(self.orch.calls), 2)
        self.assertEqual(ch.stats["drop_rate_cap"], 1)

    # -- reply path ------------------------------------------------------

    def test_401_refresh_and_retry_once(self):
        self.net.message_statuses.extend([401, 201])
        self.post(activity())
        self.assertTrue(wait_for(lambda: len(self.net.connector("message")) == 2))
        msgs = self.net.connector("message")
        self.assertEqual(msgs[0].headers["Authorization"], "Bearer SECRET-TOKEN-1-eyJhbGciOi")
        self.assertEqual(msgs[1].headers["Authorization"], "Bearer SECRET-TOKEN-2-eyJhbGciOi")
        self.assertEqual(len(self.net.token_calls()), 2)
        self.assertEqual(self.ch.stats["send_ok"], 2)  # typing + retried message

    def test_401_twice_gives_up(self):
        self.net.message_statuses.extend([401, 401, 201])
        self.post(activity())
        self.assertTrue(wait_for(lambda: self.ch.stats["send_http_error"] == 1))
        time.sleep(0.2)
        self.assertEqual(len(self.net.connector("message")), 2)

    def test_egress_credential_hit_withholds(self):
        self.orch.reply = "the key is ghp_abcdefghijklmnopqrstuvwxyz0123456789"
        self.scan.by_text = {"ghp_": SimpleNamespace(ok=False, degraded=False, disabled=False,
                                                     findings=[{"rule": "secret.github"}])}
        self.post(activity())
        self.assertTrue(wait_for(lambda: len(self.net.connector("message")) == 1))
        self.assertEqual(self.messages()[0]["text"], tc.WITHHELD_CREDENTIAL)
        self.assertFalse(any(b"ghp_" in (c.body or b"") for c in self.net.calls))

    def test_token_secret_and_text_never_logged(self):
        self.net.message_statuses.extend([401, 201])
        phrase = "status zebra-quokka-phrase"
        tok = self.token()
        self.post(activity(text=phrase), token=tok)
        self.assertTrue(wait_for(lambda: len(self.net.connector("message")) == 2))
        self.post(activity(id="bad-auth"), token=tok[:-4] + "AAAA")
        self.net.token_status = 401
        self.ch._tokens.invalidate()
        self.post(activity(id="tok-fail"))
        self.assertTrue(wait_for(lambda: self.ch.stats["send_token_error"] >= 1))
        time.sleep(0.2)
        blob = "\n".join(self.capture.lines)
        self.assertTrue(self.capture.lines)  # we did capture the channel's logging
        for secret in (APP_PASSWORD, "SECRET-TOKEN", tok, tok.split(".")[2], "zebra-quokka",
                       "AADSTS"):
            self.assertNotIn(secret, blob)

    # -- start-up refusals ----------------------------------------------

    def test_start_refusals(self):
        base = dict(app_id=APP_ID, app_password=APP_PASSWORD, tenant_id=TENANT,
                    allowed_aad_object_ids=[USER], orchestrator=self.orch, port=0,
                    fetcher=self.net, scan_fn=self.scan)
        for over in ({"host": "0.0.0.0"}, {"host": "100.64.0.1"},
                     {"allowed_aad_object_ids": []}, {"allowed_aad_object_ids": ["not-a-guid"]},
                     {"tenant_id": ""}, {"tenant_id": "common"}, {"app_password": ""},
                     {"app_id": ""}, {"service_url_hosts": []}, {"path": "api/teams"},
                     {"path": "/api teams"}):
            kw = dict(base)
            kw.update(over)
            ch = tc.TeamsChannel(**kw)
            self.assertFalse(ch.start(), over)
            ch.stop()

    def test_build_from_env(self):
        os.environ.pop("TFD_TEST_ID", None)
        os.environ.pop("TFD_TEST_PW", None)
        self.assertIsNone(tc.build_from_env("TFD_TEST_ID", "TFD_TEST_PW", TENANT, [USER], self.orch))
        os.environ["TFD_TEST_ID"] = APP_ID
        os.environ["TFD_TEST_PW"] = APP_PASSWORD
        try:
            ch = tc.build_from_env("TFD_TEST_ID", "TFD_TEST_PW", TENANT, [USER], self.orch,
                                   port=0, path="/teams-in", require_remote_floor=False)
            self.assertIsInstance(ch, tc.TeamsChannel)
            self.assertEqual(ch.path, "/teams-in")
            self.assertNotIn(APP_PASSWORD, repr(ch))
        finally:
            os.environ.pop("TFD_TEST_ID", None)
            os.environ.pop("TFD_TEST_PW", None)

    def test_configured_path_and_trailing_slash(self):
        ch = self.make_channel(path="/teams/")
        self.assertEqual(ch.path, "/teams")
        st, _ = self.post(activity(id="p1"), ch=ch, path="/teams")
        self.assertEqual(st, 200)
        st, _ = self.post(activity(id="p2"), ch=ch, path="/teams/")
        self.assertEqual(st, 200)
        st, _ = self.post(activity(id="p3"), ch=ch, path="/api/teams")
        self.assertEqual(st, 404)

    # -- ultron 2026-10-21 fix pass: listener hardening (P2-1, P3-3) ----

    def get_status(self, ch):
        conn = http.client.HTTPConnection("127.0.0.1", ch.bound_port, timeout=5)
        try:
            conn.request("GET", "/api/teams")
            r = conn.getresponse()
            return r.status, r.read(), r.getheader("Server")
        finally:
            conn.close()

    @staticmethod
    def handler_threads():
        return sum(1 for t in threading.enumerate() if "process_request_thread" in t.name)

    @staticmethod
    def closed_by_peer(s, timeout):
        """True if the server closes `s` within `timeout` s (EOF or reset)."""
        s.settimeout(timeout)
        try:
            return s.recv(1) == b""
        except socket.timeout:
            return False
        except OSError:
            return True

    def test_listener_defaults_match_audit(self):
        self.assertEqual((tc.MAX_CONNECTIONS, tc.REQUEST_DEADLINE_S, tc.SOCKET_TIMEOUT_S),
                         (32, 15.0, 5.0))
        srv = self.ch._server
        self.assertIsInstance(srv, tc._CappedServer)
        self.assertFalse(srv.allow_reuse_address)
        self.assertEqual(srv._max, 32)
        self.assertEqual(srv._deadline_s, 15.0)
        self.assertEqual(srv.RequestHandlerClass.timeout, 5.0)
        self.assertEqual(srv.RequestHandlerClass.protocol_version, "HTTP/1.0")
        if hasattr(socket, "SO_EXCLUSIVEADDRUSE"):
            self.assertNotEqual(
                srv.socket.getsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE), 0)

    def test_trickling_client_closed_by_whole_request_deadline(self):
        # Default config. One header byte per second never trips the 5 s
        # per-read timeout; only the 15 s whole-request deadline can end it.
        s = socket.create_connection(("127.0.0.1", self.ch.bound_port), timeout=3)
        t0 = time.time()
        closed_at = None
        try:
            s.sendall(b"POST /api/teams HTTP/1.1\r\nHost: x\r\nX-Slow: ")
            while time.time() - t0 < 19:
                try:
                    s.sendall(b"a")
                except OSError:
                    closed_at = time.time() - t0
                    break
                if self.closed_by_peer(s, 1.0):
                    closed_at = time.time() - t0
                    break
        finally:
            s.close()
        self.assertIsNotNone(closed_at, "trickling client was still connected after 19 s")
        self.assertGreater(closed_at, 13.0)
        self.assertLess(closed_at, 17.5)

    def test_idle_read_closed_by_per_read_timeout(self):
        ch = self.make_channel(read_timeout_s=1.0, request_deadline_s=30)
        s = socket.create_connection(("127.0.0.1", ch.bound_port), timeout=3)
        t0 = time.time()
        try:
            s.sendall(b"POST /api/teams HTTP/1.1\r\n")      # then silence
            self.assertTrue(self.closed_by_peer(s, 4.0))
        finally:
            s.close()
        self.assertLess(time.time() - t0, 3.0)

    def test_connection_cap_refuses_without_a_thread(self):
        ch = self.make_channel(read_timeout_s=30, request_deadline_s=30)
        base_threads = self.handler_threads()
        held = []
        try:
            for _ in range(32):
                s = socket.create_connection(("127.0.0.1", ch.bound_port), timeout=3)
                s.sendall(b"GET /api/teams HTTP/1.1\r\n")    # partial: holds its slot
                held.append(s)
            self.assertTrue(wait_for(lambda: ch._server.active == 32), ch._server.active)
            self.assertEqual(self.handler_threads() - base_threads, 32)
            for i in range(3):                                # 33rd, 34th, 35th
                extra = socket.create_connection(("127.0.0.1", ch.bound_port), timeout=3)
                try:
                    self.assertTrue(self.closed_by_peer(extra, 3.0), f"over-cap conn {i} held")
                finally:
                    extra.close()
            self.assertEqual(ch.stats["conn_refused_cap"], 3)
            self.assertEqual(self.handler_threads() - base_threads, 32)
            self.assertEqual(sum("connection cap" in ln for ln in self.capture.lines), 1)
        finally:
            for s in held:
                s.close()
        self.assertTrue(wait_for(lambda: ch._server.active == 0, timeout=10), ch._server.active)
        self.assertEqual(self.get_status(ch)[:2], (200, b"ok"))

    def test_restart_rebinds_same_port_and_port_is_exclusive(self):
        first = self.make_channel()
        self.assertEqual(self.get_status(first)[:2], (200, b"ok"))  # leaves TIME_WAIT behind
        port = first.bound_port
        first.stop()
        second = self.make_channel(port=port)                     # asserts start() is True
        self.assertEqual(second.bound_port, port)
        self.assertEqual(self.get_status(second)[:2], (200, b"ok"))
        # P3-3: a co-resident process asking for SO_REUSEADDR cannot share the port.
        thief = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        try:
            thief.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            with self.assertRaises(OSError):
                thief.bind(("127.0.0.1", port))
        finally:
            thief.close()

    # -- P3-1 / P3-2 ------------------------------------------------------

    def test_deep_nesting_is_a_400_not_a_traceback(self):
        st, _ = self.post(None, raw_body=b"[" * 60000, token="x.y.z")
        self.assertEqual(st, 400)
        self.assertEqual(self.ch.stats["reject_json"], 1)
        self.assertEqual(self.ch.stats["handler_error"], 0)
        self.assertEqual(self.net.calls, [])

    def test_no_server_header_or_stdlib_error_page(self):
        st, body, server = self.get_status(self.ch)
        self.assertEqual((st, body), (200, b"ok"))
        self.assertIsNone(server)
        for req in (b"PUT /api/teams HTTP/1.0\r\n\r\n",       # 501 via the stdlib error path
                    b"GET /nope HTTP/1.0\r\n\r\n"):            # 404 via ours
            s = socket.create_connection(("127.0.0.1", self.ch.bound_port), timeout=3)
            data = b""
            try:
                s.sendall(req)
                while True:
                    chunk = s.recv(4096)
                    if not chunk:
                        break
                    data += chunk
            finally:
                s.close()
            self.assertTrue(data.startswith(b"HTTP/1.0 "), data[:40])
            head = data.split(b"\r\n\r\n", 1)[0].lower()
            self.assertNotIn(b"\r\nserver:", head, data[:200])
            for tell in (b"python", b"basehttp", b"error code explanation", b"teams-front-door"):
                self.assertNotIn(tell, data.lower(), data[:200])

    # -- P2-2: throttled reject logging ---------------------------------

    def lines_with(self, needle):
        return [ln for ln in self.capture.lines if needle in ln]

    def test_unauthenticated_flood_writes_one_line(self):
        for i in range(50):
            st, _ = self.post(activity(id=f"u{i}"), token=False)
            self.assertEqual(st, 401)
        for i in range(10):
            st, _ = self.post(activity(id=f"s{i}"),
                              token=make_token(KEYS["a"], claims(time.time()), signer=KEYS["other"]))
            self.assertEqual(st, 401)
        self.assertEqual(self.ch.stats["auth_authorization_header_count"], 50)
        self.assertEqual(self.ch.stats["auth_bad_signature"], 10)
        self.assertEqual(len(self.lines_with("Teams rejected")), 1, self.lines_with("Teams rejected"))

    def test_auth_exception_flood_writes_one_line(self):
        def boom(*a, **k):
            raise RuntimeError("unexpected")
        self.ch._auth.authenticate = boom
        for i in range(20):
            st, _ = self.post(activity(id=f"e{i}"), token="x.y.z")
            self.assertEqual(st, 401)
        self.assertEqual(self.ch.stats["auth_error"], 20)
        self.assertEqual(len(self.lines_with("Teams auth raised")), 1)

    def test_reject_window_rolls_over_with_suppressed_count(self):
        clock = Clock(time.time())
        ch = self.make_channel(clock=clock)
        for i in range(3):
            self.post(activity(id=f"w{i}"), token=False, ch=ch)
        self.assertEqual(len(self.lines_with("Teams rejected")), 1)
        clock.t += tc.LOG_WINDOW_S + 1
        self.post(activity(id="w3"), token=False, ch=ch)
        got = self.lines_with("Teams rejected")
        self.assertEqual(len(got), 2)
        self.assertIn("2 more since the last line", got[-1])
        self.assertIn("'auth_authorization_header_count': 4", got[-1])

    def test_drop_flood_writes_one_line_per_reason(self):
        for i in range(10):
            self.post(activity(id=f"d{i}", **{"from": {"id": "29:x", "aadObjectId": OTHER_USER}}))
        self.assertEqual(self.ch.stats["drop_sender"], 10)
        self.assertEqual(len(self.lines_with("Teams drop: sender")), 1)

    # -- P1-2: the Seton Hall tenant is refused --------------------------

    def test_seton_hall_tenant_refused(self):
        shu = "51f07c22-53b7-44df-b97c-a13261d71075"
        self.assertIn(shu, tc.REFUSED_TENANT_IDS)
        for v in (shu, shu.upper(), "{" + shu + "}", " {" + shu.upper() + "} "):
            ch = tc.TeamsChannel(app_id=APP_ID, app_password=APP_PASSWORD, tenant_id=v,
                                 allowed_aad_object_ids=[USER], orchestrator=self.orch, port=0,
                                 fetcher=self.net, scan_fn=self.scan)
            self.assertIn("Seton Hall", ch._refusal() or "", v)
            self.assertFalse(ch.start(), v)
            ch.stop()

    # -- 2026-10-21 Kenneth override: SHU accepted only by exact opt-in ------

    def _shu_channel(self, accept):
        shu = "51f07c22-53b7-44df-b97c-a13261d71075"
        # A TOTP seed is mandatory on the override (SHU fix pass); supplied here so
        # these tests keep testing the opt-in itself.
        return tc.TeamsChannel(app_id=APP_ID, app_password=APP_PASSWORD, tenant_id=shu,
                               allowed_aad_object_ids=[USER], orchestrator=self.orch, port=0,
                               fetcher=self.net, scan_fn=self.scan, accept_refused_tenant=accept,
                               totp_seed=SEED,
                               totp_state_path=str(Path(_tmpdir(self)) / "totp-state.json"))

    def test_refused_tenant_override_needs_exact_guid(self):
        shu = "51f07c22-53b7-44df-b97c-a13261d71075"
        for accept in (shu, shu.upper(), " " + shu + " "):
            self.assertIsNone(self._shu_channel(accept)._refusal(), accept)
        # Strict: only a plain GUID opts in; braces, booleans, other GUIDs refuse.
        for accept in ("", "yes", "true", "1", TENANT, shu[:-1] + "6", "{" + shu + "}"):
            self.assertIn("Seton Hall", self._shu_channel(accept)._refusal() or "", accept)

    def test_override_does_not_unlock_other_tenants_or_checks(self):
        shu = "51f07c22-53b7-44df-b97c-a13261d71075"
        # Accepting SHU does nothing for a different tenant, and the remaining
        # gates (empty allowlist) still refuse.
        ch = tc.TeamsChannel(app_id=APP_ID, app_password=APP_PASSWORD, tenant_id=shu,
                             allowed_aad_object_ids=[], orchestrator=self.orch, port=0,
                             fetcher=self.net, scan_fn=self.scan, accept_refused_tenant=shu,
                             totp_seed=SEED)
        self.assertIn("allowed_aad_object_ids", ch._refusal() or "")

    def test_build_from_env_refuses_without_remote_floor(self):
        os.environ["TFD_TEST_ID"] = APP_ID
        os.environ["TFD_TEST_PW"] = APP_PASSWORD
        try:
            self.assertFalse(tc.remote_floor_present(self.orch))
            self.assertIsNone(tc.build_from_env("TFD_TEST_ID", "TFD_TEST_PW", TENANT, [USER],
                                                self.orch, port=0))
            self.assertNotIn("TFD_TEST_PW", os.environ)   # popped even on refusal
        finally:
            os.environ.pop("TFD_TEST_ID", None)
            os.environ.pop("TFD_TEST_PW", None)


    # -- P2-3: the secret leaves the environment -------------------------

    @staticmethod
    def child_sees(name):
        import subprocess
        out = subprocess.run(
            [sys.executable, "-I", "-c",
             f"import os, sys; sys.stdout.write(repr(os.environ.get({name!r})))"],
            capture_output=True, text=True, timeout=60)
        return out.stdout.strip()

    def test_build_from_env_pops_credentials_from_environment(self):
        os.environ["TFD_TEST_ID"] = APP_ID
        os.environ["TFD_TEST_PW"] = APP_PASSWORD
        try:
            # Control: before the build a child process does inherit the secret.
            self.assertEqual(self.child_sees("TFD_TEST_PW"), repr(APP_PASSWORD))
            ch = tc.build_from_env("TFD_TEST_ID", "TFD_TEST_PW", TENANT, [USER], self.orch, port=0,
                                   require_remote_floor=False)
            self.assertIsInstance(ch, tc.TeamsChannel)
            self.assertIsNotNone(ch._tokens)            # the secret still reached the token client
            self.assertNotIn("TFD_TEST_PW", os.environ)
            self.assertNotIn("TFD_TEST_ID", os.environ)
            self.assertEqual(self.child_sees("TFD_TEST_PW"), "None")
            # Half-configured env: no channel, and the secret is still removed.
            os.environ["TFD_TEST_PW"] = APP_PASSWORD
            self.assertIsNone(tc.build_from_env("TFD_TEST_ID", "TFD_TEST_PW", TENANT, [USER],
                                                self.orch))
            self.assertNotIn("TFD_TEST_PW", os.environ)
        finally:
            os.environ.pop("TFD_TEST_ID", None)
            os.environ.pop("TFD_TEST_PW", None)


# ---------------------------------------------------------------------------
# SHU fix pass (ultron 2026-10-21): F6 interlock, F7 reply policy, TOTP step-up
# ---------------------------------------------------------------------------

SHU = "51f07c22-53b7-44df-b97c-a13261d71075"
SEED_KEY = b"0123456789abcdefghij"                       # 20 bytes, test-only
SEED = base64.b32encode(SEED_KEY).decode("ascii")        # GAYTEMZUGU3DOOBZMFRGGZDFMZTWQ2LK
RFC_KEY = b"12345678901234567890"                         # RFC 6238 appendix B, SHA1


def code_at(t, key=SEED_KEY):
    return tc.totp_code(key, int(t // 30))


def _tmpdir(testcase):
    import shutil
    import tempfile
    d = tempfile.mkdtemp(prefix="tfd-totp-")
    testcase.addCleanup(shutil.rmtree, d, True)
    return d


class TestRemoteFloorF6(unittest.TestCase):
    """remote_floor_present() against a fake package mirroring jarvis_voice."""

    PKGNAME = "fake_floor_pkg"

    def setUp(self):
        pkg = types.ModuleType(self.PKGNAME)
        pkg.__path__ = []
        orch = types.ModuleType(self.PKGNAME + ".orchestrator")
        orch.__package__ = self.PKGNAME
        bridge = types.ModuleType(self.PKGNAME + ".app_bridge")
        orch._is_remote = lambda ch: ch not in ("voice", "text")
        orch._REMOTE_AGENT_TOOLS = "Read Grep Glob WebSearch"
        orch._REMOTE_BUILTIN_TOOLS = "Read,Grep,Glob,WebSearch"
        orch._REMOTE_DENY = ("Bash", "PowerShell", "WebFetch", "SendMessage", "RemoteTrigger")
        orch._REMOTE_CAPTURE_PATH = "inbox/remote-captures.md"
        bridge._REMOTE_READONLY_TOOLS = ("mcp__claude_ai_Google_Calendar__list_events",)
        self.mods = {self.PKGNAME: pkg, orch.__name__: orch, bridge.__name__: bridge}
        sys.modules.update(self.mods)
        self.addCleanup(lambda: [sys.modules.pop(n, None) for n in self.mods])
        self.orch_mod, self.bridge = orch, bridge
        self.Orch = type("Orchestrator", (), {"__module__": orch.__name__})

    def present(self):
        return tc.remote_floor_present(self.Orch())

    def test_full_floor_detected(self):
        self.assertTrue(self.present())

    def test_old_floor_without_f1_f3_markers_refused(self):
        # The exact build ultron probed live (P1-A): passes the old check, still leaks.
        del self.orch_mod._REMOTE_BUILTIN_TOOLS
        self.orch_mod._REMOTE_DENY = ("Bash", "WebFetch")
        del self.orch_mod._REMOTE_CAPTURE_PATH
        self.assertFalse(self.present())

    def test_builtin_tools_must_be_exact(self):
        for v in (None, "", "Read,Grep,Glob,WebSearch,Bash", "Read Grep Glob WebSearch",
                  "Read,Grep,Glob,WebSearch,PowerShell", ["Read", "Grep", "Glob", "WebSearch"]):
            self.orch_mod._REMOTE_BUILTIN_TOOLS = v
            self.assertFalse(self.present(), v)
        del self.orch_mod._REMOTE_BUILTIN_TOOLS
        self.assertFalse(self.present())

    def test_deny_needs_powershell_and_sendmessage(self):
        for deny in (("Bash", "WebFetch", "SendMessage"), ("Bash", "WebFetch", "PowerShell"),
                     ("PowerShell", "WebFetch", "SendMessage"),
                     ("Bash", "PowerShell", "SendMessage")):
            self.orch_mod._REMOTE_DENY = deny
            self.assertFalse(self.present(), deny)

    def test_deny_as_string_is_not_a_substring_test(self):
        self.orch_mod._REMOTE_DENY = "Bash PowerShell WebFetch SendMessage"
        self.assertFalse(self.present())

    def test_capture_path_required(self):
        for v in (None, "", "   ", 7):
            self.orch_mod._REMOTE_CAPTURE_PATH = v
            self.assertFalse(self.present(), v)
        del self.orch_mod._REMOTE_CAPTURE_PATH
        self.assertFalse(self.present())

    def test_app_bridge_remote_allowlist_required(self):
        for v in (None, (), [], "mcp__x", ("",), (3,)):
            self.bridge._REMOTE_READONLY_TOOLS = v
            self.assertFalse(self.present(), v)
        del self.bridge._REMOTE_READONLY_TOOLS
        self.assertFalse(self.present())

    def test_app_bridge_missing_fails_closed(self):
        sys.modules.pop(self.PKGNAME + ".app_bridge")
        # The import fallback finds nothing (empty __path__): not proven, so False.
        self.assertFalse(self.present())

    def test_orchestrator_without_package_fails_closed(self):
        mod = types.ModuleType("fake_floor_flat")
        for name in ("_is_remote", "_REMOTE_AGENT_TOOLS", "_REMOTE_BUILTIN_TOOLS",
                     "_REMOTE_DENY", "_REMOTE_CAPTURE_PATH"):
            setattr(mod, name, getattr(self.orch_mod, name))
        sys.modules["fake_floor_flat"] = mod
        self.addCleanup(sys.modules.pop, "fake_floor_flat", None)
        flat = type("Orchestrator", (), {"__module__": "fake_floor_flat"})
        self.assertFalse(tc.remote_floor_present(flat()))

    def test_classification_and_tools_still_checked(self):
        self.orch_mod._REMOTE_AGENT_TOOLS = "Read Grep Glob Bash"
        self.assertFalse(self.present())
        self.orch_mod._REMOTE_AGENT_TOOLS = "Read Grep Glob WebSearch"
        self.orch_mod._is_remote = lambda ch: False
        self.assertFalse(self.present())

        def boom(ch):
            raise RuntimeError("x")
        self.orch_mod._is_remote = boom
        self.assertFalse(self.present())

    def test_build_from_env_builds_only_with_full_floor(self):
        os.environ["TFD_TEST_ID"] = APP_ID
        os.environ["TFD_TEST_PW"] = APP_PASSWORD
        try:
            self.assertIsInstance(tc.build_from_env("TFD_TEST_ID", "TFD_TEST_PW", TENANT, [USER],
                                                    self.Orch(), port=0), tc.TeamsChannel)
            os.environ["TFD_TEST_ID"] = APP_ID
            os.environ["TFD_TEST_PW"] = APP_PASSWORD
            del self.bridge._REMOTE_READONLY_TOOLS
            self.assertIsNone(tc.build_from_env("TFD_TEST_ID", "TFD_TEST_PW", TENANT, [USER],
                                                self.Orch(), port=0))
        finally:
            os.environ.pop("TFD_TEST_ID", None)
            os.environ.pop("TFD_TEST_PW", None)


class TestRefusedTenantScreen(unittest.TestCase):
    """F7: mask, cap, re-scan and withhold classes (unit level)."""

    def v(self, **kw):
        d = dict(ok=True, findings=[], warnings=[], degraded=False, disabled=False)
        d.update(kw)
        return SimpleNamespace(**d)

    def test_mask_email_phone_address(self):
        raw = ("Email bob.smith@example.com or call (973) 555-1234 or +44 20 7946 0958; "
               "office at 400 South Orange Ave, also 1-800-555-0199.")
        out = tc.mask_pii(raw)
        for leaked in ("bob.smith", "example.com", "973", "555-1234", "7946", "0958",
                       "400 South Orange", "800-555"):
            self.assertNotIn(leaked, out)
        self.assertEqual(out.count("[email]"), 1)
        self.assertEqual(out.count("[phone]"), 3)
        self.assertEqual(out.count("[address]"), 1)
        self.assertEqual(tc.pii_rescan(out), [])

    def test_fold_defeats_zero_width_and_fullwidth_evasion(self):
        scan = FakeScan()
        raw = "write to bob\u200b@exa\u00admple.com or \uff19\uff17\uff13\u2013555\u20131234"
        text, outcome = tc.screen_reply_refused_tenant(raw, scan)
        self.assertEqual(outcome, "clean")
        self.assertEqual(text, "write to [email] or [phone]")
        self.assertEqual(scan.texts, [text])          # the guard re-scans the MASKED text

    def test_clean_text_passes_unchanged(self):
        scan = FakeScan()
        self.assertEqual(tc.screen_reply_refused_tenant("All green, sir.", scan),
                         ("All green, sir.", "clean"))

    def test_withhold_classes_from_the_guard(self):
        for rule, expect in (("secret.github", tc.WITHHELD_CREDENTIAL),
                             ("secret.entropy", tc.WITHHELD_CREDENTIAL),
                             ("pii.ssn", tc.WITHHELD_REFUSED_TENANT),
                             ("pii.card", tc.WITHHELD_REFUSED_TENANT),
                             ("host.winpath", tc.WITHHELD_REFUSED_TENANT),
                             ("host.unixhome", tc.WITHHELD_REFUSED_TENANT),
                             ("host.localappdata", tc.WITHHELD_REFUSED_TENANT)):
            verdict = self.v(ok=False, findings=[{"rule": "identity.term"}, {"rule": rule}])
            text, _ = tc.screen_reply_refused_tenant("harmless", lambda t, vv=verdict: vv)
            self.assertEqual(text, expect, rule)

    def test_ssn_and_card_withheld_locally_before_the_guard(self):
        for raw in ("ssn 123-45-6789", "card 4111 1111 1111 1111", "card 5555555555554444"):
            scan = FakeScan()
            text, outcome = tc.screen_reply_refused_tenant(raw, scan)
            self.assertEqual((text, outcome), (tc.WITHHELD_REFUSED_TENANT, "withheld_class"), raw)
            self.assertEqual(scan.texts, [], raw)

    def test_guard_rescan_pii_withholds(self):
        # The guard's extra views (deconfused / url-decoded / base64) can still find
        # an address the Python mask can't see: fail closed.
        verdict = self.v(ok=False, findings=[{"rule": "pii.email", "view": "urldecoded"}])
        self.assertEqual(tc.screen_reply_refused_tenant("bob%40example.com", lambda t: verdict),
                         (tc.WITHHELD_PII_SURVIVED, "pii"))

    def test_local_rescan_catches_a_mask_gap(self):
        # Simulate a mask bug (address masking dropped): the re-scan must withhold.
        old = tc._MASK_ORDER
        tc._MASK_ORDER = ("pii.email", "pii.phone.intl", "pii.phone.nanp")
        try:
            scan = FakeScan()
            self.assertEqual(tc.screen_reply_refused_tenant("at 400 South Orange Ave", scan),
                             (tc.WITHHELD_PII_SURVIVED, "pii"))
            self.assertEqual(scan.texts, [])
        finally:
            tc._MASK_ORDER = old

    def test_identity_findings_do_not_withhold(self):
        verdict = self.v(ok=False, findings=[{"rule": "identity.term"}, {"rule": "identity.role"}])
        self.assertEqual(tc.screen_reply_refused_tenant("JARVIS here", lambda t: verdict),
                         ("JARVIS here", "clean"))

    def test_guard_down_disabled_or_raising_withholds(self):
        def boom(t):
            raise RuntimeError("x")
        for fn in (lambda t: self.v(disabled=True), lambda t: self.v(ok=False, degraded=True),
                   lambda t: self.v(ok=False, findings=[{"rule": "guard.nonode"}]),
                   lambda t: self.v(ok=False), boom):
            self.assertEqual(tc.screen_reply_refused_tenant("x", fn),
                             (tc.WITHHELD_GUARD_DOWN, "degraded"))

    def test_cap_1200_after_masking(self):
        text, outcome = tc.screen_reply_refused_tenant("y" * 5000, FakeScan())
        self.assertEqual(outcome, "clean")
        self.assertEqual(len(text), 1200)
        self.assertTrue(text.endswith("[cut at 1200 chars; the full answer is on the box]"))
        exact = "z" * 1200
        self.assertEqual(tc.screen_reply_refused_tenant(exact, FakeScan())[0], exact)

    def test_regexes_mirror_guard_mjs(self):
        # Pin the patterns to the guard source so drift on either side is visible.
        guard = (HERE.parents[3] / "bin" / "revolver" / "lib" / "guard.mjs")
        if not guard.is_file():
            self.skipTest("guard.mjs not present (installed-copy run)")
        src = guard.read_text(encoding="utf-8")
        for rule, rx in tc._PII_RES.items():
            m = re.search(r"id: '" + re.escape(rule) + r"',\s*severity: '\w+',\s*re: /(.+?)/g,",
                          src)
            self.assertIsNotNone(m, rule)
            self.assertEqual(rx.pattern, m.group(1), rule)


class TestTotpPrimitives(unittest.TestCase):
    def test_rfc6238_vectors(self):
        # RFC 6238 appendix B (SHA1), last 6 of the 8-digit values.
        for t, expect in ((59, "287082"), (1111111109, "081804"), (1111111111, "050471"),
                          (1234567890, "005924"), (2000000000, "279037"),
                          (20000000000, "353130")):
            self.assertEqual(tc.totp_code(RFC_KEY, t // 30), expect, t)

    def test_seed_decoding(self):
        self.assertEqual(tc.decode_totp_seed(SEED), SEED_KEY)
        spaced = " ".join(SEED[i:i + 4] for i in range(0, len(SEED), 4)).lower()
        self.assertEqual(tc.decode_totp_seed(spaced), SEED_KEY)
        self.assertEqual(tc.decode_totp_seed(SEED + "===="), SEED_KEY)
        short = base64.b32encode(b"0123456789").decode()
        for bad in ("", "   ", short, SEED[:-1] + "1", SEED + "!", "not base32 at all"):
            self.assertIsNone(tc.decode_totp_seed(bad), bad)

    def test_default_state_path_is_outside_the_repo(self):
        p = tc.default_totp_state_path()
        self.assertEqual(p.name, "totp-state.json")
        self.assertEqual(p.parent.parts[-2:], ("jarvis", "teams"))
        repo = HERE.parents[3].resolve()
        self.assertNotIn(repo, p.resolve().parents)

    def test_us_eastern_date(self):
        def utc(*a):
            import datetime as d
            return d.datetime(*a, tzinfo=d.timezone.utc).timestamp()
        cases = (
            (utc(2026, 1, 15, 4, 59), "2026-01-14"),    # EST: 23:59 the day before
            (utc(2026, 1, 15, 5, 0), "2026-01-15"),
            (utc(2026, 3, 9, 4, 30), "2026-03-09"),     # EDT already (EST would say 03-08)
            (utc(2026, 3, 8, 6, 59), "2026-03-08"),
            (utc(2026, 7, 1, 3, 59), "2026-06-30"),
            (utc(2026, 7, 1, 4, 0), "2026-07-01"),
            (utc(2026, 11, 1, 5, 30), "2026-11-01"),    # still EDT
            (utc(2026, 11, 2, 4, 30), "2026-11-01"),    # EST again (EDT would say 11-02)
        )
        for ts, expect in cases:
            self.assertEqual(tc._us_eastern_date(ts), expect, ts)


class TestTotpGate(unittest.TestCase):
    def setUp(self):
        self.dir = _tmpdir(self)
        self.state = Path(self.dir) / "nested" / "totp-state.json"
        self.clock = Clock(T0)
        self.gate = self.new_gate()

    def new_gate(self):
        return tc.TotpGate(SEED_KEY, self.state, self.clock)

    def code(self, delta_steps=0):
        return code_at(self.clock.t + 30 * delta_steps)

    def test_no_code_is_locked(self):
        self.assertEqual(self.gate.check("status"), (None, "no_code"))
        self.assertEqual(self.gate.check(""), (None, "no_code"))

    def test_wrong_code_is_locked(self):
        wrong = str((int(self.code()) + 1) % 1_000_000).zfill(6)
        self.assertNotIn(wrong, {self.code(-1), self.code(0), self.code(1)})
        self.assertEqual(self.gate.check(wrong + " status"), (None, "bad_code"))

    def test_code_must_lead_and_be_separated(self):
        c = self.code()
        for text in ("status " + c, c + "status", "x" + c + " status", c[:5] + " status"):
            self.assertIsNone(self.gate.check(text)[0], text)

    def test_valid_code_unlocks_and_is_stripped(self):
        self.assertEqual(self.gate.check(self.code() + "  status\nand more"),
                         ("status\nand more", "unlocked"))
        self.assertEqual(json.loads(self.state.read_text())["last_counter"], int(T0 // 30))

    def test_code_only_unlocks_with_empty_text(self):
        self.assertEqual(self.gate.check(self.code()), ("", "unlocked"))

    def test_plus_minus_one_step_accepted(self):
        for delta in (-1, 1):
            gate = tc.TotpGate(SEED_KEY, Path(self.dir) / f"s{delta}.json", self.clock)
            self.assertEqual(gate.check(self.code(delta) + " go"), ("go", "unlocked"), delta)

    # -- cross-process safety (stark Phase A fix pass: shared counter with stepup.py) --

    def test_state_lock_held_elsewhere_fails_closed(self):
        old = tc._StateFileLock.TIMEOUT_S
        tc._StateFileLock.TIMEOUT_S = 0.2
        try:
            lockp = self.state.with_name(self.state.name + ".lock")
            with tc._StateFileLock(lockp):          # another holder (a second handle)
                self.assertEqual(self.gate.check(self.code() + " go"), (None, "state_error"))
            # Lock released: the same, still-unspent code now unlocks.
            self.assertEqual(self.gate.check(self.code() + " go"), ("go", "unlocked"))
        finally:
            tc._StateFileLock.TIMEOUT_S = old

    def test_save_uses_unique_temp_and_leaves_none(self):
        self.assertEqual(self.gate.check(self.code() + " go")[1], "unlocked")
        leftovers = [p.name for p in self.state.parent.iterdir() if p.name.endswith(".tmp")]
        self.assertEqual(leftovers, [])
        # A stale fixed-name temp from an old build must not block or be reused.
        (self.state.parent / (self.state.name + ".tmp")).write_text("junk", encoding="utf-8")
        self.clock.t += 60
        self.assertEqual(self.new_gate().check(self.code() + " go")[1], "unlocked")
        self.assertEqual(json.loads(self.state.read_text(encoding="utf-8"))["last_counter"],
                         int(self.clock.t // 30))

    def test_plus_minus_two_steps_rejected(self):
        for delta in (-2, 2, 3, -10):
            gate = tc.TotpGate(SEED_KEY, Path(self.dir) / f"r{delta}.json", self.clock)
            self.assertEqual(gate.check(self.code(delta) + " go"), (None, "bad_code"), delta)

    def test_replay_refused_after_restart(self):
        c = self.code()
        self.assertEqual(self.gate.check(c + " status")[1], "unlocked")
        # A restart (or an attacker holding an eDiscovery copy of the message)
        # replays the same code 10 s later: the persisted counter refuses it.
        self.clock.t += 10
        self.assertEqual(self.new_gate().check(c + " status"), (None, "replay"))

    def test_older_code_refused_once_a_newer_one_is_spent(self):
        self.assertEqual(self.gate.check(self.code(1) + " a")[1], "unlocked")
        fresh = self.new_gate()                    # re-locked by the restart
        self.assertEqual(fresh.check(self.code(0) + " b"), (None, "replay"))
        self.assertEqual(fresh.check(self.code(-1) + " c"), (None, "replay"))

    def test_window_open_for_4h_then_relocks(self):
        self.assertEqual(self.gate.check(self.code() + " a")[1], "unlocked")
        self.clock.t += 4 * 3600 - 1
        self.assertEqual(self.gate.check("still open"), ("still open", "open"))
        self.clock.t += 1
        self.assertEqual(self.gate.check("expired"), (None, "no_code"))
        self.assertEqual(self.gate.check(self.code() + " again"), ("again", "unlocked"))

    def test_inside_window_numeric_text_passes_and_fresh_code_is_spent(self):
        self.assertEqual(self.gate.check(self.code() + " a")[1], "unlocked")
        self.assertEqual(self.gate.check("123456 dollars"), ("123456 dollars", "open"))
        self.clock.t += 30
        nxt = self.code()
        self.assertEqual(self.gate.check(nxt + " b"), ("b", "unlocked"))
        self.assertEqual(json.loads(self.state.read_text())["last_counter"],
                         int(self.clock.t // 30))

    def test_corrupt_state_fails_closed(self):
        self.state.parent.mkdir(parents=True, exist_ok=True)
        for blob in (b"{not json", b"[]", b'{"last_counter": "9", "locked_day": "", '
                     b'"locked_count": 0}', b'{"last_counter": 1}'):
            self.state.write_bytes(blob)
            self.assertEqual(self.new_gate().check(self.code() + " status"),
                             (None, "state_error"), blob)
            self.assertEqual(self.state.read_bytes(), blob)   # not silently reset

    def test_unwritable_state_does_not_unlock(self):
        gate = self.new_gate()

        def refuse(st):
            raise OSError("read-only")
        gate._save = refuse
        self.assertEqual(gate.check(self.code() + " status"), (None, "state_error"))

    def test_lockout_threshold_logged_on_the_fourth(self):
        with self.assertLogs(tc.log, level="WARNING") as cm:
            for i in range(3):
                self.gate.check("status")
        self.assertFalse([r for r in cm.records if "TOTP lockout threshold" in r.getMessage()])
        with self.assertLogs(tc.log, level="ERROR") as cm:
            self.gate.check("status")
        hits = [r for r in cm.records if "TOTP lockout threshold" in r.getMessage()]
        self.assertEqual(len(hits), 1)
        self.assertEqual(hits[0].levelno, logging.ERROR)
        st = json.loads(self.state.read_text())
        self.assertEqual((st["locked_day"], st["locked_count"]),
                         (tc._us_eastern_date(self.clock.t), 4))
        # Persisted: a restart keeps counting from 4.
        with self.assertLogs(tc.log, level="WARNING") as cm:
            self.new_gate().check("status")
        self.assertIn("5 today ET", "\n".join(r.getMessage() for r in cm.records))

    def test_lockout_count_resets_next_et_day(self):
        for _ in range(3):
            self.gate.check("status")
        self.clock.t += 86400
        with self.assertLogs(tc.log, level="WARNING") as cm:
            self.gate.check("status")
        self.assertIn("1 today ET", "\n".join(r.getMessage() for r in cm.records))

    def test_hard_lock_after_ten(self):
        for _ in range(10):
            self.gate.check("status")
        self.assertEqual(self.gate.check(self.code() + " status"), (None, "hard_locked"))
        self.clock.t += 86400                      # next ET day: codes work again
        self.assertEqual(self.gate.check(self.code() + " status"), ("status", "unlocked"))

    def test_logs_never_carry_code_or_text(self):
        c = self.code()
        with self.assertLogs(tc.log, level="INFO") as cm:
            self.gate.check("secret-plan-zebra")
            self.gate.check(c + " secret-plan-quokka")
        blob = "\n".join(r.getMessage() for r in cm.records)
        for s in (c, "zebra", "quokka"):
            self.assertNotIn(s, blob)

    def test_repr_never_shows_the_key(self):
        self.assertNotIn(SEED, repr(self.gate))
        self.assertNotIn(SEED_KEY.decode(), repr(self.gate))


class TestShuAndTotpOverHttp(unittest.TestCase):
    """End to end through the real listener: TOTP gate, F7 policy, start refusals."""

    setUp = TestHttpChannel.setUp
    tearDown = TestHttpChannel.tearDown
    make_channel = TestHttpChannel.make_channel
    token = TestHttpChannel.token
    post = TestHttpChannel.post
    messages = TestHttpChannel.messages
    lines_with = TestHttpChannel.lines_with

    def state_path(self):
        return str(Path(_tmpdir(self)) / "totp-state.json")

    def shu_channel(self, **over):
        kw = dict(tenant_id=SHU, accept_refused_tenant=SHU, totp_seed=SEED,
                  totp_state_path=self.state_path())
        kw.update(over)
        return self.make_channel(**kw)

    @staticmethod
    def shu_activity(**over):
        a = activity(conversation={"conversationType": "personal", "tenantId": SHU,
                                   "id": "a:1convid"},
                     channelData={"tenant": {"id": SHU}})
        a.update(over)
        return a

    def wait_messages(self, n):
        self.assertTrue(wait_for(lambda: len(self.net.connector("message")) >= n))
        time.sleep(0.05)
        return self.messages()

    # -- TOTP ----------------------------------------------------------------

    def test_locked_never_reaches_handle(self):
        ch = self.shu_channel()
        self.post(self.shu_activity(text="status"), ch=ch)
        msgs = self.wait_messages(1)
        self.assertEqual([m["text"] for m in msgs], ["Locked."])
        self.assertEqual(self.orch.calls, [])
        self.assertEqual(self.net.connector("typing"), [])
        self.assertEqual(ch.stats["totp_no_code"], 1)

    def test_wrong_code_locked(self):
        ch = self.shu_channel()
        good = {code_at(time.time() + d) for d in (-30, 0, 30)}
        wrong = next(c for c in ("000000", "111111", "222222", "333333") if c not in good)
        self.post(self.shu_activity(text=wrong + " status"), ch=ch)
        self.assertEqual([m["text"] for m in self.wait_messages(1)], ["Locked."])
        self.assertEqual(self.orch.calls, [])

    def test_valid_code_stripped_then_window_open(self):
        ch = self.shu_channel()
        c = code_at(time.time())
        self.post(self.shu_activity(id="m1", text=f"{c} status"), ch=ch)
        self.wait_messages(1)
        self.post(self.shu_activity(id="m2", text="and the calendar"), ch=ch)
        self.wait_messages(2)
        self.assertEqual(self.orch.calls, [("status", "teams"), ("and the calendar", "teams")])
        self.assertFalse(any(c in t for t, _ in self.orch.calls))

    def test_code_only_message_unlocks_without_handle(self):
        ch = self.shu_channel()
        self.post(self.shu_activity(text=code_at(time.time())), ch=ch)
        self.assertEqual([m["text"] for m in self.wait_messages(1)], [tc.UNLOCKED_REPLY])
        self.assertEqual(self.orch.calls, [])

    def test_replayed_code_after_restart_locked(self):
        state = self.state_path()
        c = code_at(time.time())
        ch1 = self.shu_channel(totp_state_path=state)
        self.post(self.shu_activity(id="r1", text=f"{c} status"), ch=ch1)
        self.wait_messages(1)
        ch1.stop()
        ch2 = self.shu_channel(totp_state_path=state)     # restart: window gone, counter kept
        self.post(self.shu_activity(id="r2", text=f"{c} status"), ch=ch2)
        self.assertEqual(self.wait_messages(2)[-1]["text"], "Locked.")
        self.assertEqual(self.orch.calls, [("status", "teams")])

    def test_totp_optional_on_owned_tenant(self):
        ch = self.make_channel(totp_seed=SEED, totp_state_path=self.state_path())
        self.post(activity(text="status"), ch=ch)
        self.assertEqual([m["text"] for m in self.wait_messages(1)], ["Locked."])
        self.assertEqual(self.orch.calls, [])

    # -- start refusals ----------------------------------------------------

    def test_shu_without_seed_refuses_to_start(self):
        ch = tc.TeamsChannel(app_id=APP_ID, app_password=APP_PASSWORD, tenant_id=SHU,
                             allowed_aad_object_ids=[USER], orchestrator=self.orch, port=0,
                             fetcher=self.net, scan_fn=self.scan, accept_refused_tenant=SHU)
        self.assertIn(tc.TOTP_SEED_ENV, ch._refusal() or "")
        self.assertFalse(ch.start())
        ch.stop()

    def test_invalid_seed_refuses_on_any_tenant(self):
        for tenant, accept in ((TENANT, ""), (SHU, SHU)):
            ch = tc.TeamsChannel(app_id=APP_ID, app_password=APP_PASSWORD, tenant_id=tenant,
                                 allowed_aad_object_ids=[USER], orchestrator=self.orch, port=0,
                                 fetcher=self.net, scan_fn=self.scan, accept_refused_tenant=accept,
                                 totp_seed="NOT-BASE32-!!", totp_state_path=self.state_path())
            self.assertIn("base32", ch._refusal() or "", tenant)
            self.assertFalse(ch.start())
            ch.stop()

    def test_shu_with_seed_starts(self):
        self.assertIsNone(self.shu_channel()._refusal())

    def test_build_from_env_pops_and_uses_totp_seed(self):
        os.environ["TFD_TEST_ID"] = APP_ID
        os.environ["TFD_TEST_PW"] = APP_PASSWORD
        os.environ[tc.TOTP_SEED_ENV] = SEED
        os.environ[tc.ACCEPT_REFUSED_TENANT_ENV] = SHU
        try:
            self.assertEqual(TestHttpChannel.child_sees(tc.TOTP_SEED_ENV), repr(SEED))
            ch = tc.build_from_env("TFD_TEST_ID", "TFD_TEST_PW", SHU, [USER], self.orch, port=0,
                                   require_remote_floor=False, totp_state_path=self.state_path())
            self.assertIsInstance(ch, tc.TeamsChannel)
            self.assertIsNotNone(ch._totp)
            self.assertIsNone(ch._refusal())
            self.assertNotIn(tc.TOTP_SEED_ENV, os.environ)
            self.assertEqual(TestHttpChannel.child_sees(tc.TOTP_SEED_ENV), "None")
            # SHU opt-in without a seed: built, but refuses to start.
            os.environ["TFD_TEST_ID"] = APP_ID
            os.environ["TFD_TEST_PW"] = APP_PASSWORD
            os.environ[tc.ACCEPT_REFUSED_TENANT_ENV] = SHU
            ch2 = tc.build_from_env("TFD_TEST_ID", "TFD_TEST_PW", SHU, [USER], self.orch, port=0,
                                    require_remote_floor=False)
            self.assertFalse(ch2.start())
            # Half-configured env: no channel, the seed is still removed.
            os.environ[tc.TOTP_SEED_ENV] = SEED
            self.assertIsNone(tc.build_from_env("TFD_TEST_ID", "TFD_TEST_PW", SHU, [USER],
                                                self.orch))
            self.assertNotIn(tc.TOTP_SEED_ENV, os.environ)
        finally:
            for k in ("TFD_TEST_ID", "TFD_TEST_PW", tc.TOTP_SEED_ENV,
                      tc.ACCEPT_REFUSED_TENANT_ENV):
                os.environ.pop(k, None)

    # -- F7 over the wire ----------------------------------------------------

    def unlocked_shu(self):
        ch = self.shu_channel()
        ch._totp._unlocked_until = time.time() + 3600   # TOTP is covered above
        return ch

    def test_shu_reply_masked_and_capped(self):
        ch = self.unlocked_shu()
        self.orch.reply = "Ping bob@example.com at 973-555-1234. " + "x" * 3000
        self.post(self.shu_activity(text="status"), ch=ch)
        text = self.wait_messages(1)[0]["text"]
        self.assertEqual(len(text), 1200)
        self.assertTrue(text.startswith("Ping [email] at [phone]. xxx"))
        self.assertNotIn("bob@", "\n".join(self.scan.texts))
        self.assertEqual(ch.stats["egress_clean"], 1)

    def test_shu_interim_reply_also_screened(self):
        ch = self.unlocked_shu()
        self.orch.interim = "Calling 973-555-1234 now."
        self.post(self.shu_activity(text="status"), ch=ch)
        texts = [m["text"] for m in self.wait_messages(2)]
        self.assertEqual(texts[0], "Calling [phone] now.")

    def test_shu_withholds_host_path(self):
        ch = self.unlocked_shu()
        self.orch.reply = "saved to C:\\Users\\lionelke\\x"
        self.scan.by_text = {"Users": SimpleNamespace(ok=False, degraded=False, disabled=False,
                                                      findings=[{"rule": "host.winpath"}])}
        self.post(self.shu_activity(text="status"), ch=ch)
        self.assertEqual(self.wait_messages(1)[0]["text"], tc.WITHHELD_REFUSED_TENANT)
        self.assertFalse(any(b"lionelke" in (c.body or b"") for c in self.net.connector()))

    def test_shu_guard_disabled_withholds_but_owned_sends(self):
        off = SimpleNamespace(ok=True, findings=[], warnings=[], degraded=False, disabled=True)
        self.scan.verdict = off
        ch = self.unlocked_shu()
        self.post(self.shu_activity(text="status"), ch=ch)
        self.assertEqual(self.wait_messages(1)[0]["text"], tc.WITHHELD_GUARD_DOWN)
        self.post(activity(id="owned-1", text="status"))            # self.ch: owned tenant
        self.assertEqual(self.wait_messages(2)[-1]["text"], "All green, sir.")

    def test_owned_tenant_path_unchanged(self):
        # No mask, 4000 cap, PII sent as-is, host path not withheld: the owned path.
        self.orch.reply = "Ping bob@example.com at 973-555-1234 in C:\\Users\\lionelke. " + "x" * 5000
        self.scan.by_text = {"bob@": SimpleNamespace(
            ok=False, degraded=False, disabled=False,
            findings=[{"rule": "pii.email"}, {"rule": "host.winpath"}, {"rule": "pii.card"}])}
        self.post(activity(text="status"))
        text = self.wait_messages(1)[0]["text"]
        self.assertEqual(len(text), 4000)
        self.assertTrue(text.startswith("Ping bob@example.com at 973-555-1234 in C:\\Users"))
        self.assertIsNone(self.ch._totp)
        self.assertFalse(self.ch._override_active)


class TestTotpEnroll(unittest.TestCase):
    SCRIPT = HERE.parent / "totp_enroll.py"

    def load(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("tfd_totp_enroll", self.SCRIPT)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod

    def test_same_math_as_the_channel(self):
        mod = self.load()
        for t in (59, 1234567890, T0, time.time()):
            self.assertEqual(mod.totp_now(SEED_KEY, t), tc.totp_code(SEED_KEY, int(t // 30)))

    def test_cli_prints_seed_uri_env_line_and_writes_nothing(self):
        import subprocess
        import urllib.parse
        work = _tmpdir(self)
        root = HERE.parent

        def snapshot():
            return {(str(p), p.stat().st_size, p.stat().st_mtime_ns)
                    for p in root.rglob("*") if p.is_file() and "__pycache__" not in p.parts}
        before = snapshot()
        out = subprocess.run([sys.executable, "-I", "-B", str(self.SCRIPT)], cwd=work,
                             capture_output=True, text=True, timeout=60)
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertEqual(os.listdir(work), [])
        self.assertEqual(snapshot(), before)
        lines = out.stdout.splitlines()
        env_line = next(ln.strip() for ln in lines if ln.strip().startswith(tc.TOTP_SEED_ENV + "="))
        seed = env_line.split("=", 1)[1]
        key = tc.decode_totp_seed(seed)
        self.assertIsNotNone(key)
        self.assertEqual(len(key), 20)
        uri = next(ln.strip() for ln in lines if ln.strip().startswith("otpauth://"))
        parts = urllib.parse.urlsplit(uri)
        q = dict(urllib.parse.parse_qsl(parts.query))
        self.assertEqual((parts.scheme, parts.netloc), ("otpauth", "totp"))
        self.assertEqual((q["secret"], q["algorithm"], q["digits"], q["period"]),
                         (seed, "SHA1", "6", "30"))
        now_line = next(ln for ln in lines if ln.startswith("Current code"))
        t = time.time()
        self.assertIn(now_line.rsplit(" ", 1)[1],
                      {tc.totp_code(key, int(t // 30) + d) for d in (-1, 0)})
        # The seed went to stdout only: no file anywhere under the build folder holds it.
        for p in root.rglob("*"):
            if p.is_file():
                self.assertNotIn(seed.encode(), p.read_bytes(), p)
        # Two runs, two different seeds.
        again = subprocess.run([sys.executable, "-I", "-B", str(self.SCRIPT)], cwd=work,
                               capture_output=True, text=True, timeout=60)
        self.assertNotIn(seed, again.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
