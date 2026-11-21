"""Outside-vendor reader seat: send each playbook deck to the Gemma/Gemini lane through the revolver (never direct).

Kenneth 2026-11-21: "Use gemma and other google gemini models". Waits on os/auctus/routed/2026-11-21-gemma-gemini-lane.md
(the pool ratified by Kenneth, a route that reaches google/gemma-4-31b-it). Class B: the decks are public marketing copy
with no lead, firm or person names; per-lead copies are never sent. Exit 2 (guard blocked) or 3/4 (pool cold or down)
stops the run, and nothing is retried around a block. Every answer is an unverified draft.

  py -3 -I os/auctus/playbook/council/gemma_seat.py --route rev-review [--only real-estate]
"""
import argparse
import datetime as dt
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
DECKS = HERE.parent / "decks"
RUBRIC = (HERE / "RUBRIC.md").read_text(encoding="utf-8")


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--route", required=True)
    ap.add_argument("--only")
    a = ap.parse_args()
    out = HERE / dt.date.today().isoformat() / "gemma"
    out.mkdir(parents=True, exist_ok=True)
    for p in sorted(DECKS.glob("*.md")):
        if a.only and p.stem != a.only:
            continue
        deck = p.read_text(encoding="utf-8")
        aud = (re.search(r"(?m)^audience:\s*(.+)$", deck) or [None, "the owner of a firm in this industry"])[1]
        prompt = (f"You are {aud}. Grade this slide deck as that reader, honestly.\n\n{RUBRIC}\n\n"
                  "Reply with the JSON object only, no file.\n\n--- DECK ---\n" + deck)
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as f:
            f.write(prompt)
        r = subprocess.run(["node", str(REPO / "bin/revolver/cli.mjs"), "fire", "--route", a.route,
                            "--workload", "torque:playbook-review", "--class", "B", "--file", f.name],
                           capture_output=True, text=True, encoding="utf-8", timeout=300)
        if r.returncode:
            print(f"{p.stem}: pool exit {r.returncode}: {(r.stdout + r.stderr).strip()[:200]}")
            return r.returncode
        (out / f"{p.stem}.json").write_text(r.stdout, encoding="utf-8")
        print(f"{p.stem}: -> {out / (p.stem + '.json')} (unverified draft)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
