"""studio_lib - shared helpers for the Reel Studio (os/forge/reel-studio). Class C: no model,
no network, no key.

Every stage imports this. It owns the paths, the config, atomic writes, the read-only imports
of the three existing reel audits (bin/reels/*, PRISM-owned: imported with bytecode OFF so
nothing is ever written into that folder), keyword extraction (the SAME function the cockpit
and log-post.ps1 mirror), and figure extraction for the sourcing gate.
"""
import datetime
import hashlib
import importlib.util
import json
import os
import re
import sys
import tempfile

sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
CONFIG_PATH = os.path.join(HERE, "studio.json")
QUEUE = os.path.join(HERE, "queue")          # studio's own queue: queue/<id>/{spec,provenance,meta,reel.mp4,gates}.json
WORK = os.path.join(HERE, "work")            # runner deliverables: work/<brand>/{order.md,spec.json,provenance.json}
OUTBOX = os.path.join(HERE, "outbox")        # publish packets: outbox/<id>/ + outbox/index.html
STATE = os.path.join(HERE, "state")          # evidence.json, keywords.json, events.jsonl
REELS_QUEUE = os.path.join(ROOT, "areas", "reels", "queue")   # the cockpit queue (read-only to forge)
BIN_REELS = os.path.join(ROOT, "bin", "reels")                # PRISM's audits (read-only to forge)
TODAY = datetime.date.today()

ID_RE = re.compile(r"^[a-z0-9][a-z0-9-]{2,90}$")


def P(*parts):
    return os.path.join(ROOT, *parts)


def rel(p):
    return os.path.relpath(os.path.abspath(p), ROOT).replace("\\", "/")


def absp(p):
    return p if os.path.isabs(p) else os.path.join(ROOT, p.replace("/", os.sep))


def config():
    with open(CONFIG_PATH, encoding="utf-8-sig") as f:
        return json.load(f)


def read_json(path, default=None):
    if not os.path.exists(path):
        return default
    try:
        with open(path, encoding="utf-8-sig") as f:
            return json.load(f)
    except (ValueError, OSError):
        return default


def read_jsonl(path):
    rows = []
    if not os.path.exists(path):
        return rows
    with open(path, encoding="utf-8-sig") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                rows.append(json.loads(line))
            except ValueError:
                pass
    return rows


def write_text(path, text, bom=False):
    """Atomic, LF, BOM-less by default. temp file in the same folder, then os.replace.
    bom=True for any file a PowerShell 5.1 script reads with Get-Content: PS 5.1 decodes a
    BOM-less file as ANSI, and the judge saw the caption's em-dash as mojibake (2026-10-13)."""
    d = os.path.dirname(os.path.abspath(path))
    os.makedirs(d, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=".tmp-", dir=d)
    try:
        with os.fdopen(fd, "w", encoding="utf-8-sig" if bom else "utf-8", newline="\n") as f:
            f.write(text)
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)


def write_json(path, obj):
    write_text(path, json.dumps(obj, indent=2, ensure_ascii=False) + "\n")


def append_event(kind, **fields):
    """One line per stage event. The studio's own run log, never a ledger."""
    os.makedirs(STATE, exist_ok=True)
    row = {"ts": datetime.datetime.now().isoformat(timespec="seconds"), "event": kind}
    row.update(fields)
    with open(os.path.join(STATE, "events.jsonl"), "a", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(row, ensure_ascii=True) + "\n")


def safe_id(rid):
    return rid if isinstance(rid, str) and ID_RE.match(rid) else None


def reel_dir(rid):
    rid = safe_id(rid)
    if not rid:
        raise ValueError("bad reel id")
    d = os.path.abspath(os.path.join(QUEUE, rid))
    if not d.startswith(os.path.abspath(QUEUE) + os.sep):
        raise ValueError("reel id escapes the queue")
    return d


def reel_id(spec):
    """Same id shape enqueue.mjs coins (brand-slug-hash6), so a studio reel and a cockpit
    reel are named the same way."""
    words = re.sub(r"[^a-z0-9]+", "-", (spec.get("hook") or "").lower()).strip("-").split("-")
    slug = "-".join(w for w in words if w)[:60]
    slug = "-".join(slug.split("-")[:6]) or "reel"
    h = hashlib.sha256(json.dumps(spec, sort_keys=True).encode("utf-8")).hexdigest()[:6]
    return "%s-%s-%s" % (spec.get("brand"), slug, h)


# --------------------------------------------------------------- read-only audit imports
_MODS = {}


