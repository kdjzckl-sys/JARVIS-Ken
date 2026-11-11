"""Tests for the Muse echo probe: it records header NAMES only, answers the MCP handshake, and binds loopback.

    py -3 -I os/forge/muse-mcp/test_echo_probe.py
"""
from __future__ import annotations

import http.client
import importlib.util
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
_spec = importlib.util.spec_from_file_location("echo_probe", Path(__file__).resolve().parent / "echo_probe.py")
P = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(P)


class TestEchoProbe(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="echo-probe-"))
        self.out = io.StringIO()
        self.srv, self.probe, self.token = P.run(0, 1, token="probe-token-1234567890", log_path=self.tmp / "log.jsonl",
                                                 out=self.out)
        self.port = self.srv.server_address[1]

    def tearDown(self):
        self.srv.shutdown()
        self.srv.server_close()

    def post(self, body: dict, headers: dict):
        c = http.client.HTTPConnection("127.0.0.1", self.port, timeout=10)
        data = json.dumps(body).encode()
        c.request("POST", "/mcp?secret=q", body=data, headers={"Content-Type": "application/json", **headers})
        r = c.getresponse()
        out = (r.status, r.read())
        c.close()
        return out

    def lines(self):
        return [json.loads(x) for x in (self.tmp / "log.jsonl").read_text(encoding="utf-8").splitlines()]

    def test_records_names_never_values(self):
        st, body = self.post({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"secret": "p4ss"}},
                             {"Authorization": "Bearer probe-token-1234567890", "X-Muse-Trace": "trace-value-xyz"})
        self.assertEqual(st, 200)
        self.assertEqual(json.loads(body)["result"]["serverInfo"]["name"], "jarvis-muse-echo-probe")
        rec = self.lines()[0]
        self.assertIn("authorization", rec["header_names"])
        self.assertIn("x-muse-trace", rec["header_names"])
        self.assertTrue(rec["auth_matches_probe_token"])
        self.assertEqual(rec["auth_scheme"], "Bearer")
        self.assertEqual(rec["jsonrpc_method"], "initialize")
        self.assertEqual(rec["path"], "/mcp")  # no query string
        disk = (self.tmp / "log.jsonl").read_text(encoding="utf-8") + self.out.getvalue()
        for value in ("probe-token-1234567890", "trace-value-xyz", "p4ss", "secret=q"):
            self.assertNotIn(value, disk)

    def test_a_wrong_or_missing_token_is_reported_not_echoed(self):
        self.post({"jsonrpc": "2.0", "id": 2, "method": "tools/list"}, {"Authorization": "Bearer something-else"})
        self.post({"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "echo_probe"}}, {})
        a, b = self.lines()
        self.assertFalse(a["auth_matches_probe_token"])
        self.assertTrue(a["auth_present"])
        self.assertFalse(b["auth_present"])
        self.assertNotIn("something-else", (self.tmp / "log.jsonl").read_text(encoding="utf-8"))

    def test_mcp_flow_answers(self):
        _, body = self.post({"jsonrpc": "2.0", "id": 4, "method": "tools/list"}, {})
        self.assertEqual(json.loads(body)["result"]["tools"][0]["name"], "echo_probe")
        _, body = self.post({"jsonrpc": "2.0", "id": 5, "method": "tools/call", "params": {"name": "echo_probe"}}, {})
        self.assertEqual(json.loads(body)["result"]["content"][0]["text"], "probe ok")
        st, body = self.post({"jsonrpc": "2.0", "method": "notifications/initialized"}, {})
        self.assertEqual((st, body), (202, b""))

    def test_loopback_only_and_stops_at_the_request_cap(self):
        self.assertEqual(self.srv.server_address[0], "127.0.0.1")
        self.assertEqual(P.HOST, "127.0.0.1")
        old = P.MAX_REQUESTS
        try:
            P.MAX_REQUESTS = 2
            self.post({"jsonrpc": "2.0", "id": 6, "method": "ping"}, {})
            self.post({"jsonrpc": "2.0", "id": 7, "method": "ping"}, {})
            self.assertTrue(self.probe.done.is_set())
        finally:
            P.MAX_REQUESTS = old


if __name__ == "__main__":
    unittest.main(verbosity=1)
