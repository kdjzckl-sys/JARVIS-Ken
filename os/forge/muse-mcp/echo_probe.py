"""Muse echo probe: learn how Muse's custom connector really talks, before the real token goes anywhere.

    py -3 -I os/forge/muse-mcp/echo_probe.py [--minutes 15] [--port 3391]

Kenneth runs this INSTEAD of `server.py serve`, with the same Funnel (so Muse's connector URL is the real one).
It prints a THROWAWAY token; he pastes that into Muse as the bearer token and asks Muse to build the connector and
call it once (once with the box up is enough; RESEARCH-v3 Q1 also wants one try with it down).

What it records, per request, to the terminal and <state>/echo-probe.jsonl (outside the repo):
  method, path (no query), header NAMES only, whether an Authorization header came, its scheme word, whether it
  matched the throwaway token (true/false), Content-Type, body length, the JSON-RPC method name, seconds since start.
It never records a header value other than Content-Type and the auth scheme word, and never a body.

It answers like a minimal MCP server (initialize, tools/list with one no-op tool, tools/call) so Muse goes all the way
through its flow. It holds no data, reads no file, and stops on its own after --minutes (max 60) or 200 requests.
Binds 127.0.0.1 only. Not the bridge: it isn't pinned by audit_gate and serves nothing of Kenneth's.
"""
from __future__ import annotations

import argparse
import hmac
import json
import os
import secrets
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HOST = "127.0.0.1"
MAX_BODY = 64 * 1024
MAX_REQUESTS = 200
SAFE_TYPE_CHARS = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789/-+.;= ")


def state_dir() -> Path:
    override = os.environ.get("MUSE_MCP_STATE")
    if override:
        return Path(override)
    base = os.environ.get("LOCALAPPDATA") or str(Path.home() / ".local" / "share")
    return Path(base) / "jarvis" / "muse-mcp"


class Probe:
    def __init__(self, token: str, log_path: Path | None, out=sys.stdout):
        self.token, self.log_path, self.out = token, log_path, out
        self.t0 = time.monotonic()
        self.count = 0
        self.lock = threading.Lock()
        self.done = threading.Event()

    def record(self, entry: dict) -> None:
        with self.lock:
            self.count += 1
            entry = {"n": self.count, "t": round(time.monotonic() - self.t0, 2), **entry}
            line = json.dumps(entry, sort_keys=True)
            print(line, file=self.out, flush=True)
            if self.log_path is not None:
                try:
                    self.log_path.parent.mkdir(parents=True, exist_ok=True)
                    with open(self.log_path, "a", encoding="utf-8") as fh:
                        fh.write(line + "\n")
                except OSError:
                    pass
            if self.count >= MAX_REQUESTS:
                self.done.set()


def reply_for(rpc_method: str | None, mid) -> dict | None:
    if rpc_method is None:
        return {"ok": True, "probe": "muse echo probe"}
    if mid is None:
        return None  # a notification: 202, no body
    if rpc_method == "initialize":
        return {"jsonrpc": "2.0", "id": mid, "result": {
            "protocolVersion": "2025-06-18", "capabilities": {"tools": {"listChanged": False}},
            "serverInfo": {"name": "jarvis-muse-echo-probe", "version": "0.1.0"},
            "instructions": "A connection test. It has one tool, echo_probe, which does nothing."}}
    if rpc_method == "tools/list":
        return {"jsonrpc": "2.0", "id": mid, "result": {"tools": [{
            "name": "echo_probe", "description": "Does nothing; proves the connector can call a tool.",
            "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False},
            "annotations": {"readOnlyHint": True}}]}}
    if rpc_method == "tools/call":
        return {"jsonrpc": "2.0", "id": mid, "result": {"content": [{"type": "text", "text": "probe ok"}],
                                                        "isError": False}}
    if rpc_method == "ping":
        return {"jsonrpc": "2.0", "id": mid, "result": {}}
    return {"jsonrpc": "2.0", "id": mid, "error": {"code": -32601, "message": "method not found"}}