def audit_module(name):
    """Import bin/reels/<name>.py read-only. bytecode is off for the whole process, so the
    walled bin/reels/ folder is never written. A copy would drift the first time PRISM edits
    an audit, which is exactly how an audit stricter than its renderer gets born."""
    if name in _MODS:
        return _MODS[name]
    if BIN_REELS not in sys.path:
        sys.path.insert(0, BIN_REELS)
    path = os.path.join(BIN_REELS, name + ".py")
    spec = importlib.util.spec_from_file_location("studio_ro_" + name.replace("-", "_"), path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    _MODS[name] = mod
    return mod


def extract_keyword(caption, outro=""):
    """bin/reels/audit.py extract_keyword: caption first, then outro, `//word` then
    reply/comment/dm "word". Mirrors performance.ts and log-post.ps1."""
    return audit_module("audit").extract_keyword(caption or "", outro or "")


# --------------------------------------------------------------- spec text helpers
def spec_scenes(spec):
    """Every on-screen text field, labelled. Attributions (stat.source, quote.attribution)
    are listed separately: they are where a source is SHOWN, not claims."""
    out = [("hook", spec.get("hook") or "")]
    for i, c in enumerate(spec.get("cards") or []):
        if isinstance(c, dict):
            out.append(("card%d" % (i + 1), c.get("text") or ""))
            if c.get("sub"):
                out.append(("card%d.sub" % (i + 1), c["sub"]))
    st = spec.get("stat") or {}
    if isinstance(st, dict) and st:
        out.append(("stat.value", str(st.get("value") or "")))
        out.append(("stat.label", str(st.get("label") or "")))
    q = spec.get("quote") or {}
    if isinstance(q, dict) and q:
        out.append(("quote", q.get("text") or ""))
    out.append(("outro", spec.get("outro") or ""))
    if spec.get("kicker"):
        out.append(("kicker", spec["kicker"]))
    if spec.get("firstComment"):
        # Studio packets only: the pinned first comment is published copy, so it is gated
        # exactly like a scene (figures, labels). It never reaches the renderer.
        out.append(("first_comment", spec["firstComment"]))
    return out


def caption_body(spec):
    """Caption without hashtags and without the //keyword token."""
    cap = spec.get("caption") or ""
    cap = re.sub(r"#[A-Za-z0-9_]+", " ", cap)
    cap = re.sub(r"(?:^|[^:\w/])//[A-Za-z0-9][A-Za-z0-9_-]*", " ", cap)
    return cap


def attributions(spec):
    st = spec.get("stat") or {}
    q = spec.get("quote") or {}
    return " ".join(x for x in [str(st.get("source") or "") if isinstance(st, dict) else "",
                                str(q.get("attribution") or "") if isinstance(q, dict) else ""] if x)


NUM_WORDS = {"two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9,
             "ten": 10, "eleven": 11, "twelve": 12, "fifteen": 15, "twenty": 20, "thirty": 30,
             "forty": 40, "fifty": 50, "sixty": 60, "hundred": 100, "thousand": 1000,
             "million": 1000000, "billion": 1000000000, "dozen": 12, "half": 0.5}
DIGIT_RE = re.compile(r"[\$€£]?\d[\d,]*(?:\.\d+)?")
EXEMPT_RE = re.compile(
    r"\b(?:19|20)\d\d\b"                 # a year
    r"|\bQ[1-4]\b"                       # a quarter
    r"|\b\d{1,2}:\d{2}\s*(?:am|pm)?\b"   # a clock time
    r"|\b\d+(?:st|nd|rd|th)\b",          # an ordinal
    re.I)


def norm_figure(tok):
    return re.sub(r"[^\d.]", "", tok).rstrip(".")


def figures(text, number_words=None):
    """Figures a viewer could read as a claim. Years, quarters, clock times and ordinals are
    exempt (they date a source; they are not the claim). Returns [(token, normalized)]."""
    text = text or ""
    masked = EXEMPT_RE.sub(lambda m: " " * len(m.group(0)), text)
    out = []
    for m in DIGIT_RE.finditer(masked):
        n = norm_figure(m.group(0))
        if n:
            out.append((m.group(0).strip(), n))
    words = number_words if number_words is not None else list(NUM_WORDS)
    for w in words:
        for m in re.finditer(r"\b%s\b" % re.escape(w), masked, re.I):
            out.append((m.group(0), str(NUM_WORDS.get(w.lower(), w.lower()))))
    return out


def norm_text_for_figures(text):
    """A source file normalized so '$10,936' and '10936' meet: digit-grouping commas and
    currency signs removed."""
    t = re.sub(r"(?<=\d),(?=\d{3}\b)", "", text or "")
    return t.replace("$", "")


def ledger_active(path):
    """Active lesson lines of a bin/loops/lessons ledger (between '## Lessons' and
    '## Retired'). Read-only: curate.ps1 is the only writer."""
    p = absp(path)
    if not os.path.exists(p):
        return []
    lines, on = [], False
    with open(p, encoding="utf-8-sig") as f:
        for ln in f:
            s = ln.rstrip("\n")
            if s.startswith("## Lessons"):
                on = True
                continue
            if s.startswith("## Retired"):
                break
            if on and s.startswith("- [les-"):
                lines.append(s)
    return lines


def first_existing(paths):
    for p in paths:
        if os.path.exists(absp(p)):
            return p
    return None


def disk_free_gb(path=ROOT):
    import shutil
    return round(shutil.disk_usage(path).free / (1024 ** 3), 2)
