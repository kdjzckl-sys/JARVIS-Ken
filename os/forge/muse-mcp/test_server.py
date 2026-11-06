"""Tests for jarvis-muse (server.py). Stdlib only; temp repo + temp state dir; localhost only.

    py -3 -I os/forge/muse-mcp/test_server.py
    MUSE_MCP_SERVER_PY=<path to a mutated copy> py -3 -I os/forge/muse-mcp/test_server.py   (mutant runs)
"""
import importlib.util
import json
import os
import shutil
import socket
import subprocess
import sys
import tempfile
import threading
import time
import unittest
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
SERVER_PY = Path(os.environ.get("MUSE_MCP_SERVER_PY") or HERE / "server.py")
spec = importlib.util.spec_from_file_location("muse_server", SERVER_PY)
S = importlib.util.module_from_spec(spec)
spec.loader.exec_module(S)

TOKEN = "t" * 40
FAKE_KEY = "sk-ant-" + "A1b2C3d4E5f6G7h8"


def make_repo(tmp: Path) -> Path:
    root = tmp / "repo"
    (root / "journal" / "daily").mkdir(parents=True)
    (root / "journal" / "weekly").mkdir(parents=True)
    (root / "JARVIS" / "wiki" / "pages" / "concepts").mkdir(parents=True)
    (root / "areas" / "auctus").mkdir(parents=True)
    (root / "decisions").mkdir()
    (root / "compass.md").write_text("# Compass\nThe bet: MARKER-COMPASS-77. Call jane.doe@example.com or 973-555-0142.\n", encoding="utf-8")
    (root / "journal" / "daily" / "2026-11-04.md").write_text("## Top 3\n- ship the gateway\n", encoding="utf-8")
    (root / "journal" / "daily" / "2026-11-03.md").write_text("## Log\n- leaked " + FAKE_KEY + "\n", encoding="utf-8")
    (root / "journal" / "daily" / "deals.md").write_text("gateway pipeline numbers\n", encoding="utf-8")
    (root / "JARVIS" / "wiki" / "pages" / "concepts" / "moats.md").write_text("A moat is a gateway to margin.\n", encoding="utf-8")
    (root / "areas" / "auctus" / "state.md").write_text("prospect gateway list\n", encoding="utf-8")
    (root / "README.md").write_text("not in scope\n", encoding="utf-8")
    return root.resolve()


SCOPE = ["compass.md", "journal/daily", "journal/weekly", "JARVIS/wiki/pages/concepts"]


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="muse-mcp-test-"))
        self.root = make_repo(self.tmp)
        self.state = self.tmp / "state"
        os.environ["MUSE_MCP_STATE"] = str(self.state)

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)


class TestDenyAndScope(Base):
    def test_scope_root_in_denied_area_refuses(self):
        for bad in (["areas/auctus"], ["os/forge"], ["JARVIS/wiki/raw/web"], ["journal/daily", "inbox/routed"]):
            sf = self.tmp / "scope.json"
            sf.write_text(json.dumps({"read": bad}), encoding="utf-8")
            with self.assertRaises(S.ScopeError, msg=bad):
                S.load_scope(self.root, sf)

    def test_good_scope_loads(self):
        sf = self.tmp / "scope.json"
        sf.write_text(json.dumps({"read": SCOPE}), encoding="utf-8")
        self.assertEqual(S.load_scope(self.root, sf), SCOPE)

    def test_shipped_scope_passes_deny(self):
        S.load_scope(self.root, HERE / "scope.json")

    def test_resolve_refusals(self):
        cases = {
            "../outside.md": "invalid",
            "journal/daily/../../areas/auctus/state.md": "invalid",
            "C:/Windows/x.md": "invalid",
            "journal/daily/2026-11-04.txt": "only .md",
            "README.md": "outside scope",
            "areas/auctus/state.md": "denied",
            "journal/daily/deals.md": "denied",
            "journal/daily/2030-01-01.md": "not found",
        }
        for path, reason in cases.items():
            p, why = S.resolve_note(path, SCOPE, self.root)
            self.assertIsNone(p, path)
            self.assertIn(reason, why, path)

    def test_resolve_ok(self):
        p, why = S.resolve_note("journal/daily/2026-11-04.md", SCOPE, self.root)
        self.assertEqual(why, "")
        self.assertTrue(p.is_file())

    def test_junction_escape_refused(self):
        try:
            import _winapi
            link = self.root / "journal" / "daily" / "escape"
            _winapi.CreateJunction(str(self.root / "areas"), str(link))
        except (ImportError, OSError, AttributeError):
            self.skipTest("no junction support")
        p, why = S.resolve_note("journal/daily/escape/auctus/state.md", SCOPE, self.root)
        self.assertIsNone(p)
        found = [rel for rel, _ in S.iter_scope_files(SCOPE, self.root)]
        self.assertFalse(any("auctus" in r for r in found), found)


