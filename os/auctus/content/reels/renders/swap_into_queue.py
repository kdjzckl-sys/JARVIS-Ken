"""Move TORQUE's FLUX re-renders of the 12 shortlisted Auctus reels into the review queue.

TORQUE rendered these on 2026-10-09 into os/auctus/content/reels/renders/<id>/reel.mp4
because areas/reels/ is PRISM's (altego) and outside TORQUE's write walls. This script
is what PRISM, JARVIS or Kenneth runs to finish the job:

    python os/auctus/content/reels/renders/swap_into_queue.py           # dry run, changes nothing
    python os/auctus/content/reels/renders/swap_into_queue.py --apply   # do it

For each id, --apply:
  1. keeps the old render: queue/<id>/reel.mp4 -> queue/<id>/reel.pollinations.mp4
     (never overwrites an existing reel.pollinations.mp4, so a second run is safe)
  2. copies the FLUX render over queue/<id>/reel.mp4
  3. checks the copy is byte-identical and that its frame count is still the expected one.
It does not touch spec.json or status.json, and it posts nothing.
"""
import hashlib
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[4]  # renders -> reels -> content -> auctus -> os -> repo root
QUEUE = REPO / "areas" / "reels" / "queue"

# id -> video frame count measured by ffprobe on the FLUX render (= schema.ts durationInFramesFor)
EXPECTED = {
    "auctus-your-signing-closed-billing-didn-t-0193ef": 434,
    "auctus-your-exchange-closed-the-fee-release-9d12fb": 448,
    "auctus-your-radon-test-cleared-the-invoice-acd899": 427,
    "auctus-your-survey-wrapped-billing-is-still-d83857": 441,
    "auctus-your-tenant-moved-out-the-damage-5e59df": 441,
    "auctus-your-shoot-wrapped-the-invoice-never-f76ea8": 434,
    "auctus-your-tech-closed-the-call-billing-0c04f1": 456,
    "auctus-your-tech-winterized-the-system-billing-865246": 441,
    "auctus-your-route-ran-the-invoice-sat-69db06": 474,
    "auctus-your-tech-rekeyed-the-suite-billing-e30199": 434,
    "auctus-your-setup-passed-billing-waited-on-ec36c8": 456,
    "auctus-your-server-confirmed-the-serve-billing-4eba36": 434,
}


def frames(p: Path):
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=nb_frames",
         "-of", "default=nw=1:nk=1", str(p)],
        capture_output=True, text=True,
    )
    try:
        return int(r.stdout.strip().splitlines()[0])
    except (ValueError, IndexError):
        return None


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def ignored(p: Path) -> bool:
    return subprocess.run(["git", "-C", str(REPO), "check-ignore", "-q", str(p)]).returncode == 0


def main() -> int:
    apply = "--apply" in sys.argv
    bad = 0
    # areas/reels/.gitignore covers reel.mp4 only. Without this line the auto-commit
    # Stop hook would commit twelve ~2 MB binaries into git history for good.
    probe = QUEUE / next(iter(EXPECTED)) / "reel.pollinations.mp4"
    if not ignored(probe):
        print("areas/reels/.gitignore does not ignore reel.pollinations.mp4. Add the line")
        print("  reel.pollinations.mp4")
        print("to areas/reels/.gitignore first (PRISM's file), or the auto-commit hook commits the old binaries.")
        if apply:
            return 2
    for rid, exp in EXPECTED.items():
        new = HERE / rid / "reel.mp4"
        qdir = QUEUE / rid
        cur = qdir / "reel.mp4"
        keep = qdir / "reel.pollinations.mp4"
        if not new.exists() or frames(new) != exp:
            print(f"SKIP {rid}: FLUX render missing or wrong length (want {exp} frames)")
            bad += 1
            continue
        if not qdir.is_dir():
            print(f"SKIP {rid}: no queue folder")
            bad += 1
            continue
        if cur.exists() and sha(cur) == sha(new):
            print(f"done {rid}: queue already holds the FLUX render")
            continue
        plan = []
        if cur.exists() and not keep.exists():
            plan.append("keep old as reel.pollinations.mp4")
        plan.append("copy FLUX render to reel.mp4")
        print(("APPLY " if apply else "would ") + f"{rid}: " + "; ".join(plan))
        if not apply:
            continue
        if cur.exists() and not keep.exists():
            shutil.copy2(cur, keep)
        shutil.copy2(new, cur)
        if sha(cur) != sha(new) or frames(cur) != exp:
            print(f"  FAILED verify on {rid}")
            bad += 1
    if not apply:
        print("dry run: nothing changed. Re-run with --apply.")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
