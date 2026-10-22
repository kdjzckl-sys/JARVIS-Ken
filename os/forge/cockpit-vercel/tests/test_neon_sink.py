"""Neon sink request construction, with a fake transport. NO network, NO real store."""
from __future__ import annotations

import json
import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import _util  # noqa: F401  (sys.path)
from exporter import export_snapshot as X
from exporter import secret, sinks

FAKE = "postgresql://cockpit_writer:notareal0password@ep-quiet-fog-a1b2c3d4.us-east-2.aws.neon.tech/neondb?sslmode=require"


class Endpoint(unittest.TestCase):
    def test_endpoint_matches_driver(self):
        self.assertEqual(sinks.neon_endpoint(FAKE), "https://api.us-east-2.aws.neon.tech/sql")

    def test_non_neon_host_refused(self):
        with self.assertRaises(sinks.SinkError):
            sinks.neon_endpoint("postgresql://u:p@db.example.com/x")
        with self.assertRaises(sinks.SinkError):
            sinks.neon_endpoint("not a url")


class Requests(unittest.TestCase):
    def setUp(self):
        self.calls = []

        def post(url, headers, body):
            self.calls.append((url, headers, json.loads(body)))
            return 200, b'{"rows":[]}'

        self.sink = sinks.NeonSink(FAKE, post=post)

    def test_snapshot_insert_is_parameterized(self):
        snap = {"generated_at": "2026-10-22T18:00:00Z"}
        self.sink.write_snapshot(7, snap, b'{"seq":7}')
        url, headers, body = self.calls[0]
        self.assertEqual(url, "https://api.us-east-2.aws.neon.tech/sql")
        self.assertEqual(headers["Neon-Connection-String"], FAKE)
        self.assertTrue(body["query"].startswith("insert into cockpit.snapshots"))
        self.assertEqual(body["params"], ["7", "2026-10-22T18:00:00Z", '{"seq":7}'])

    def test_heartbeat_insert(self):
        hb = {"v": 1, "seq": 8, "generated_at": "2026-10-22T18:05:00Z", "export_ok": False, "error_code": "backstop_hit"}
        self.sink.write_heartbeat(hb, X.canonical(hb))
        body = self.calls[0][2]
        self.assertTrue(body["query"].startswith("insert into cockpit.heartbeats"))
        self.assertEqual(body["params"], ["8", "2026-10-22T18:05:00Z", "false", "backstop_hit"])

    def test_seq_regression_mapped(self):
        s = sinks.NeonSink(FAKE, post=lambda u, h, b: (400, b'{"message":"cockpit_seq_regression: 3 <= 9"}'))
        with self.assertRaises(sinks.SinkError) as cm:
            s.write_snapshot(3, {"generated_at": "2026-10-22T18:00:00Z"}, b"{}")
        self.assertEqual(cm.exception.code, "seq_regression")

    def test_http_error_never_echoes_body(self):
        s = sinks.NeonSink(FAKE, post=lambda u, h, b: (500, b"secret-ish server text"))
        with self.assertRaises(sinks.SinkError) as cm:
            s.write_heartbeat({"seq": 1, "generated_at": "x", "export_ok": True, "error_code": "none"}, b"{}")
        self.assertEqual(str(cm.exception), "neon_http_500")


class Refusals(unittest.TestCase):
    def test_refuses_without_credential(self):
        tmp = tempfile.mkdtemp(prefix="cockpit-lad-")
        try:
            env = {k: v for k, v in os.environ.items() if k != "COCKPIT_WRITER_URL"}
            env["LOCALAPPDATA"] = tmp
            with mock.patch.dict(os.environ, env, clear=True):
                with self.assertRaises(SystemExit):
                    sinks.NeonSink.from_env()
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    @unittest.skipUnless(sys.platform == "win32", "DPAPI is Windows-only")
    def test_dpapi_round_trip(self):
        tmp = tempfile.mkdtemp(prefix="cockpit-lad-")
        try:
            with mock.patch.dict(os.environ, {"LOCALAPPDATA": tmp}):
                p = secret.store_writer_url(FAKE)
                self.assertNotIn(b"notareal0password", p.read_bytes())
                self.assertEqual(secret.load_writer_url(), FAKE)
                os.environ.pop("COCKPIT_WRITER_URL", None)
                self.assertEqual(sinks.NeonSink.from_env().conn, FAKE)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


class Installer(unittest.TestCase):
    def test_dry_run_registers_nothing(self):
        from exporter import install_task
        with mock.patch.object(install_task.subprocess, "run") as run, \
                mock.patch("sys.stdout", new_callable=lambda: __import__("io").StringIO()) as out:
            rc = install_task.main([])
        self.assertEqual(rc, 0)
        run.assert_not_called()
        self.assertIn("DRY RUN", out.getvalue())
        self.assertIn("JARVIS-Cockpit-Heartbeat", out.getvalue())

    def test_install_neon_without_credential_refuses(self):
        from exporter import install_task
        tmp = tempfile.mkdtemp(prefix="cockpit-lad-")
        try:
            env = {k: v for k, v in os.environ.items() if k != "COCKPIT_WRITER_URL"}
            env["LOCALAPPDATA"] = tmp
            with mock.patch.dict(os.environ, env, clear=True), \
                    mock.patch.object(install_task.subprocess, "run") as run:
                rc = install_task.main(["--install"])
            self.assertEqual(rc, 2)
            run.assert_not_called()
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_sink_metacharacters_refused(self):
        from exporter import install_task
        with mock.patch.object(install_task.subprocess, "run") as run:
            self.assertEqual(install_task.main(["--sink", "file:C:/x'; calc", "--install"]), 1)
        run.assert_not_called()


if __name__ == "__main__":
    unittest.main()