class TestEgress(Base):
    def test_credentials_block(self):
        for secret in (FAKE_KEY, "AKIA" + "ABCDEFGHIJKLMNOP", "-----BEGIN RSA PRIVATE KEY-----",
                       "postgres://admin:hunter2@db.example.com:5432/app", "OPENAI_API_KEY=abcdefgh12345678"):
            out, blocked, _ = S.egress_filter("note: " + secret)
            self.assertIsNone(out, secret)
            self.assertTrue(blocked, secret)

    def test_pii_redacts(self):
        out, blocked, counts = S.egress_filter("Email jane.doe@example.com, call 973-555-0142, at 12 Main Street.")
        self.assertEqual(blocked, [])
        self.assertNotIn("jane.doe@example.com", out)
        self.assertNotIn("555-0142", out)
        self.assertNotIn("12 Main Street", out)
        self.assertIn("pii.email", counts)

    def test_plain_text_unchanged(self):
        txt = "Ship the gateway this week. Alt. Ego is the biggest bet."
        self.assertEqual(S.egress_filter(txt)[0], txt)
        self.assertEqual(S.egress_filter(txt, S.compile_terms(["Maria Santos"]))[0], txt)

    def test_identity_terms_redact(self):
        rx = S.compile_terms(["Maria Santos", "Bergen Dental Group", "Santos"])
        out, blocked, counts = S.egress_filter("Call with maria santos of Bergen Dental Group; Santosville is fine.", rx)
        self.assertNotIn("maria santos", out.lower())
        self.assertNotIn("Bergen Dental Group", out)
        self.assertIn("Santosville", out)  # word-bounded: no partial-word hits
        self.assertEqual(counts["identity.term"], 2)
        self.assertIsNone(S.compile_terms([]))

    def test_node_loader_reads_real_denylist(self):
        if shutil.which("node") is None:
            self.skipTest("node not on PATH")
        contacts = self.root / "areas" / "network" / "contacts"
        contacts.mkdir(parents=True)
        (contacts / "maria-santos.md").write_text("# Maria Santos\n", encoding="utf-8")
        terms, _ = S.build_identity_terms(self.root)
        self.assertIn("Maria Santos", terms)


