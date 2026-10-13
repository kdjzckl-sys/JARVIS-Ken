"""fast-export stream filter: drop oversized paths from unpushed history.

stdin: `git fast-export --no-data --reference-excluded-parents` of SRC_REF
stdout: the same stream with
  - every M line for a dropped path turned into a D (the path ends up untracked)
  - `commit SRC_REF` / `reset SRC_REF` renamed to DST_REF
Commit-message `data N` blocks are copied byte for byte, never parsed.
stderr: counts of dropped lines.
"""
import re
import sys

SRC_REF, DST_REF = sys.argv[1].encode(), sys.argv[2].encode()
PM = re.compile(rb"^JARVIS/wiki/raw/agents/bmw/_pm/[^/]+\.json$")


def dropped(path: bytes) -> bool:
    if path.startswith(b'"') and path.endswith(b'"'):
        path = path[1:-1]  # C-quoted path; our targets contain no escapes
    return path.startswith((b".remotion/", b".cache/")) or bool(PM.match(path))


inp, out = sys.stdin.buffer, sys.stdout.buffer
n_drop = n_commit = 0
while True:
    line = inp.readline()
    if not line:
        break
    if line.startswith(b"data "):
        out.write(line)
        size = int(line[5:].strip())
        out.write(inp.read(size))
        continue
    if line.startswith((b"commit ", b"reset ")):
        verb, ref = line.rstrip(b"\n").split(b" ", 1)
        if ref == SRC_REF:
            line = verb + b" " + DST_REF + b"\n"
        if verb == b"commit":
            n_commit += 1
    elif line.startswith(b"M "):
        parts = line.rstrip(b"\n").split(b" ", 3)
        if len(parts) == 4 and dropped(parts[3]):
            # Delete rather than skip: contacts.json exists on origin as a 0-byte file,
            # and skipping the M would leave that stub tracked (then `git add -A`
            # re-commits the 150 MB copy). D of an absent path is a no-op in fast-import.
            n_drop += 1
            line = b"D " + parts[3] + b"\n"
    elif line.startswith(b"D "):
        if dropped(line[2:].rstrip(b"\n")):
            n_drop += 1
            continue
    out.write(line)
out.flush()
sys.stderr.write(f"filter: {n_commit} commits, {n_drop} file-change lines dropped\n")
