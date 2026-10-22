#!/usr/bin/env python3
"""Local preview state from FAKE sources only. Never reads a real store.

    cd os/forge/cockpit-vercel/web
    npm run preview            # = this script, then `next dev -p 3061`

Writes (all gitignored, under web/):
  .preview-state/src/        the fake source tree (tests/fake_sources.py)
  .preview-state/sink/       snapshot.json + heartbeat.json from the REAL exporter
  .env.development.local     COCKPIT_SOURCE=file:..., a random dev session secret,
                             a placeholder-shaped passkey that cannot sign in,
                             RP localhost. Dev only: `next build` never loads it.

--sweep-out DIR additionally writes a copy whose seq and one cost carry web
canaries (987654321, 31337.77) for tests/anon_sweep.mts.
"""
from __future__ import annotations

import argparse
import base64
import datetime as dt
import json
import secrets
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PKG = HERE.parent
WEB = PKG / "web"
sys.path.insert(0, str(PKG))
sys.path.insert(0, str(HERE))

import fake_sources  # noqa: E402
from exporter import export_snapshot as X  # noqa: E402
from exporter import validate  # noqa: E402

SWEEP_SEQ = 987654321
SWEEP_COST = 31337.77


def b64u(n: int) -> str:
    return base64.urlsafe_b64encode(secrets.token_bytes(n)).decode().rstrip("=")


def env_file(port: int) -> dict:
    return {
        "COCKPIT_SOURCE": "file:.preview-state/sink",
        "COCKPIT_SESSION_SECRET": b64u(48),
        "COCKPIT_PASSKEY": json.dumps({"id": b64u(32), "publicKey": b64u(77), "counter": 0, "transports": ["internal"]},
                                      separators=(",", ":")),
        "COCKPIT_RP_ID": "localhost",
        "COCKPIT_ORIGIN": f"http://localhost:{port}",
    }


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=3061)
    ap.add_argument("--sweep-out")
    a = ap.parse_args(argv)

    root = WEB / ".preview-state"
    shutil.rmtree(root, ignore_errors=True)
    now = dt.datetime.now(dt.timezone.utc).replace(microsecond=0)
    paths = fake_sources.build(root / "src", now)
    rc = X.main(["run", "--mode", "snapshot", "--repo", str(paths["repo"]), "--cc-state", str(paths["cc_state"]),
                 "--calendar-dir", str(paths["calendar_dir"]), "--fomc", str(paths["fomc"]),
                 "--sink", f"file:{root / 'sink'}", "--state-dir", str(root / "exporter-state"),
                 "--escalate-to", str(root / "bus.jsonl")])
    if rc != 0:
        print("exporter refused the fake snapshot; see .preview-state/exporter-state/run.log", file=sys.stderr)
        return rc

    env = env_file(a.port)
    (WEB / ".env.development.local").write_text("".join(f"{k}={v}\n" for k, v in env.items()), encoding="utf-8")

    if a.sweep_out:
        out = Path(a.sweep_out)
        out.mkdir(parents=True, exist_ok=True)
        snap = json.loads((root / "sink" / "snapshot.json").read_text(encoding="utf-8"))
        hb = json.loads((root / "sink" / "heartbeat.json").read_text(encoding="utf-8"))
        snap["seq"] = hb["seq"] = SWEEP_SEQ
        for o in snap["sections"]["fleet"]["data"]["by_os"]:
            if o["os"] == "torque":
                o["cost_usd"] = SWEEP_COST
        assert validate.snapshot_errors(snap) == [] and validate.heartbeat_errors(hb) == []
        (out / "snapshot.json").write_bytes(X.canonical(snap))
        (out / "heartbeat.json").write_bytes(X.canonical(hb))
        (out / "env.json").write_text(json.dumps({**env, "COCKPIT_SOURCE": f"file:{out}"}), encoding="utf-8")
    print(json.dumps({"preview_state": str(root / "sink"), "env_file": str(WEB / ".env.development.local"),
                      "sweep": a.sweep_out}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