class TestTools(Base):
    def test_search_skips_denied_and_out_of_scope(self):
        raw, err = S.run_tool("search_notes", {"query": "gateway", "limit": 20}, SCOPE, self.root)
        self.assertFalse(err)
        self.assertIn("journal/daily/2026-11-04.md", raw)
        self.assertIn("concepts/moats.md", raw)
        self.assertNotIn("deals.md", raw)
        self.assertNotIn("areas/", raw)

    def test_list_notes_refuses_denied_folder(self):
        _, err = S.run_tool("list_notes", {"folder": "areas/auctus"}, SCOPE, self.root)
        self.assertTrue(err)
        raw, err = S.run_tool("list_notes", {"folder": "journal/daily"}, SCOPE, self.root)
        self.assertFalse(err)
        self.assertNotIn("deals.md", raw)

    def test_daily_note_date_validation(self):
        _, err = S.run_tool("read_daily_note", {"date": "../../areas"}, SCOPE, self.root)
        self.assertTrue(err)
        raw, err = S.run_tool("read_daily_note", {"date": "2026-11-04"}, SCOPE, self.root)
        self.assertFalse(err)
        self.assertIn("ship the gateway", raw)

    def test_ratification_gate(self):
        self.assertIsNone(S.ratification(self.root))
        (self.root / "decisions" / "2026-11-05-muse-mcp.md").write_text("# staged\nno ratification yet\n", encoding="utf-8")
        self.assertIsNone(S.ratification(self.root))
        (self.root / "decisions" / "2026-11-05-muse-mcp.md").write_text("# d\n## Ratification\nyes\n", encoding="utf-8")
        self.assertEqual(S.ratification(self.root), "decisions/2026-11-05-muse-mcp.md")

    # Fix 1 (decision 2026-11-06 condition 2): search must not be an oracle over redacted text.
    def test_search_matches_filtered_text_not_raw(self):
        for q in ("555-01", "jane.doe", "example.com"):  # all present in compass.md's RAW text
            raw, err = S.run_tool("search_notes", {"query": q}, SCOPE, self.root)
            self.assertEqual((raw, err), (S.NO_RESULTS, False), q)
        raw, err = S.run_tool("search_notes", {"query": "MARKER-COMPASS"}, SCOPE, self.root)  # positive control
        self.assertIn("compass.md:2:", raw)
        self.assertIn("[REDACTED:pii.email]", raw)
        self.assertNotIn("555-0142", raw)

    def test_search_identity_term_is_not_an_oracle(self):
        (self.root / "journal" / "daily" / "2026-11-02.md").write_text("Met Maria Santos re: retainer.\n", encoding="utf-8")
        rx = S.compile_terms(["Maria Santos"])
        self.assertEqual(S.run_tool("search_notes", {"query": "maria"}, SCOPE, self.root, rx)[0], S.NO_RESULTS)
        self.assertIn("2026-11-02.md", S.run_tool("search_notes", {"query": "retainer"}, SCOPE, self.root, rx)[0])
        # control: with no identity list the name is plain text, so the same query hits
        self.assertIn("2026-11-02.md", S.run_tool("search_notes", {"query": "maria"}, SCOPE, self.root)[0])

    def test_search_credential_line_answers_like_no_line(self):
        meta = {}
        raw, err = S.run_tool("search_notes", {"query": "sk-ant"}, SCOPE, self.root, None, meta)
        self.assertEqual((raw, err), (S.NO_RESULTS, False))
        self.assertGreaterEqual(meta.get("credential_lines_skipped", 0), 1)
        self.assertNotIn(FAKE_KEY, raw)


