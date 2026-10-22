#!/usr/bin/env python3
"""Cockpit exporter. Class C: stdlib only, no model, no inbound network.

Builds the closed-schema snapshot from structured box sources, validates it,
scans the literal bytes (revolver egress guard + Class A markers), then pushes.

    python -I -B exporter/export_snapshot.py run --mode heartbeat   # every 5 min
    python -I -B exporter/export_snapshot.py run --mode snapshot    # every 15 min
    python -I -B exporter/export_snapshot.py check                  # build + validate + scan, write nothing
    python -I -B exporter/export_snapshot.py rebase-size            # accept a legitimate size jump

Sinks: --sink file:<dir> (default <state>/sink) or --sink neon (reads
COCKPIT_WRITER_URL from the environment; refuses without it).

Both modes run the full build, validation and scan, so `export_ok` in every
heartbeat describes THIS run, not the last snapshot run. heartbeat mode pushes
only the heartbeat; snapshot mode pushes the snapshot (when it validates and
scans clean) and then the heartbeat. One `seq` counter serves both and only
ever increases; it is persisted before the push, so a crash never reuses one.

Exit codes: 0 pushed and export_ok; 2 export refused (a heartbeat with
export_ok=false was still pushed); 3 could not push at all; 1 usage error.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import sys
import time
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from exporter import backstop, sinks, sources as S, validate  # noqa: E402

EXPORTER_VERSION = "1.0.0"
MAX_BYTES = 64 * 1024
JUMP_FACTOR = 3
ESCALATE_EVERY = dt.timedelta(hours=6)
LOCK_STALE_S = 600


def canonical(obj: dict) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=True, allow_nan=False).encode("ascii")


# ------------------------------------------------------------------ state dir

def default_state_dir() -> Path:
    lad = os.environ.get("LOCALAPPDATA")
    if not lad:
        raise SystemExit("LOCALAPPDATA is unset and --state-dir was not given; refusing to guess")
    return Path(lad) / "jarvis" / "cockpit"


class Lock:
    def __init__(self, d: Path):
        self.p = d / "export.lock"

    def __enter__(self):
        deadline = time.monotonic() + 120
        while True:
            try:
                fd = os.open(self.p, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
                os.write(fd, str(os.getpid()).encode())
                os.close(fd)
                return self
            except FileExistsError:
                try:
                    if time.time() - self.p.stat().st_mtime > LOCK_STALE_S:
                        self.p.unlink()
                        continue
                except FileNotFoundError:
                    continue
                if time.monotonic() > deadline:
                    raise SystemExit("export.lock held for over 120 s; another export is running")
                time.sleep(1)

    def __exit__(self, *exc):
        try:
            self.p.unlink()
        except FileNotFoundError:
            pass


def load_state(d: Path) -> dict:
    try:
        st = json.loads((d / "state.json").read_text(encoding="utf-8"))
        return st if isinstance(st, dict) else {}
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def save_state(d: Path, st: dict) -> None:
    sinks.atomic_write(d / "state.json", json.dumps(st, sort_keys=True).encode("utf-8"))


def log_run(d: Path, rec: dict) -> None:
    """Local only. Codes, counts and section names; never a value from a source."""
    with open(d / "run.log", "a", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps(rec, sort_keys=True) + "\n")


# ------------------------------------------------------------------ build

def build_sections(cx: S.Ctx) -> dict:
    out = {}
    for name, fn in S.BUILDERS:
        try:
            out[name] = fn(cx)
        except Exception as exc:              # one broken source never takes the snapshot down
            cx.problems.append(f"{name}: {type(exc).__name__}")
            out[name] = S.absent()
    return out


def build_snapshot(cx: S.Ctx, seq: int) -> dict:
    return {"v": 1, "seq": seq, "generated_at": S.iso(cx.now), "exporter_version": EXPORTER_VERSION,
            "sections": build_sections(cx)}


def evaluate(cx: S.Ctx, snap: dict, prev_bytes: int | None, guard=None) -> tuple[str, bytes, dict]:
    """-> (error_code, payload bytes, details). error_code 'none' means pushable."""
    errs = validate.snapshot_errors(snap)
    if errs:
        return "schema_invalid", b"", {"schema_errors": errs[:20]}
    payload = canonical(snap)
    if len(payload) > MAX_BYTES:
        return "size_exceeded", payload, {"bytes": len(payload)}
    if prev_bytes and len(payload) > JUMP_FACTOR * prev_bytes:
        return "size_jump", payload, {"bytes": len(payload), "prev_bytes": prev_bytes}
    v = backstop.scan(payload, cx, guard=guard or backstop.run_guard)
    return v.code, payload, {"bytes": len(payload), "backstop": v.summary(), "_verdict": v}


def make_ctx(a) -> S.Ctx:
    root = Path(a.repo).resolve()
    lad = os.environ.get("LOCALAPPDATA", "")
    cc = Path(a.cc_state) if a.cc_state else (Path(lad) / "jarvis" / "command-channel" if lad else root / ".no-cc")
    cal = Path(a.calendar_dir) if a.calendar_dir else (
        Path(lad) / "jarvis" / "calendar-mcp" / "_watch" if lad else root / ".no-calendar")
    fomc = Path(a.fomc) if a.fomc else root.parent / "fomc-engine" / "web" / "data" / "snapshot.json"
    now = S.parse_any(a.now) if a.now else dt.datetime.now(dt.timezone.utc)
    return S.Ctx(root=root, now=now, cc_state=cc, calendar_dir=cal, fomc_snapshot=fomc)


def resolve_sink(spec: str | None, state_dir: Path):
    if not spec:
        return sinks.FileSink(state_dir / "sink")
    if spec == "neon":
        return sinks.NeonSink.from_env()
    if spec.startswith("file:") and len(spec) > 5:
        return sinks.FileSink(Path(spec[5:]))
    raise SystemExit("--sink must be file:<dir> or neon")


# ------------------------------------------------------------------ commands

def cmd_run(a) -> int:
    state_dir = Path(a.state_dir) if a.state_dir else default_state_dir()
    state_dir.mkdir(parents=True, exist_ok=True)
    sink = resolve_sink(a.sink, state_dir)
    cx = make_ctx(a)
    escalate_to = Path(a.escalate_to) if a.escalate_to else cx.root / "runtime" / "agent-bus.jsonl"
    with Lock(state_dir):
        st = load_state(state_dir)
        seq = int(st.get("seq") or 0) + 1
        st["seq"] = seq
        save_state(state_dir, st)                   # burn the seq before anything can push it
        try:
            snap = build_snapshot(cx, seq)
            code, payload, det = evaluate(cx, snap, st.get("last_snapshot_bytes"))
        except Exception as exc:
            cx.problems.append(f"internal: {type(exc).__name__}")
            code, payload, det = "internal", b"", {}
        verdict = det.pop("_verdict", None)
        if code == "backstop_hit" and verdict is not None:
            last = st.get("last_escalated_at")
            due = not last or cx.now - S.parse_any(last) >= ESCALATE_EVERY
            if due:
                try:
                    with open(escalate_to, "a", encoding="utf-8", newline="\n") as fh:
                        fh.write(json.dumps(backstop.escalation_line(verdict, cx.now)) + "\n")
                    st["last_escalated_at"] = S.iso(cx.now)
                except OSError:
                    cx.problems.append("escalation write failed")
        ok = code == "none"
        hb = {"v": 1, "seq": seq, "generated_at": S.iso(cx.now), "export_ok": ok, "error_code": code}
        if validate.heartbeat_errors(hb):
            raise SystemExit("heartbeat failed its own schema; refusing to push")
        pushed = []
        try:
            if ok and a.mode == "snapshot":
                sink.write_snapshot(seq, snap, payload)
                st["last_snapshot_bytes"] = len(payload)
                pushed.append("snapshot")
            sink.write_heartbeat(hb, canonical(hb))
            pushed.append("heartbeat")
            rc = 0 if ok else 2
        except sinks.SinkError as exc:
            cx.problems.append(f"sink: {exc.code}")
            rc = 3
        save_state(state_dir, st)
        log_run(state_dir, {"ts": S.iso(cx.now), "mode": a.mode, "seq": seq, "code": code, "pushed": pushed,
                            "bytes": det.get("bytes"), "prev_bytes": det.get("prev_bytes"),
                            "absent": sorted(k for k, v in snap["sections"].items() if v["data"] is None)
                            if code != "internal" else None,
                            "backstop": det.get("backstop"), "schema_errors": det.get("schema_errors"),
                            "problems": cx.problems, "sink": sink.name})
    print(json.dumps({"seq": seq, "code": code, "pushed": pushed, "sink": sink.name, "rc": rc}))
    return rc


def cmd_check(a) -> int:
    cx = make_ctx(a)
    snap = build_snapshot(cx, 1)
    code, payload, det = evaluate(cx, snap, None)
    det.pop("_verdict", None)
    print(json.dumps({
        "code": code,
        "bytes": det.get("bytes"),
        "present": sorted(k for k, v in snap["sections"].items() if v["data"] is not None),
        "absent": sorted(k for k, v in snap["sections"].items() if v["data"] is None),
        "backstop": det.get("backstop"),
        "schema_errors": det.get("schema_errors"),
        "problems": cx.problems,
    }, indent=2))
    return 0 if code == "none" else 2


def cmd_rebase_size(a) -> int:
    state_dir = Path(a.state_dir) if a.state_dir else default_state_dir()
    with Lock(state_dir):
        st = load_state(state_dir)
        old = st.pop("last_snapshot_bytes", None)
        save_state(state_dir, st)
    print(json.dumps({"rebased": True, "previous_baseline_bytes": old}))
    return 0


def cmd_store_writer_url(a) -> int:
    """Prompt for the cockpit_writer connection string (no echo) and DPAPI-seal it."""
    import getpass

    from exporter import secret
    url = getpass.getpass("cockpit_writer connection string (input hidden): ").strip()
    sinks.neon_endpoint(url)                     # refuse a malformed or non-Neon string before storing it
    p = secret.store_writer_url(url)
    if secret.load_writer_url() != url:
        raise SystemExit("stored blob did not round-trip; nothing usable was written")
    print(json.dumps({"stored": str(p), "scope": "DPAPI CurrentUser"}))
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0], allow_abbrev=False)
    sp = ap.add_subparsers(dest="cmd", required=True)

    def common(p):
        p.add_argument("--repo", default=str(S.CODE_REPO), help="JARVIS root to read sources from")
        p.add_argument("--cc-state", help="command-channel state dir (default %%LOCALAPPDATA%%\\jarvis\\command-channel)")
        p.add_argument("--calendar-dir", help="calendar-mcp watch dir (default %%LOCALAPPDATA%%\\jarvis\\calendar-mcp\\_watch)")
        p.add_argument("--fomc", help="fomc-engine web/data/snapshot.json (default ../fomc-engine/...)")
        p.add_argument("--now", help="ISO time to build at (tests only)")

    r = sp.add_parser("run", allow_abbrev=False)
    common(r)
    r.add_argument("--mode", choices=("heartbeat", "snapshot"), required=True)
    r.add_argument("--sink")
    r.add_argument("--state-dir")
    r.add_argument("--escalate-to", help="bus file for the backstop escalation (default runtime/agent-bus.jsonl)")
    c = sp.add_parser("check", allow_abbrev=False)
    common(c)
    b = sp.add_parser("rebase-size", allow_abbrev=False)
    b.add_argument("--state-dir")
    sp.add_parser("store-writer-url", allow_abbrev=False)
    a = ap.parse_args(argv)
    return {"run": cmd_run, "check": cmd_check, "rebase-size": cmd_rebase_size,
            "store-writer-url": cmd_store_writer_url}[a.cmd](a)


if __name__ == "__main__":
    raise SystemExit(main())
