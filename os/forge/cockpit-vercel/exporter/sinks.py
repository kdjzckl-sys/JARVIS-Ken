"""Where a validated snapshot goes. Outbound only: nothing here ever reads back
from a sink to decide anything (ruling, "Push direction").

FileSink   default. Tests and the local preview. Atomic temp+rename writes.
NeonSink   the store. INSERT-only credential from COCKPIT_WRITER_URL, sent over
           Neon's SQL-over-HTTPS endpoint (the protocol @neondatabase/serverless
           1.2.0 speaks: POST https://api.<region-host>/sql with the connection
           string in the Neon-Connection-String header). Refuses without the env
           var. NOT RUN in the v1 build: it needs Kenneth's Neon project and an
           ultron re-gate first.
"""
from __future__ import annotations

import datetime as dt
import json
import os
import re
import ssl
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Callable, Optional

HEARTBEAT_RETENTION = dt.timedelta(days=7)


class SinkError(Exception):
    def __init__(self, code: str):
        super().__init__(code)
        self.code = code


def atomic_write(p: Path, data: bytes) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_name(p.name + f".tmp{os.getpid()}")
    with open(tmp, "wb") as fh:
        fh.write(data)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp, p)


def _ts(s: str) -> dt.datetime:
    return dt.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc)


class FileSink:
    """<dir>/snapshot.json (latest only), <dir>/heartbeat.json (latest),
    <dir>/heartbeats.jsonl (7 days). The web app's file source reads the first two."""

    def __init__(self, d: Path):
        self.d = Path(d)
        self.name = "file"

    def _current_seq(self, fname: str) -> int:
        try:
            return int(json.loads((self.d / fname).read_text(encoding="utf-8"))["seq"])
        except (FileNotFoundError, KeyError, ValueError, json.JSONDecodeError):
            return 0

    def write_snapshot(self, seq: int, snap: dict, payload: bytes) -> None:
        # The store-side mirror of the Neon trigger: seq only ever increases.
        if seq <= self._current_seq("snapshot.json"):
            raise SinkError("seq_regression")
        try:
            atomic_write(self.d / "snapshot.json", payload)
        except OSError:
            raise SinkError("file_write") from None

    def write_heartbeat(self, hb: dict, payload: bytes) -> None:
        if hb["seq"] <= self._current_seq("heartbeat.json"):
            raise SinkError("seq_regression")
        try:
            cutoff = _ts(hb["generated_at"]) - HEARTBEAT_RETENTION
            keep = []
            hist = self.d / "heartbeats.jsonl"
            if hist.is_file():
                for ln in hist.read_text(encoding="utf-8").splitlines():
                    try:
                        if _ts(json.loads(ln)["generated_at"]) >= cutoff:
                            keep.append(ln)
                    except (KeyError, ValueError, json.JSONDecodeError):
                        continue
            keep.append(payload.decode("ascii"))
            atomic_write(hist, ("\n".join(keep) + "\n").encode("ascii"))
            atomic_write(self.d / "heartbeat.json", payload)
        except OSError:
            raise SinkError("file_write") from None


# ------------------------------------------------------------------ Neon

_PG_URL = re.compile(r"^postgres(?:ql)?://[^\s/@]+@(?P<host>[A-Za-z0-9.-]+)(?::\d+)?/[A-Za-z0-9_-]+(?:\?\S*)?$")
_NEON_HOST = re.compile(r"^[a-z0-9-]+\.[a-z0-9.-]+\.neon\.tech$")


def neon_endpoint(conn: str) -> str:
    """https://api.<host minus its first label>/sql, as the official driver builds it."""
    m = _PG_URL.match(conn)
    if not m:
        raise SinkError("writer_url_malformed")
    host = m.group("host").lower()
    if not _NEON_HOST.match(host):
        raise SinkError("writer_url_not_neon")
    return "https://api." + host.split(".", 1)[1] + "/sql"


Post = Callable[[str, dict, bytes], tuple[int, bytes]]


def _https_post(url: str, headers: dict, body: bytes) -> tuple[int, bytes]:
    ctx = ssl.create_default_context()
    req = urllib.request.Request(url, data=body, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=30, context=ctx) as r:
            return r.status, r.read(65536)
    except urllib.error.HTTPError as e:
        return e.code, e.read(65536)


class NeonSink:
    name = "neon"

    def __init__(self, conn: str, post: Post = _https_post):
        self.conn = conn
        self.url = neon_endpoint(conn)
        self.post = post

    @classmethod
    def from_env(cls) -> "NeonSink":
        """COCKPIT_WRITER_URL from the process environment, else the DPAPI blob
        written by `store-writer-url`. Never from setx, never from the repo."""
        conn = os.environ.get("COCKPIT_WRITER_URL", "")
        if not conn:
            from . import secret
            conn = secret.load_writer_url() or ""
        if not conn:
            raise SystemExit("--sink neon needs COCKPIT_WRITER_URL (the cockpit_writer role's connection string) "
                             "or a DPAPI blob from `store-writer-url`; refusing")
        return cls(conn)

    def _run(self, query: str, params: list[Optional[str]]) -> None:
        headers = {"Content-Type": "application/json", "Neon-Connection-String": self.conn,
                   "Neon-Raw-Text-Output": "true", "Neon-Array-Mode": "true"}
        body = json.dumps({"query": query, "params": params}).encode("utf-8")
        try:
            status, raw = self.post(self.url, headers, body)
        except (OSError, ValueError):
            raise SinkError("neon_unreachable") from None
        if status != 200:
            # The response can echo the statement; it is not logged, only classified.
            text = raw.decode("utf-8", errors="replace")
            raise SinkError("seq_regression" if "cockpit_seq_regression" in text else f"neon_http_{status}")

    def write_snapshot(self, seq: int, snap: dict, payload: bytes) -> None:
        self._run("insert into cockpit.snapshots (seq, generated_at, body) values ($1, $2, $3::jsonb)",
                  [str(seq), snap["generated_at"], payload.decode("ascii")])

    def write_heartbeat(self, hb: dict, payload: bytes) -> None:
        self._run("insert into cockpit.heartbeats (seq, generated_at, export_ok, error_code) values ($1, $2, $3, $4)",
                  [str(hb["seq"]), hb["generated_at"], "true" if hb["export_ok"] else "false", hb["error_code"]])