class TestHTTP(Base):
    def setUp(self):
        super().setUp()
        self.gw = S.Gateway(TOKEN, SCOPE, self.root, rate=50)
        self.srv = S.build_server(self.gw, 0)
        self.port = self.srv.server_address[1]
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()

    def tearDown(self):
        self.srv.shutdown()
        self.srv.server_close()
        super().tearDown()

    def req(self, body=None, token=TOKEN, method="POST", headers=None, raw=None):
        data = raw if raw is not None else (None if body is None else json.dumps(body).encode())
        r = urllib.request.Request(f"http://127.0.0.1:{self.port}/", data=data, method=method)
        r.add_header("Content-Type", "application/json")
        r.add_header("Accept", "application/json, text/event-stream")
        if token:
            r.add_header("Authorization", f"Bearer {token}")
        for k, v in (headers or {}).items():
            r.add_header(k, v)
        try:
            with urllib.request.urlopen(r, timeout=10) as resp:
                txt = resp.read().decode()
                return resp.status, (json.loads(txt) if txt else None)
        except urllib.error.HTTPError as e:
            with e:
                txt = e.read().decode()
            return e.code, (json.loads(txt) if txt else None)

    def call(self, name, args=None, mid=1):
        return self.req({"jsonrpc": "2.0", "id": mid, "method": "tools/call",
                         "params": {"name": name, "arguments": args or {}}})

    def test_binds_loopback_only(self):
        self.assertEqual(self.srv.server_address[0], "127.0.0.1")
        self.assertEqual(S.HOST, "127.0.0.1")

    def test_auth(self):
        self.assertEqual(self.req({"jsonrpc": "2.0", "id": 1, "method": "ping"}, token=None)[0], 401)
        self.assertEqual(self.req({"jsonrpc": "2.0", "id": 1, "method": "ping"}, token="x" * 40)[0], 401)
        self.assertEqual(self.req({"jsonrpc": "2.0", "id": 1, "method": "ping"})[0], 200)

    def test_origin_refused(self):
        code, _ = self.req({"jsonrpc": "2.0", "id": 1, "method": "ping"}, headers={"Origin": "https://evil.example"})
        self.assertEqual(code, 403)

    def test_get_is_405(self):
        self.assertEqual(self.req(method="GET")[0], 405)

    def test_initialize_and_list(self):
        code, r = self.req({"jsonrpc": "2.0", "id": 1, "method": "initialize",
                            "params": {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "t"}}})
        self.assertEqual(code, 200)
        self.assertEqual(r["result"]["protocolVersion"], "2025-03-26")
        self.assertEqual(self.req({"jsonrpc": "2.0", "method": "notifications/initialized"})[0], 202)
        code, r = self.req({"jsonrpc": "2.0", "id": 2, "method": "tools/list"})
        self.assertEqual(sorted(t["name"] for t in r["result"]["tools"]),
                         ["list_notes", "read_compass", "read_daily_note", "read_note", "search_notes"])

    def test_read_compass_redacts_and_audit_holds_no_text(self):
        code, r = self.call("read_compass")
        text = r["result"]["content"][0]["text"]
        self.assertFalse(r["result"]["isError"])
        self.assertIn("MARKER-COMPASS-77", text)
        self.assertNotIn("jane.doe@example.com", text)
        self.assertNotIn("555-0142", text)
        audit = (self.state / "audit.jsonl").read_text(encoding="utf-8")
        self.assertNotIn("MARKER-COMPASS-77", audit)
        self.assertIn('"tool": "read_compass"', audit)

    def test_credential_note_blocked_over_http(self):
        code, r = self.call("read_daily_note", {"date": "2026-11-03"})
        self.assertTrue(r["result"]["isError"])
        self.assertIn("blocked", r["result"]["content"][0]["text"])
        self.assertNotIn(FAKE_KEY, json.dumps(r))
        self.assertIn("secret.anthropic", (self.state / "audit.jsonl").read_text(encoding="utf-8"))

    def test_identity_redaction_over_http(self):
        (self.root / "journal" / "daily" / "2026-11-02.md").write_text("Met Maria Santos re: retainer.\n", encoding="utf-8")
        self.gw.ident_rx = S.compile_terms(["Maria Santos"])
        code, r = self.call("read_daily_note", {"date": "2026-11-02"})
        text = r["result"]["content"][0]["text"]
        self.assertNotIn("Maria Santos", text)
        self.assertIn("[REDACTED:identity.term]", text)

    def test_denied_path_over_http(self):
        code, r = self.call("read_note", {"path": "areas/auctus/state.md"})
        self.assertTrue(r["result"]["isError"])
        self.assertNotIn("prospect", r["result"]["content"][0]["text"])

    def test_unknown_tool_and_method(self):
        self.assertIn("error", self.call("write_note", {"path": "x.md"})[1])
        self.assertEqual(self.req({"jsonrpc": "2.0", "id": 9, "method": "resources/list"})[1]["error"]["code"], -32601)

    def test_body_too_large(self):
        big = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "ping", "pad": "x" * (70 * 1024)}).encode()
        self.assertEqual(self.req(raw=big)[0], 413)

    def test_batch_refused(self):
        self.assertEqual(self.req(raw=json.dumps([{"jsonrpc": "2.0", "id": 1, "method": "ping"}]).encode())[0], 400)

    def test_kill_switch(self):
        self.state.mkdir(parents=True, exist_ok=True)
        (self.state / "KILL").write_text("x", encoding="utf-8")
        self.assertEqual(self.req({"jsonrpc": "2.0", "id": 1, "method": "ping"})[0], 503)

    def test_rate_limit(self):
        self.gw.rate = 3
        codes = [self.req({"jsonrpc": "2.0", "id": i, "method": "ping"})[0] for i in range(5)]
        self.assertEqual(codes[:3], [200, 200, 200])
        self.assertEqual(codes[3], 429)

    def test_search_answer_is_uniform_with_or_without_a_credential(self):
        _, a = self.call("search_notes", {"query": "sk-ant"}, mid=1)            # a credential exists for this
        _, b = self.call("search_notes", {"query": "zz-nothing-here"}, mid=1)   # nothing exists for this
        self.assertEqual(a["result"], b["result"])
        self.assertEqual(a["result"]["content"][0]["text"], S.NO_RESULTS)

    def test_search_identity_redaction_over_http(self):
        (self.root / "journal" / "daily" / "2026-11-02.md").write_text("Met Maria Santos re: retainer.\n", encoding="utf-8")
        self.gw.ident_rx = S.compile_terms(["Maria Santos"])
        _, r = self.call("search_notes", {"query": "santos"})
        self.assertEqual(r["result"]["content"][0]["text"], S.NO_RESULTS)

    def test_search_falls_back_to_no_results_if_filter_blocks(self):
        real = S.run_tool
        S.run_tool = lambda *a, **k: (f"journal/daily/x.md:1: {FAKE_KEY}", False)
        try:
            _, r = self.call("search_notes", {"query": "anything"})
            self.assertEqual((r["result"]["content"][0]["text"], r["result"]["isError"]), (S.NO_RESULTS, False))
            _, r2 = self.call("read_note", {"path": "journal/daily/x.md"})  # control: other tools still say blocked
            self.assertIn("blocked", r2["result"]["content"][0]["text"])
        finally:
            S.run_tool = real


