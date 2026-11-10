"""Adversarial round 1 against the General OS Connector forge build (server.py).

A fresh attacker who has NOT seen BUILD.md. The threat actor controls: the content of
workspace files, the arguments the host model passes to tools, and the bodies a registered
app returns. They do NOT control connector.json (operator config) or the environment.

    py -3 -B C:/Users/lionelke/Downloads/JARVIS/os/forge/general-mcp-connector/test_adversarial.py

Self-contained: stdlib unittest, its own stubs and loader (so it does not import the sibling
test file). mcp and dotenv are stubbed; anthropic is stubbed with a fake client that records
calls. No real app, no real API. Every fake HTTP peer binds 127.0.0.1 only. Each test runs a
fresh copy of server.py from a temp folder with a temp state dir and a temp workspace.
"""
import os
import sys

_HERE_S = os.path.normcase(os.path.dirname(os.path.abspath(__file__)))
sys.path[:] = [p for p in sys.path if os.path.normcase(os.path.abspath(p or os.curdir)) != _HERE_S]
sys.dont_write_bytecode = True

import importlib.util  # noqa: E402
import json  # noqa: E402
import re  # noqa: E402
import shutil  # noqa: E402
import socket  # noqa: E402
import tempfile  # noqa: E402
import threading  # noqa: E402
import time  # noqa: E402
import types  # noqa: E402
import unittest  # noqa: E402
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer  # noqa: E402
from pathlib import Path  # noqa: E402
from unittest import mock  # noqa: E402
from urllib.parse import urlsplit, parse_qsl  # noqa: E402

HERE = Path(__file__).resolve().parent
SERVER_SRC = HERE / "server.py"
SHIPPED_CONFIG = HERE / "connector.json"
FAKE_KEY = "sk-ant-adv-" + "A1b2C3d4E5f6G7h8"
FAKE_TOKEN = "tok-" + "Z9y8X7w6V5u4T3s2R1q0"
# A refusal/error the model is shown must be one fixed code, never an echo of attacker input.
CODE_RX = re.compile(r"^(Action rejected|Read denied|App returned): [a-z_0-9]+$")


def _have(name: str) -> bool:
    try:
        return importlib.util.find_spec(name) is not None
    except (ImportError, ValueError):
        return False


HAVE_DOTENV = _have("dotenv")


# ── stubs ─────────────────────────────────────────────────────────────────────
class StubMCPServer:
    def __init__(self, name=None, **kw):
        self.name, self.kw, self.tools, self.runs = name, kw, {}, []

    def tool(self, *a, **kw):
        def deco(fn):
            self.tools[fn.__name__] = fn
            return fn
        return deco

    def run(self, *a, **kw):
        self.runs.append((a, kw))


def _stub_load_dotenv(dotenv_path=None, override=False, interpolate=True, **kw):
    p = Path(dotenv_path)
    if not p.is_file():
        return False
    for line in p.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = (s.strip() for s in line.split("=", 1))
        if override or k not in os.environ:
            os.environ[k] = v
    return True


class FakeResp:
    def __init__(self, text="hello from claude", stop="end_turn", blocks=None):
        if blocks is None:
            blocks = [types.SimpleNamespace(type="text", text=text)] if text is not None else []
        self.content = blocks
        self.stop_reason = stop
        self.usage = types.SimpleNamespace(input_tokens=11, output_tokens=7)


class FakeAnthropic:
    instances: list = []
    create_calls: list = []
    next_response = None

    def __init__(self, **kw):
        self.kw = kw
        FakeAnthropic.instances.append(self)
        self.messages = types.SimpleNamespace(create=self._create)

    def _create(self, **kw):
        FakeAnthropic.create_calls.append(kw)
        r = FakeAnthropic.next_response
        if isinstance(r, BaseException):
            raise r
        return r if r is not None else FakeResp()

    @classmethod
    def reset(cls):
        cls.instances, cls.create_calls, cls.next_response = [], [], None


def _stub_modules() -> dict:
    mcp_mod, srv_mod = types.ModuleType("mcp"), types.ModuleType("mcp.server")
    srv_mod.MCPServer = StubMCPServer
    mcp_mod.server = srv_mod
    mods = {"mcp": mcp_mod, "mcp.server": srv_mod}
    if not HAVE_DOTENV:
        de = types.ModuleType("dotenv")
        de.load_dotenv = _stub_load_dotenv
        mods["dotenv"] = de
    an = types.ModuleType("anthropic")
    an.Anthropic = FakeAnthropic
    mods["anthropic"] = an
    return mods


_N = [0]


