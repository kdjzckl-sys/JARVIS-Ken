"""One command: collect new posts incrementally -> extract (download, measure, contact sheet, delete) -> analyze.

    python os/altego/showcase-lab/run.py              # everything
    python os/altego/showcase-lab/run.py --no-collect # re-extract + re-analyze only (offline except downloads)
    python os/altego/showcase-lab/run.py --analyze    # analysis only (Class C, no network)

Labels are the one manual step: new videos land unlabeled, are measured, and are listed at the end. Look at
keyframes/<id>.jpg (python info.py --unlabeled prints the facts next to each), add one line per video with
label.py, then run --analyze. Unlabeled rows are kept in features.jsonl but excluded from the labeled tables.
Never posts, logs in, follows or DMs. Public metadata and public video only. Stays on this box (no model calls).
"""
import os, sys, subprocess
S = os.path.dirname(os.path.abspath(__file__))
PY = [sys.executable, "-I"]

def step(*a):
    print("==>", " ".join(a), flush=True)
    r = subprocess.run(PY + [os.path.join(S, a[0])] + list(a[1:]), cwd=S)
    if r.returncode: sys.exit(f"{a[0]} failed (rc={r.returncode})")

if __name__ == "__main__":
    if "--analyze" not in sys.argv:
        if "--no-collect" not in sys.argv: step("collect.py")
        step("extract.py")
    step("analyze.py")
    step("info.py", "--unlabeled")
