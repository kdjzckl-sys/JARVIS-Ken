"""Append-only, hash-chained paper ledger (paper/ledger.jsonl).

Line format: canonical JSON (sorted keys, no spaces, ASCII) of a record that carries
  prev_sha256  sha256 of the previous raw line (64 zeros for the genesis line)
  sha256       sha256 of the canonical JSON of the record WITHOUT its own sha256 field
The first line ever written is a genesis record holding the sha256 of PREREGISTRATION.md.
A later pre-registration (PREREGISTRATION-v2.md) joins the chain as ONE `prereg` record carrying
its sha256, appended before any line that references it; nothing earlier changes.
Hashes are taken over the line text with any CR/LF stripped, so a CRLF checkout does not
break verification.
"""
import datetime as dt
import hashlib
import json
import os

GENESIS_PREV = "0" * 64


def sha256_text(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def canonical(rec):
    return json.dumps(rec, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def utc_now_iso():
    return dt.datetime.utcnow().replace(microsecond=0).strftime("%Y-%m-%dT%H:%M:%SZ")


def read_lines(path):
    if not os.path.exists(path):
        return []
    with open(path, "r", encoding="utf-8", newline="") as f:
        text = f.read()
    return [ln.rstrip("\r") for ln in text.split("\n") if ln.strip("\r") != ""]


def read_records(path):
    return [json.loads(ln) for ln in read_lines(path)]


def seal(rec, prev_line):
    rec = dict(rec)
    rec.pop("sha256", None)
    rec["prev_sha256"] = sha256_text(prev_line) if prev_line is not None else GENESIS_PREV
    rec["sha256"] = sha256_text(canonical(rec))
    return canonical(rec)


def append(path, rec):
    """Append one sealed record. Refuses to extend a broken chain."""
    ok, problems = verify_chain(path)
    if not ok:
        raise RuntimeError("ledger chain broken, refusing to append: %s" % problems[:3])
    lines = read_lines(path)
    line = seal(rec, lines[-1] if lines else None)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "a", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
        f.flush()
        os.fsync(f.fileno())
    return json.loads(line)


def ensure_genesis(path, prereg_path):
    if read_lines(path):
        return None
    rec = {"type": "genesis", "created_at_utc": utc_now_iso(),
           "prereg_file": os.path.basename(prereg_path),
           "prereg_sha256": sha256_file(prereg_path),
           "note": "Forward paper record for strategy book v1. Append-only; verify with run.py verify."}
    return append(path, rec)


def ensure_prereg(path, prereg_path, extra=None):
    """Append ONE `prereg` record for an additional pre-registration file. Idempotent per file name.

    The record goes after the genesis line and must precede every line that references its hash
    (verify_chain enforces that). Returns the sealed record, or None if one already exists.
    """
    name = os.path.basename(prereg_path)
    recs = read_records(path)
    if not recs:
        raise RuntimeError("ledger has no genesis record; a prereg record cannot open the chain")
    if recs[0].get("prereg_file") == name or any(
            r.get("type") == "prereg" and r.get("prereg_file") == name for r in recs):
        return None
    rec = {"type": "prereg", "created_at_utc": utc_now_iso(), "prereg_file": name,
           "prereg_sha256": sha256_file(prereg_path)}
    rec.update(extra or {})
    return append(path, rec)


def _prereg_refs(rec):
    """Fields of a non-registration record that name a pre-registration hash."""
    return [(k, v) for k, v in rec.items() if k.startswith("prereg") and k.endswith("sha256")]


def verify_chain(path):
    """(ok, problems). Checks every self-hash and every back-link, plus the registration order:
    one genesis line first, at most one `prereg` record per file, and no line that references a
    pre-registration hash before the genesis/prereg record that registers it."""
    lines = read_lines(path)
    problems = []
    prev = None
    registered, files = set(), set()
    for k, ln in enumerate(lines, start=1):
        try:
            rec = json.loads(ln)
        except ValueError:
            problems.append("line %d: not JSON" % k)
            prev = ln
            continue
        want_prev = sha256_text(prev) if prev is not None else GENESIS_PREV
        if rec.get("prev_sha256") != want_prev:
            problems.append("line %d: prev_sha256 does not match line %d" % (k, k - 1))
        body = dict(rec)
        own = body.pop("sha256", None)
        if own != sha256_text(canonical(body)):
            problems.append("line %d: sha256 does not match its content" % k)
        typ = rec.get("type")
        if k == 1 and typ != "genesis":
            problems.append("line 1: first record is not the genesis record")
        if k > 1 and typ == "genesis":
            problems.append("line %d: second genesis record" % k)
        if typ in ("genesis", "prereg"):
            f = rec.get("prereg_file")
            if typ == "prereg" and f in files:
                problems.append("line %d: second registration of %s" % (k, f))
            files.add(f)
            registered.add(rec.get("prereg_sha256"))
        else:
            for fld, val in _prereg_refs(rec):
                if val not in registered:
                    problems.append("line %d: %s %s is referenced before any genesis/prereg record "
                                    "registers it" % (k, fld, str(val)[:16]))
        prev = ln
    return (not problems), problems


def verify(path, prereg_path):
    """Full check: chain + every registered pre-registration hash. Returns (code, messages).

    code 0 = intact, 1 = chain broken, 2 = chain intact but a pre-registration file changed (or
    went missing) since its genesis/prereg record (the rules moved after the clock started).
    Files named by `prereg` records are resolved next to `prereg_path`.
    """
    ok, problems = verify_chain(path)
    lines = read_lines(path)
    if not lines:
        return 1, ["ledger is empty or missing: %s" % path]
    if not ok:
        return 1, problems
    gen = json.loads(lines[0])
    cur = sha256_file(prereg_path)
    if gen.get("prereg_sha256") != cur:
        return 2, ["chain intact (%d lines) but PREREGISTRATION.md sha256 %s != genesis %s"
                   % (len(lines), cur, gen.get("prereg_sha256"))]
    msgs = ["chain intact: %d lines, genesis prereg sha256 matches" % len(lines)]
    base = os.path.dirname(os.path.abspath(prereg_path))
    for k, ln in enumerate(lines, start=1):
        rec = json.loads(ln)
        if rec.get("type") != "prereg":
            continue
        name = os.path.basename(rec.get("prereg_file") or "")
        p = os.path.join(base, name)
        if not name or not os.path.isfile(p):
            return 2, ["chain intact (%d lines) but %s, registered on line %d, is missing"
                       % (len(lines), name or "(no file name)", k)]
        h = sha256_file(p)
        if h != rec.get("prereg_sha256"):
            return 2, ["chain intact (%d lines) but %s sha256 %s != its prereg record on line %d (%s)"
                       % (len(lines), name, h, k, rec.get("prereg_sha256"))]
        msgs.append("prereg record line %d: %s sha256 matches (%s)" % (k, name, h[:16]))
    return 0, msgs
