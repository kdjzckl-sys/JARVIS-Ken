"""Regate 9: rebuild the regate-8 pin (3efa8c02) base and compute the live digest from file bytes.
Read-only on the repo. Usage: py -3 -I mbase9.py <repo> <outdir>

Digest algorithm (run.py manifest()): sha256(json.dumps({rel: sha256(bytes)}, sort_keys=True)).
Base search: per pinned file, candidate byte-variants = the 59f29c63 MANIFEST hash (written 11-21
~00:05, commit 9258f9e5) plus every `git show` (LF) and `git cat-file --filters` (smudged) blob
from commits in the window [9258f9e5 .. 2026-11-21 12:18 ET], plus the live bytes. Every
combination is digested; exactly one must give 3efa8c02....
"""
import hashlib, itertools, json, re, subprocess, sys
from pathlib import Path

repo, out = Path(sys.argv[1]), Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
RG8 = "3efa8c02e507ef15ab23c236979cc9997c4a9587f014c9aae0d11903a38a60ae"
RG7 = "59f29c63bd98fb41da21ea70c3e14703aa9376bdd22cffb91db95041f5cfaad8"


def git(*a, text=False):
    return subprocess.run(["git", "-C", str(repo), *a], capture_output=True, text=text).stdout


def dig(files):
    return hashlib.sha256(json.dumps(files, sort_keys=True).encode()).hexdigest()


man = json.loads(git("show", "9258f9e5:os/forge/st-autosend/MANIFEST.json", text=True))
assert man["digest"] == RG7 and dig(man["files"]) == RG7
cur_man = json.loads((repo / "os/forge/st-autosend/MANIFEST.json").read_text(encoding="utf-8"))
print("MANIFEST.json on disk:", cur_man["digest"][:16], "(= rg7)" if cur_man["digest"] == RG7 else "(NOT rg7)")

# PINNED as run.py writes it: parse the list literal and map HERE/REPO/VENV_PIN to repo-relative paths.
src = (repo / "os/forge/st-autosend/run.py").read_text(encoding="utf-8")
m = re.search(r"^PINNED = \[\n(.*?)\n\]", src, re.S | re.M)
block = m.group(1)
rels = []
for item in re.split(r",\s*(?=HERE|REPO|VENV_PIN)", block.replace("\n", " ")):
    item = item.strip().rstrip(",").strip()
    if not item:
        continue
    if item == "VENV_PIN":
        rels.append("os/forge/st-autosend/venv-pin.json"); continue
    parts = re.findall(r'"([^"]+)"', item)
    if item.startswith("HERE"):
        rels.append("os/forge/st-autosend/" + "/".join(parts))
    elif item.startswith("REPO"):
        rels.append("/".join(parts))
print("PINNED parsed:", len(rels), "files; same set as rg7 MANIFEST:", sorted(rels) == sorted(man["files"]))
assert sorted(rels) == sorted(man["files"]), sorted(set(rels) ^ set(man["files"]))

live = {r: hashlib.sha256((repo / r).read_bytes()).hexdigest() if (repo / r).exists() else "MISSING" for r in rels}
LIVE = dig(live)
print("LIVE DIGEST:", LIVE)

cands, blobs = {}, {}
for r in rels:
    c = {man["files"][r]}
    window = git("log", "--format=%H", "9258f9e5^..HEAD", "--until=2026-11-21 12:18:00 -0500", "--", r, text=True).split()
    for rev in window:
        for args in (["show", f"{rev}:{r}"], ["cat-file", "--filters", f"{rev}:{r}"]):
            b = git(*args)
            if b:
                h = hashlib.sha256(b).hexdigest()
                c.add(h); blobs.setdefault((r, h), (rev, args[0], b))
    c.add(live[r])
    cands[r] = sorted(c)
n = 1
for r in rels:
    n *= len(cands[r])
print("combinations:", n)
hits = []
keys = sorted(rels)
for combo in itertools.product(*(cands[k] for k in keys)):
    f = dict(zip(keys, combo))
    if dig(f) == RG8:
        hits.append(f)
print("rg8 hits:", len(hits))
if len(hits) != 1:
    sys.exit(1)
base = hits[0]
(out / "rg8-files.json").write_text(json.dumps({"digest": RG8, "files": base}, indent=1, sort_keys=True))
(out / "live-files.json").write_text(json.dumps({"digest": LIVE, "files": live}, indent=1, sort_keys=True))
for r in keys:
    h8 = base[r]
    tag8 = "=rg7" if h8 == man["files"][r] else "moved-in-rg8"
    if h8 != live[r]:
        src8 = blobs.get((r, h8))
        if src8:
            (out / (r.replace("/", "__") + ".rg8")).write_bytes(src8[2])
            where = f"{src8[0][:10]} {src8[1]}"
        else:
            where = "NOT IN WINDOW BLOBS"
        print(f"MOVED since rg8: {r}  rg8 {h8[:16]} ({tag8}; base blob {where}) -> live {live[r][:16]}")
    else:
        print(f"same as rg8: {r} {h8[:12]} ({tag8})")