def make_handler(probe: Probe):
    class Handler(BaseHTTPRequestHandler):
        server_version = "jarvis-muse-echo-probe/0.1"
        sys_version = ""
        timeout = 10

        def log_message(self, *a):
            pass

        def _handle(self):
            names = sorted({k.lower() for k in self.headers.keys()})
            auth = self.headers.get("Authorization")
            scheme = auth.split(" ", 1)[0][:20] if auth else None
            matched = bool(auth) and hmac.compare_digest(auth.encode("utf-8", "replace"),
                                                         f"Bearer {probe.token}".encode())
            ctype = self.headers.get("Content-Type")
            ctype = "".join(c for c in ctype[:80] if c in SAFE_TYPE_CHARS) if ctype else None
            length = self.headers.get("Content-Length")
            n = int(length) if length and length.isascii() and length.isdigit() else 0
            body = self.rfile.read(min(n, MAX_BODY)) if n else b""
            rpc_method, mid = None, None
            try:
                msg = json.loads(body.decode("utf-8")) if body else None
                if isinstance(msg, dict):
                    m = msg.get("method")
                    rpc_method = m[:40] if isinstance(m, str) else None
                    mid = msg.get("id")
            except (ValueError, UnicodeDecodeError):
                rpc_method = "<not json>"
            probe.record({"method": self.command, "path": self.path.split("?", 1)[0][:80], "header_names": names,
                          "auth_present": bool(auth), "auth_scheme": scheme, "auth_matches_probe_token": matched,
                          "content_type": ctype, "body_bytes": n, "jsonrpc_method": rpc_method})
            resp = reply_for(rpc_method if rpc_method != "<not json>" else None, mid) if self.command == "POST" \
                else {"ok": True, "probe": "muse echo probe"}
            data = b"" if resp is None else json.dumps(resp).encode("utf-8")
            self.send_response(202 if resp is None else 200)
            if data:
                self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            if data:
                self.wfile.write(data)

        do_GET = do_POST = do_PUT = do_DELETE = do_PATCH = do_HEAD = _handle

    return Handler


def run(port: int, minutes: float, token: str | None = None, log_path: Path | None = None, out=sys.stdout):
    token = token or secrets.token_urlsafe(24)
    probe = Probe(token, log_path, out)
    srv = ThreadingHTTPServer((HOST, port), make_handler(probe))
    srv.daemon_threads = True
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, probe, token


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="Muse echo probe (connection test, no data)")
    ap.add_argument("--minutes", type=float, default=15.0)
    ap.add_argument("--port", type=int, default=int(os.environ.get("MUSE_MCP_PORT") or 3391))
    a = ap.parse_args(argv[1:])
    minutes = max(1.0, min(a.minutes, 60.0))
    log_path = state_dir() / "echo-probe.jsonl"
    try:
        srv, probe, token = run(a.port, minutes, log_path=log_path)
    except OSError as e:
        print(f"REFUSED: port {a.port} is busy ({type(e).__name__}). Stop `server.py serve` first.", file=sys.stderr)
        return 3
    print(f"Echo probe on http://{HOST}:{a.port} for {minutes:.0f} min (or {MAX_REQUESTS} requests). Funnel it like the "
          f"bridge.\nTHROWAWAY test token (not the real one; dies with this probe):\n  {token}\n"
          f"In Muse: build the connector to your Funnel URL with header  Authorization: Bearer <that token>, then call "
          f"its tool once.\nRecording header NAMES only to {log_path}. Ctrl+C stops.", flush=True)
    try:
        probe.done.wait(minutes * 60)
    except KeyboardInterrupt:
        pass
    finally:
        srv.shutdown()
        srv.server_close()
    print(f"Probe stopped after {probe.count} request(s). Show ANVIL {log_path}.", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
