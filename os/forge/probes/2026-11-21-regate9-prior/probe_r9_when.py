"""ultron regate 9: WHEN is each not-found name attempted, and by whom? (tv8, scratch, read-only on the repo)
    <tv8 python> -I -B probe_r9_when.py <repo>
Phases: (1) run.py's own top-level stdlib imports, before its preamble; (2) the repo imports (policy, transport,
ledger); (3) writethrough; (4) the exact-path websockets load; (5) websockets.asyncio.client (Session.start)."""
import sys, traceback
from pathlib import Path

WATCH = {"fcntl", "org", "python_socks"}
phase = ["0 interpreter startup"]
hits = []


class Log:
    def find_spec(self, name, path=None, target=None):
        if name.split(".")[0] in WATCH:
            st = [f for f in traceback.extract_stack()[:-1] if "importlib" not in f.filename]
            who = f"{Path(st[-1].filename).name}:{st[-1].lineno}" if st else "?"
            hits.append((phase[0], name, who))
        return None


sys.meta_path.insert(0, Log())
repo = Path(sys.argv[1]).resolve()
HERE = repo / "os" / "forge" / "st-autosend"
phase[0] = "1 run.py stdlib header (argparse..uuid)"
import argparse, asyncio, datetime, hashlib, json, os, re, shutil, subprocess, tempfile, threading, uuid  # noqa
from importlib.machinery import PathFinder  # noqa
phase[0] = "2 repo imports (policy/transport/ledger)"
sys.path.insert(0, str(HERE))
import run as R  # noqa: E402
import transport as T  # noqa: E402
phase[0] = "3 writethrough"
import writethrough  # noqa: F401,E402
phase[0] = "4 exact-path websockets load"
T._load_websockets_from(T._pinned_websockets_init(pin=R.venv_pin_build()))
phase[0] = "5 websockets.asyncio.client (Session.start)"
import websockets.asyncio.client  # noqa: F401,E402
for h in hits:
    print(f"phase {h[0]:46s} {h[1]:24s} from {h[2]}")