class TestHardening(Base):
    """Fix 2 (decision 2026-11-06 condition 2): socket timeout, connection cap, pre-auth audit cap."""

    def serve(self, timeout_s, max_conns):
        saved = S.SOCKET_TIMEOUT_S
        S.SOCKET_TIMEOUT_S = timeout_s  # read by make_handler when the class is built
        try:
            self.gw = S.Gateway(TOKEN, SCOPE, self.root, rate=50)
            self.srv = S.build_server(self.gw, 0, max_conns=max_conns)
        finally:
            S.SOCKET_TIMEOUT_S = saved
        self.port = self.srv.server_address[1]
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()

    def tearDown(self):
        if getattr(self, "srv", None):
            self.srv.shutdown()
            self.srv.server_close()
        super().tearDown()

    def stalled(self):
        s = socket.create_connection(("127.0.0.1", self.port), timeout=5)
        s.sendall(b"POST / HTTP/1.1\r\nHost: x\r\n")  # headers never finish: a slowloris client
        return s

    def ping(self):
        r = urllib.request.Request(f"http://127.0.0.1:{self.port}/", method="POST",
                                   data=json.dumps({"jsonrpc": "2.0", "id": 1, "method": "ping"}).encode())
        r.add_header("Content-Type", "application/json")
        r.add_header("Authorization", f"Bearer {TOKEN}")
        with urllib.request.urlopen(r, timeout=10) as resp:
            return resp.status

    def test_slow_client_is_dropped_by_the_socket_timeout(self):
        self.serve(timeout_s=1, max_conns=4)
        s = self.stalled()
        t0 = time.monotonic()
        try:
            data = s.recv(1024)  # the server must hang up on its own, long before our 5 s
        finally:
            s.close()
        self.assertEqual(data, b"")
        self.assertLess(time.monotonic() - t0, 4)

    def test_connection_over_the_cap_is_closed_and_the_server_recovers(self):
        self.serve(timeout_s=5, max_conns=2)
        h1, h2 = self.stalled(), self.stalled()
        time.sleep(0.3)
        c3 = socket.create_connection(("127.0.0.1", self.port), timeout=3)
        try:
            c3.sendall(b"POST / HTTP/1.1\r\nHost: x\r\n")
            self.assertEqual(c3.recv(1024), b"")  # closed at accept, not left waiting for headers
        finally:
            c3.close()
        h1.close()
        h2.close()
        time.sleep(0.5)
        self.assertEqual(self.ping(), 200)  # slots came back
        self.assertIn("connection cap", (self.state / "audit.jsonl").read_text(encoding="utf-8"))

    def test_preauth_audit_is_capped_and_counts_what_it_dropped(self):
        gw = S.Gateway(TOKEN, SCOPE, self.root)
        gw.preauth_audit_rate = 3
        wrote = [gw.preauth_audit({"status": 401, "why": "auth"}) for _ in range(10)]
        self.assertEqual(wrote, [True] * 3 + [False] * 7)
        lines = (self.state / "audit.jsonl").read_text(encoding="utf-8").splitlines()
        self.assertEqual(len(lines), 3)
        gw._pre_calls.clear()  # the minute rolls over
        self.assertTrue(gw.preauth_audit({"status": 401, "why": "auth"}))
        last = json.loads((self.state / "audit.jsonl").read_text(encoding="utf-8").splitlines()[-1])
        self.assertEqual(last["suppressed_since_last"], 7)

    def test_unauthenticated_flood_still_gets_401_but_writes_few_lines(self):
        self.serve(timeout_s=5, max_conns=8)
        self.gw.preauth_audit_rate = 2
        codes = []
        for i in range(6):
            r = urllib.request.Request(f"http://127.0.0.1:{self.port}/", method="POST",
                                       data=json.dumps({"jsonrpc": "2.0", "id": i, "method": "ping"}).encode())
            r.add_header("Content-Type", "application/json")
            try:
                urllib.request.urlopen(r, timeout=10)
                codes.append(200)
            except urllib.error.HTTPError as e:
                with e:
                    codes.append(e.code)
        self.assertEqual(codes, [401] * 6)
        n401 = sum(1 for l in (self.state / "audit.jsonl").read_text(encoding="utf-8").splitlines() if '"status": 401' in l)
        self.assertEqual(n401, 2)