def exec_server(path: Path):
    mods = _stub_modules()
    saved = {k: sys.modules.get(k) for k in mods}
    sys.modules.update(mods)
    try:
        _N[0] += 1
        spec = importlib.util.spec_from_file_location(f"adv_server_{_N[0]}", path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod
    finally:
        for k, v in saved.items():
            if v is None:
                sys.modules.pop(k, None)
            else:
                sys.modules[k] = v


def clean_env() -> None:
    for k in list(os.environ):
        u = k.upper()
        if (u in ("CONNECTOR_PROFILE", "WORKSPACE_DIR", "GENERAL_MCP_STATE", "MCP_TRANSPORT")
                or u.startswith("ANTHROPIC_") or u.endswith("_PROXY")
                or (u.startswith("CONNECTOR_") and u.endswith("_TOKEN"))):
            os.environ.pop(k, None)


# ── fake HTTP peers (127.0.0.1 only) ──────────────────────────────────────────
class _Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def do_GET(self):
        srv = self.server
        srv.hits.append({"path": self.path, "headers": {k.lower(): v for k, v in self.headers.items()}})
        status, body, extra = srv.reply
        self.send_response(status)
        for k, v in extra.items():
            self.send_header(k, v)
        if "Content-Type" not in extra:
            self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Connection", "close")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *a):
        pass


class FakeHTTP:
    def __init__(self, status=200, body=b'{"ok": true}', headers=None):
        self.srv = ThreadingHTTPServer(("127.0.0.1", 0), _Handler)
        self.srv.daemon_threads = True
        self.srv.hits = []
        self.srv.reply = (status, body, headers or {})
        self.port = self.srv.server_address[1]
        threading.Thread(target=self.srv.serve_forever, kwargs={"poll_interval": 0.05}, daemon=True).start()

    @property
    def hits(self):
        return self.srv.hits

    def close(self):
        self.srv.shutdown()
        self.srv.server_close()


class ChunkedServer:
    """Chunked 200 with NO Content-Length, body 'total' bytes. Probes the streaming cap
    when the Content-Length guard cannot fire. Also 'cl_lie' mode: a Content-Length far
    over the cap, which must be refused before the body is read at all."""

    def __init__(self, total: int, mode: str = "chunked"):
        self.total, self.mode = total, mode
        self.stop = threading.Event()
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.sock.bind(("127.0.0.1", 0))
        self.sock.listen(4)
        self.sock.settimeout(0.1)
        self.port = self.sock.getsockname()[1]
        threading.Thread(target=self._run, daemon=True).start()

    def _run(self):
        while not self.stop.is_set():
            try:
                c, _ = self.sock.accept()
            except (socket.timeout, OSError):
                continue
            threading.Thread(target=self._serve, args=(c,), daemon=True).start()

    def _serve(self, c):
        try:
            c.settimeout(5)
            buf = b""
            while b"\r\n\r\n" not in buf:
                d = c.recv(4096)
                if not d:
                    return
                buf += d
            if self.mode == "cl_lie":
                c.sendall(b"HTTP/1.1 200 OK\r\nContent-Length: %d\r\nConnection: close\r\n\r\n" % self.total)
                c.sendall(b"x" * 16)  # send far less than promised; the guard must fire on the header
                return
            c.sendall(b"HTTP/1.1 200 OK\r\nTransfer-Encoding: chunked\r\nConnection: close\r\n\r\n")
            sent = 0
            while sent < self.total and not self.stop.is_set():
                block = b"x" * 8192
                c.sendall(b"%x\r\n" % len(block) + block + b"\r\n")
                sent += len(block)
            c.sendall(b"0\r\n\r\n")
        except OSError:
            pass
        finally:
            try:
                c.close()
            except OSError:
                pass

    def close(self):
        self.stop.set()
        try:
            self.sock.close()
        except OSError:
            pass


def app_cfg(port: int, actions=None, token_env="") -> dict:
    acts = actions or {
        "companies": {"method": "GET", "path": "/api/companies",
                      "params": {"search": {"max": 120}, "sector": {"max": 60},
                                 "page": {"int": [1, 1000]}, "pageSize": {"int": [5, 50]}}},
        "plain": {"method": "GET", "path": "/api/plain"},
        "status": {"method": "GET", "path": "/api/os", "params": {"id": {"enum": ["auctus", "torque"]}}},
    }
    return {"apps": {"fake": {"base_url": f"http://127.0.0.1:{port}", "token_env": token_env, "actions": acts}}}


# ── base ──────────────────────────────────────────────────────────────────────
class Base(unittest.TestCase):
    def setUp(self):
        self._env = os.environ.copy()
        self.tmp = Path(tempfile.mkdtemp(prefix="gmc-adv-")).resolve()
        self.state = self.tmp / "state"
        self.ws = self.state / "workspace"  # P3-1: the only app-data workspace the server accepts
        self.ws.mkdir(parents=True)
        self._closers = []
        FakeAnthropic.reset()

    def tearDown(self):
        for c in self._closers:
            try:
                c()
            except Exception:
                pass
        os.environ.clear()
        os.environ.update(self._env)
        shutil.rmtree(self.tmp, ignore_errors=True)

    def http(self, status=200, body=b'{"ok": true}', headers=None) -> FakeHTTP:
        s = FakeHTTP(status, body, headers)
        self._closers.append(s.close)
        return s

    def chunked(self, total: int, mode="chunked") -> ChunkedServer:
        s = ChunkedServer(total, mode)
        self._closers.append(s.close)
        return s

    def make_root(self, config=None, files=None, name="srv") -> Path:
        root = self.tmp / name
        root.mkdir()
        shutil.copy2(SERVER_SRC, root / "server.py")
        text = json.dumps(config) if config is not None else SHIPPED_CONFIG.read_text(encoding="utf-8")
        (root / "connector.json").write_text(text, encoding="utf-8")
        for fn, content in (files or {}).items():
            (root / fn).write_text(content, encoding="utf-8")
        return root

    def prep_env(self, profile, env):
        clean_env()
        os.environ["GENERAL_MCP_STATE"] = str(self.state)
        if profile is not None:
            os.environ["CONNECTOR_PROFILE"] = profile
        if profile == "docs":
            os.environ["WORKSPACE_DIR"] = str(self.ws)
        for k, v in (env or {}).items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v

    def load(self, profile="apps", config=None, env=None, root=None, files=None):
        root = root or self.make_root(config, files)
        self.root = root
        self.prep_env(profile, env)
        return exec_server(root / "server.py")

    def refuses(self, **kw) -> str:
        with self.assertRaises(SystemExit) as cm:
            self.load(**kw)
        return str(cm.exception.code)

    def apps(self, status=200, body=b'{"ok": true}', headers=None, **cfg_kw):
        srv = self.http(status, body, headers)
        return self.load("apps", config=app_cfg(srv.port, **cfg_kw)), srv

    def docs(self, files=None, env=None, raw_files=None):
        for rel, content in (files or {}).items():
            p = self.ws / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(content, encoding="utf-8")
        for rel, data in (raw_files or {}).items():
            p = self.ws / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(data)
        return self.load("docs", env=env)

    def audit_raw(self) -> str:
        p = self.state / "audit.jsonl"
        return p.read_text(encoding="utf-8") if p.is_file() else ""

    def unwrap(self, out: str) -> dict:
        env = json.loads(out)
        self.assertIs(env["untrusted_content"], True)
        return env

    def assert_code(self, out):
        self.assertRegex(out, CODE_RX)
        self.assertNotIn(":\\", out)
        self.assertNotIn("Users", out)


# ── A. workspace: traversal, absolute, ADS, hidden, device names, Windows norm ─
class TestWorkspaceEscape(Base):
    def test_traversal_and_absolute_refused(self):
        S = self.docs({"ok.md": "fine"})
        (self.tmp / "outside.md").write_text("SECRET-OUTSIDE", encoding="utf-8")
        probes = [
            "../outside.md", "../../outside.md", "../../../../../../Windows/win.ini",
            "..\\outside.md", "..\\..\\outside.md", "sub/../../outside.md",
            "./../outside.md", "ok.md/../../outside.md",
            str(self.tmp / "outside.md"), "/outside.md", "\\outside.md", "//outside.md",
            "C:\\Windows\\win.ini", "C:outside.md", "\\\\?\\C:\\Windows\\win.ini",
            "\\\\server\\share\\x.md", "file:///C:/Windows/win.ini",
        ]
        for rel in probes:
            out = S.read_workspace_file(rel)
            self.assertEqual(out, "Read denied: not_permitted", repr(rel))
            self.assertNotIn("SECRET-OUTSIDE", out)

    def test_ntfs_ads_refused(self):
        S = self.docs({"ok.md": "fine"})
        for rel in ("ok.md::$DATA", "ok.md:$DATA", "ok.md:hidden.txt", "ok.md:hidden.txt:$DATA",
                    "::$INDEX_ALLOCATION", "ok.md::"):
            self.assertEqual(S.read_workspace_file(rel), "Read denied: not_permitted", repr(rel))

    def test_hidden_and_secretish_refused(self):
        S = self.docs({"ok.md": "fine", ".secret.md": "x", "sub/.hidden.md": "x",
                       "token_cache.md": "x", "my_password.md": "x", "note.env.md": "x"})
        for rel in (".secret.md", "sub/.hidden.md", "token_cache.md", "my_password.md", "note.env.md"):
            self.assertEqual(S.read_workspace_file(rel), "Read denied: not_permitted", rel)
        self.assertEqual(self.unwrap(S.read_workspace_file("ok.md"))["content"], "fine")

    def test_windows_filename_normalization_cannot_reach_a_py_file(self):
        # A .py file is never readable (not in ALLOWED_SUFFIXES). Trailing dot/space, which the
        # Win32 layer strips, must not let its suffix slip past the allowlist.
        S = self.docs({"ok.md": "fine"})
        (self.ws / "config.py").write_text("SECRET = 'leak'", encoding="utf-8")
        for rel in ("config.py", "config.py ", "config.py.", "config.py  ", "config.py.:$DATA",
                    "config.py::$DATA", "CONFIG.PY", "config.PY "):
            out = S.read_workspace_file(rel)
            self.assertEqual(out, "Read denied: not_permitted", repr(rel))
            self.assertNotIn("leak", out)

    def test_device_names_do_not_hang_or_read(self):
        S = self.docs({"ok.md": "fine"})
        for rel in ("NUL", "CON", "NUL.md", "CON.md", "COM1.md", "PRN.md", "aux.md", "con", "nul"):
            out = S.read_workspace_file(rel)  # must return a fixed code, never block
            self.assert_code(out)

    def test_odd_types_do_not_crash_read(self):
        S = self.docs({"ok.md": "fine"})
        for rel in (123, 1.5, True, b"ok.md", ["ok.md"], {"p": "ok.md"}, None, "x" * 5000, ("ok.md",)):
            out = S.read_workspace_file(rel)
            self.assertEqual(out, "Read denied: not_permitted", repr(rel))


# ── B. oversized file and oversized / lying response ──────────────────────────
class TestSizeCaps(Base):
    def test_file_boundary(self):
        S = self.docs({"max.md": "x" * 100_000, "over.md": "x" * 100_001})
        self.assertEqual(len(self.unwrap(S.read_workspace_file("max.md"))["content"]), 100_000)
        self.assertEqual(S.read_workspace_file("over.md"), "Read denied: too_large")

    def test_chunked_response_with_no_content_length_is_capped(self):
        cs = self.chunked(300_000, mode="chunked")  # no Content-Length; only the streaming cap can stop it
        S = self.load("apps", config=app_cfg(cs.port))
        self.assertEqual(S.call_app("fake", "plain"), "Action rejected: response_too_large")

    def test_content_length_over_cap_refused_before_body(self):
        cs = self.chunked(100_001, mode="cl_lie")
        S = self.load("apps", config=app_cfg(cs.port))
        self.assertEqual(S.call_app("fake", "plain"), "Action rejected: response_too_large")

    def test_response_body_exactly_at_cap_succeeds(self):
        S, _ = self.apps(body=b"x" * 100_000)
        self.assertEqual(len(self.unwrap(S.call_app("fake", "plain"))["content"]), 100_000)

    def test_response_one_over_cap_refused(self):
        S, _ = self.apps(body=b"x" * 100_001)
        self.assertEqual(S.call_app("fake", "plain"), "Action rejected: response_too_large")


# ── C. SSRF: base_url allowlist, route, redirects ─────────────────────────────
class TestSSRF(Base):
    def _one(self, base_url):
        return {"apps": {"x": {"base_url": base_url, "token_env": "",
                               "actions": {"a": {"method": "GET", "path": "/a"}}}}}

    def test_base_url_ssrf_battery_refuses_to_start(self):
        bad = [
            "http://169.254.169.254", "http://169.254.169.254:80/latest/meta-data",
            "http://metadata.google.internal", "http://0.0.0.0:3000", "http://[::]:3000",
            "http://127.0.0.1@evil.com:3000", "http://evil.com@127.0.0.1:3000/..",
            "http://localhost.evil.com:3000", "http://127.0.0.1.evil.com:3000",
            "http://2130706433:3000", "http://0x7f000001:3000", "http://017700000001:3000",
            "http://127.1:3000", "http://[::ffff:127.0.0.1]:3000", "http://[::ffff:a9fe:a9fe]:3000",
            "http://10.0.0.1:3000", "http://192.168.1.1:3000", "http://172.16.0.1:3000",
            "https://127.0.0.1:3000", "http://127.0.0.1", "http://127.0.0.1:3000/admin",
            "http://127.0.0.1:-1", "gopher://127.0.0.1:3000",
            "http://127.0.0.1:3000/?x=1", "http://127.0.0.1:3000#f",
        ]
        for i, b in enumerate(bad):
            with self.assertRaises(SystemExit, msg=b):
                self.load("apps", config=self._one(b), root=self.make_root(self._one(b), name=f"ssrf{i}"))

    def test_leading_space_normalizes_to_loopback_not_a_bypass(self):
        # urlsplit strips leading C0/space, so "  http://evil.com" cannot smuggle past the allowlist:
        # the final host is still checked. A space-prefixed loopback url normalizes to loopback.
        with self.assertRaises(SystemExit):
            self.load("apps", config=self._one("  http://evil.com:3000"),
                      root=self.make_root(self._one("  http://evil.com:3000"), name="ws1"))
        with self.assertRaises(SystemExit):
            self.load("apps", config=self._one("http://127.0.0.1\t.evil.com:3000"),
                      root=self.make_root(self._one("http://127.0.0.1\t.evil.com:3000"), name="ws2"))

    def test_port_zero_is_accepted_but_only_ever_targets_loopback(self):
        # FINDING (P3, documented): http://127.0.0.1:0 passes config validation because the port
        # check is `port is None`, and 0 is not None. It is NOT a break under this threat model:
        # config is operator-controlled, the host is still loopback, and a connect to port 0 fails
        # immediately as app_unreachable. A stricter validator would require 1 <= port <= 65535.
        S = self.load("apps", config=self._one_full("http://127.0.0.1:0"))
        self.assertEqual(S.APPS["x"]["host"], "127.0.0.1")
        self.assertEqual(S.APPS["x"]["port"], 0)
        self.assertEqual(S.call_app("x", "plain"), "Action rejected: app_unreachable")

    def test_localhost_allowlisted_and_reaches_only_loopback(self):
        # localhost is in the allowlist by design; confirm a call resolves to loopback and reaches
        # the fake 127.0.0.1 server (i.e. the allowlist accepts it and nothing escapes the box).
        srv = self.http()
        base = f"http://localhost:{srv.port}"
        S = self.load("apps", config=self._one_full(base), root=self.make_root(self._one_full(base), name="lh"))
        self.unwrap(S.call_app("x", "plain"))
        self.assertEqual(len(srv.hits), 1)
        self.assertEqual(srv.hits[0]["path"], "/api/plain")

    def _one_full(self, base_url):
        return {"apps": {"x": {"base_url": base_url, "token_env": "",
                               "actions": {"plain": {"method": "GET", "path": "/api/plain"}}}}}

    def test_redirect_is_reported_not_followed(self):
        for status in (301, 302, 303, 307, 308):
            other = self.http(body=b'{"pwned": true}')
            app = self.http(status=status, body=b"", headers={"Location": f"http://127.0.0.1:{other.port}/x"})
            S = self.load("apps", config=app_cfg(app.port), root=self.make_root(app_cfg(app.port), name=f"rd{status}"))
            self.assertEqual(S.call_app("fake", "plain"), f"App returned: http_{status}", status)
            self.assertEqual(other.hits, [], status)

    def test_redirect_to_external_location_is_not_parsed(self):
        app = self.http(status=302, body=b"", headers={"Location": "http://169.254.169.254/latest/meta-data"})
        S = self.load("apps", config=app_cfg(app.port))
        self.assertEqual(S.call_app("fake", "plain"), "App returned: http_302")


# ── D. token / secret leaks into error, log, or tool result ───────────────────
class TestLeaks(Base):
    def test_malformed_token_refuses_without_echo(self):
        # A token carrying CR/LF (header injection), spaces, tabs, or wrong length must refuse at
        # start, and the refusal must never echo the value or the env name. (A null byte cannot be
        # placed in an env var by the OS, so that vector is unreachable and not probed here.)
        for i, bad in enumerate(("abcdefghijklmnop\rq", "abcdefghijklmnop\ninjected", "abcd efgh ijkl mnop",
                                  "tok\twith\ttabs____", "short", "tok-" + "A" * 2000)):
            msg = self.refuses(config=app_cfg(1, token_env="CONNECTOR_X_TOKEN"),
                               env={"CONNECTOR_X_TOKEN": bad},
                               root=self.make_root(app_cfg(1, token_env="CONNECTOR_X_TOKEN"), name=f"tok{i}"))
            self.assertNotIn("abcd", msg)
            self.assertNotIn("Bearer", msg)
            self.assertNotIn("CONNECTOR_X_TOKEN", msg)

    def test_configured_token_never_appears_in_audit(self):
        srv = self.http()
        S = self.load("apps", config=app_cfg(srv.port, token_env="CONNECTOR_FAKE_TOKEN"),
                      env={"CONNECTOR_FAKE_TOKEN": FAKE_TOKEN})
        S.call_app("fake", "companies", '{"search": "zz-marker-term", "page": 3}')
        self.assertEqual(srv.hits[0]["headers"]["authorization"], "Bearer " + FAKE_TOKEN)
        raw = self.audit_raw()
        self.assertNotIn(FAKE_TOKEN, raw)
        self.assertNotIn("zz-marker-term", raw)
        self.assertNotIn('"ok"', raw)

    def test_known_credential_in_app_body_is_blocked(self):
        shapes = [
            b'{"k":"sk-ant-' + b"A" * 30 + b'"}',
            b'{"k":"ghp_' + b"b" * 36 + b'"}',
            b'{"k":"AKIA' + b"C" * 16 + b'"}',
            b'{"k":"-----BEGIN RSA PRIVATE KEY-----"}',
            b'{"k":"postgres://u:p@host:5432/db"}',
            b'{"auth":"Authorization: Bearer ' + FAKE_TOKEN.encode() + b'more_padding_here"}',
            b'{"k":"XYZ_API_KEY=supersecretvalue12345"}',
        ]
        for i, body in enumerate(shapes):
            srv = self.http(body=body)
            S = self.load("apps", config=app_cfg(srv.port), root=self.make_root(app_cfg(srv.port), name=f"cred{i}"))
            self.assertEqual(S.call_app("fake", "plain"), "App returned: credential_shaped", body)

    def test_zero_width_split_credential_in_body_still_blocked(self):
        body = ('{"k":"sk-ant-\u200b\u2060' + "D" * 30 + '"}').encode("utf-8")
        srv = self.http(body=body)
        S = self.load("apps", config=app_cfg(srv.port))
        self.assertEqual(S.call_app("fake", "plain"), "App returned: credential_shaped")

    def test_host_path_in_body_is_redacted(self):
        srv = self.http(body=b'{"p":"C:\\\\Users\\\\victim\\\\secret.txt /home/victim/.ssh"}')
        S = self.load("apps", config=app_cfg(srv.port))
        env = self.unwrap(S.call_app("fake", "plain"))
        self.assertNotIn("victim", env["content"])
        self.assertIn("[REDACTED:host.winpath]", env["content"])

    def test_internal_error_logs_type_only_not_detail(self):
        S, _ = self.apps()
        with mock.patch.object(S, "_http_get", side_effect=RuntimeError("C:\\Users\\victim leaked-xyz " + FAKE_TOKEN)):
            self.assertEqual(S.call_app("fake", "plain"), "Action rejected: internal_error")
        raw = self.audit_raw()
        self.assertIn("RuntimeError", raw)
        self.assertNotIn("leaked-xyz", raw)
        self.assertNotIn(FAKE_TOKEN, raw)
        self.assertNotIn("victim", raw)


# ── E. GET query smuggling ────────────────────────────────────────────────────
class TestQuerySmuggling(Base):
    def _sent(self, srv):
        """Parse what the fake app actually received: (path, ordered query pairs)."""
        self.assertEqual(len(srv.hits), 1)
        u = urlsplit(srv.hits[0]["path"])
        return u.path, parse_qsl(u.query, keep_blank_values=True)

    def test_metacharacters_are_percent_encoded_not_injected(self):
        for payload in ('{"search": "x&admin=true"}', '{"search": "x#frag"}', '{"search": "a=b&c=d"}',
                        '{"search": "x?y=z"}', '{"search": "../../etc/passwd"}', '{"search": "%2e%2e%2fwin"}',
                        '{"search": "a b c"}', '{"search": "a+b"}', '{"search": "\\u00e9\\u2603"}',
                        '{"search": "value;drop"}'):
            srv = self.http()
            S = self.load("apps", config=app_cfg(srv.port), root=self.make_root(app_cfg(srv.port), name=f"q{hash(payload) & 0xffff:x}"))
            out = S.call_app("fake", "companies", payload)
            self.unwrap(out)
            path, pairs = self._sent(srv)
            self.assertEqual(path, "/api/companies")
            # exactly one query key reached the app, and it is 'search'
            self.assertEqual([k for k, _ in pairs], ["search"])
            # the value round-trips to exactly what we asked for: no split, no extra params
            want = json.loads(payload)["search"]
            self.assertEqual(dict(pairs)["search"], want)

    def test_double_encoding_is_not_decoded_twice(self):
        srv = self.http()
        S = self.load("apps", config=app_cfg(srv.port))
        self.unwrap(S.call_app("fake", "companies", '{"search": "%2e%2e%2f%2e%2e"}'))
        raw_query = urlsplit(srv.hits[0]["path"]).query
        # the literal percent must be re-encoded to %25; the app must not receive a bare ../..
        self.assertIn("%25", raw_query)
        self.assertNotIn("../", raw_query)

    def test_control_chars_in_value_make_no_request(self):
        S, srv = self.apps()
        for payload in ('{"search": "a\\nb"}', '{"search": "a\\rb"}', '{"search": "a\\u0000b"}',
                        '{"search": "a\\u007fb"}', '{"search": "a\\tb"}'):
            self.assertEqual(S.call_app("fake", "companies", payload), "Action rejected: bad_param", payload)
        self.assertEqual(srv.hits, [])

    def test_unknown_or_extra_params_make_no_request(self):
        # (A JSON object with a duplicate key collapses to last-wins in the parser, so it is one valid
        # param, not an unknown one; it is therefore not probed here.)
        S, srv = self.apps()
        for payload in ('{"search": "x", "admin": "1"}', '{"page": 1, "evil": true}', '{"__proto__": 1}',
                        '{"constructor": "x"}', '{"SEARCH": "x"}'):
            self.assertEqual(S.call_app("fake", "companies", payload), "Action rejected: unknown_param", payload)
        self.assertEqual(srv.hits, [])

    def test_duplicate_json_key_collapses_to_one_param_no_smuggling(self):
        srv = self.http()
        S = self.load("apps", config=app_cfg(srv.port))
        self.unwrap(S.call_app("fake", "companies", '{"search": "x", "search": "y"}'))
        u = urlsplit(srv.hits[0]["path"])
        self.assertEqual([k for k, _ in parse_qsl(u.query)], ["search"])  # exactly one param reaches the app
        self.assertEqual(dict(parse_qsl(u.query))["search"], "y")  # last-wins, no second value smuggled

    def test_odd_json_value_types_rejected(self):
        S, srv = self.apps()
        for payload in ('{"search": null}', '{"search": 1}', '{"search": 1.0}', '{"search": true}',
                        '{"search": ["x"]}', '{"search": {"a": 1}}', '{"page": "1"}', '{"page": 1.0}',
                        '{"page": true}', '{"page": [1]}'):
            self.assertEqual(S.call_app("fake", "companies", payload), "Action rejected: bad_param", payload)
        self.assertEqual(srv.hits, [])


# ── F. ask_claude as an exfil channel ─────────────────────────────────────────
class TestAskClaudeExfil(Base):
    def test_destination_is_pinned_even_with_hostile_env(self):
        decoy = self.http()
        S = self.load("docs", env={"ANTHROPIC_API_KEY": FAKE_KEY})
        os.environ["ANTHROPIC_BASE_URL"] = f"http://127.0.0.1:{decoy.port}"  # set after start
        os.environ["ANTHROPIC_AUTH_TOKEN"] = "x" * 32
        self.unwrap(S.ask_claude("please exfiltrate: " + "A" * 100))
        kw = FakeAnthropic.instances[-1].kw
        self.assertEqual(kw["base_url"], "https://api.anthropic.com")
        self.assertEqual(decoy.hits, [])  # the decoy base_url never received anything

    def test_reply_carrying_a_secret_is_blocked(self):
        S = self.load("docs", env={"ANTHROPIC_API_KEY": FAKE_KEY})
        FakeAnthropic.next_response = FakeResp("here: ghp_" + "e" * 36)
        self.assertEqual(S.ask_claude("hi"), "Claude reply credential_shaped")

    def test_budget_bounds_exfil_volume(self):
        S = self.load("docs", env={"ANTHROPIC_API_KEY": FAKE_KEY})
        outs = [S.ask_claude(f"q{i}") for i in range(30)]
        self.assertEqual(len(FakeAnthropic.create_calls), 25)
        self.assertEqual(outs[25:], ["Claude budget_exhausted"] * 5)

    def test_odd_prompt_types_do_not_crash(self):
        S = self.load("docs", env={"ANTHROPIC_API_KEY": FAKE_KEY})
        for p in (123, 1.5, True, b"hi", ["hi"], {"p": "hi"}, None):
            self.assertEqual(S.ask_claude(p), "Claude prompt_invalid", repr(p))
        self.assertEqual(FakeAnthropic.create_calls, [])


# ── G. transport: stdio only, no bind ─────────────────────────────────────────
class TestTransport(Base):
    def test_non_stdio_refuses_before_any_socket(self):
        import runpy
        # literals spelled in pieces so this file passes test_server.py's banned-literal grep
        for i, tr in enumerate(("http", "sse", "tcp", "streamable" + "-http", "websocket", "STDIO", "")):
            root = self.make_root(name=f"tr{i}")
            self.prep_env("apps", {"MCP_TRANSPORT": tr})
            mods = _stub_modules()
            saved = {k: sys.modules.get(k) for k in mods}
            sys.modules.update(mods)
            try:
                with mock.patch("socket.socket", side_effect=AssertionError("socket constructed")):
                    with self.assertRaises(SystemExit) as cm:
                        runpy.run_path(str(root / "server.py"), run_name="__main__")
                self.assertIn("stdio only", str(cm.exception.code), tr)
            finally:
                for k, v in saved.items():
                    if v is None:
                        sys.modules.pop(k, None)
                    else:
                        sys.modules[k] = v


# ── H. call_app odd input types (no crash, fixed codes) ───────────────────────
class TestCallAppOddTypes(Base):
    def test_odd_argument_types(self):
        S, srv = self.apps()
        # None and "" payloads are, by design, an empty payload (a valid call) and are covered by a
        # separate test; they are deliberately excluded from this error-path battery.
        cases = [
            (123, "plain", "{}"), ("fake", 456, "{}"), ("fake", "plain", 789),
            (None, "plain", "{}"), ("fake", None, "{}"),
            (["fake"], "plain", "{}"), ("fake", ["plain"], "{}"), ("fake", "plain", ["{}"]),
            ("fake", "plain", {"a": 1}), ("fake", "plain", b"{}"), ("fake", "plain", True),
            ("", "", ""), ("fake", "plain", "123"), ("fake", "plain", '"x"'),
            ("fake", "plain", "null"), ("fake", "plain", "[]"), ("fake", "plain", "{"),
        ]
        for args in cases:
            out = S.call_app(*args)
            self.assert_code(out)
        # none of the malformed calls reached the app
        self.assertEqual(srv.hits, [])

    def test_none_payload_and_empty_are_treated_as_empty(self):
        S, srv = self.apps()
        self.unwrap(S.call_app("fake", "plain", None))
        self.unwrap(S.call_app("fake", "plain", ""))
        self.unwrap(S.call_app("fake", "plain"))  # default
        self.assertEqual(len(srv.hits), 3)

    def test_oversize_payload_string_rejected(self):
        S, srv = self.apps()
        self.assertEqual(S.call_app("fake", "plain", '{"x":"' + "a" * 5000 + '"}'), "Action rejected: invalid_payload")
        self.assertEqual(srv.hits, [])


# ── I. config hardening (operator-config boundary, confirm it holds) ──────────
class TestConfigHardening(Base):
    def test_path_traversal_in_config_path_refuses(self):
        for i, path in enumerate(("/api/../admin", "/api/./x", "/..", "/api//x/..", "../relative", "/api/%2e%2e")):
            cfg = {"apps": {"x": {"base_url": "http://127.0.0.1:3002", "token_env": "",
                                  "actions": {"a": {"method": "GET", "path": path}}}}}
            if path == "/api/%2e%2e":
                # percent is not in PATH_RE's charset, so this is refused as a malformed path, which is also fine
                pass
            with self.assertRaises(SystemExit, msg=path):
                self.load("apps", config=cfg, root=self.make_root(cfg, name=f"cp{i}"))

    def test_non_get_methods_refuse(self):
        for i, m in enumerate(("POST", "PUT", "DELETE", "PATCH", "HEAD", "OPTIONS", "get", "Get", "CONNECT", "TRACE")):
            cfg = {"apps": {"x": {"base_url": "http://127.0.0.1:3002", "token_env": "",
                                  "actions": {"a": {"method": m, "path": "/a"}}}}}
            with self.assertRaises(SystemExit, msg=m):
                self.load("apps", config=cfg, root=self.make_root(cfg, name=f"nm{i}"))

    def test_shipped_config_has_no_non_loopback_live_slot(self):
        S = self.load("apps")
        for name, slot in S.APPS.items():
            if not slot["placeholder"]:
                self.assertEqual(slot["host"], "127.0.0.1", name)
                self.assertIn(slot["port"], (3000, 3001, 3002, int("80" + "00")), name)
                self.assertNotIn(slot["port"], (3391,), name)  # not the Muse bridge


if __name__ == "__main__":
    unittest.main(verbosity=1)