class TestServeGate(Base):
    def run_serve(self):
        env = dict(os.environ, MUSE_MCP_ROOT=str(self.root), MUSE_MCP_STATE=str(self.state),
                   MUSE_MCP_SCOPE=str(HERE / "scope.json"), MUSE_MCP_PORT="0")
        return subprocess.run([sys.executable, "-I", str(SERVER_PY), "serve"], env=env,
                              capture_output=True, text=True, timeout=20)

    def test_refuses_without_ratification(self):
        self.state.mkdir(parents=True, exist_ok=True)
        (self.state / "token").write_text(TOKEN, encoding="utf-8")
        r = self.run_serve()
        self.assertEqual(r.returncode, 3, r.stderr)
        self.assertIn("ratified", r.stderr)

    def test_refuses_without_token(self):
        (self.root / "decisions" / "2026-11-05-muse-mcp.md").write_text("## Ratification\n", encoding="utf-8")
        r = self.run_serve()
        self.assertEqual(r.returncode, 3, r.stderr)
        self.assertIn("token", r.stderr)

    def test_refuses_with_empty_name_denylist(self):
        if shutil.which("node") is None:
            self.skipTest("node not on PATH")
        (self.root / "decisions" / "2026-11-05-muse-mcp.md").write_text("## Ratification\n", encoding="utf-8")
        self.state.mkdir(parents=True, exist_ok=True)
        (self.state / "token").write_text(TOKEN, encoding="utf-8")
        r = self.run_serve()  # temp repo has no areas/network: zero terms
        self.assertEqual(r.returncode, 3, r.stderr)
        self.assertIn("denylist", r.stderr)


if __name__ == "__main__":
    unittest.main(verbosity=1)
