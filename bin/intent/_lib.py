"""Shared plumbing for the intent layer. Deterministic, no LLM, no keys.

Every collector writes through append_signals(); every consumer reads through
load_signals(). Nothing else touches the store. That is the whole contract.

The store is APPEND-ONLY jsonl (areas/auctus/intent/signals.jsonl). A signal is
an observation with a date -- it is never updated, never deleted, only decayed at
scoring time. This is deliberate: a decaying view over an immutable log can be
recomputed from scratch after a weight change, and a mutable "current intent"
column cannot. The learning layer in reweight.py depends on that replayability.
"""
import hashlib
import json
import os
import re
import sys
from datetime import date, datetime, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))

DEALS      = os.path.join(REPO, "areas", "auctus", "lambo", "deals.json")
STORE      = os.path.join(REPO, "areas", "auctus", "intent", "signals.jsonl")
SCORES     = os.path.join(REPO, "areas", "auctus", "intent", "scores.json")
TAXONOMY   = os.path.join(HERE, "signals.json")
PROPOSED   = os.path.join(HERE, "signals.proposed.json")
PERF       = os.path.join(REPO, "areas", "learning", "intent", "performance.jsonl")
CACHE_DIR  = os.path.join(REPO, "runtime", "intent", "cache")

TODAY = date.today().isoformat()

# Windows consoles default to cp1252. Every collector prints evidence text it
# pulled off the open web, which routinely contains a smart quote, an em dash, or
# a stray BOM -- and an unencodable character raises mid-sweep, taking down a
# 15-minute run over a print statement. Fail loud on real errors, never on glyphs.
for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass


# --- io --------------------------------------------------------------------

def write_json_atomic(path, data):
    """temp + os.replace. Never a torn read, never a BOM.

    The BOM matters: a UTF-8 BOM in deals.json makes the UI's readDeals throw,
    which empties the store (memory: project_deals_bom_verified_wipe). Every
    writer in this layer goes through here so that failure mode is unreachable.
    """
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = f"{path}.tmp-{os.getpid()}"
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")
    os.replace(tmp, path)


def read_json(path, default=None):
    if not os.path.exists(path):
        return default
    with open(path, "r", encoding="utf-8-sig") as f:
        txt = f.read().strip()
    if not txt:
        return default
    return json.loads(txt)


def read_jsonl(path):
    if not os.path.exists(path):
        return []
    out = []
    with open(path, "r", encoding="utf-8-sig") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                out.append(json.loads(line))
            except json.JSONDecodeError:
                continue  # fail-open on one bad row, never lose the file
    return out


def write_jsonl_atomic(path, rows):
    """Replace a jsonl store wholesale. Only for derived stores that a
    deterministic collector can regenerate -- never for a ledger."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = f"{path}.tmp-{os.getpid()}"
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    os.replace(tmp, path)


def append_jsonl(path, rows):
    if not rows:
        return 0
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "a", encoding="utf-8", newline="\n") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    return len(rows)


# --- the signal store ------------------------------------------------------

def signal_key(sig):
    """Idempotency key. Re-running a collector must not double-count.

    Keyed on (lead, type, source, evidence) -- NOT on the date, so a job posting
    re-seen next week does not become a second signal. A genuinely new posting
    has different evidence text and therefore a different key.
    """
    raw = "|".join([
        sig.get("lead_id", ""),
        sig.get("type", ""),
        sig.get("source", ""),
        (sig.get("evidence") or "")[:240].lower(),
    ])
    return hashlib.sha1(raw.encode("utf-8")).hexdigest()[:16]


def load_signals():
    return read_jsonl(STORE)


def append_signals(new_sigs):
    """Append only the signals not already in the store. Returns (added, dupes)."""
    seen = {s.get("key") for s in load_signals()}
    fresh, dupes = [], 0
    for s in new_sigs:
        s.setdefault("observed", TODAY)
        s.setdefault("collected", TODAY)
        s["key"] = signal_key(s)
        if s["key"] in seen:
            dupes += 1
            continue
        seen.add(s["key"])
        fresh.append(s)
    append_jsonl(STORE, fresh)
    return len(fresh), dupes


# --- taxonomy --------------------------------------------------------------

def load_taxonomy():
    tax = read_json(TAXONOMY)
    if not tax:
        sys.exit(f"intent: no taxonomy at {TAXONOMY}")
    return tax


# --- deals -----------------------------------------------------------------

def load_deals():
    d = read_json(DEALS)
    if not d or "deals" not in d:
        sys.exit(f"intent: unreadable deals store at {DEALS}")
    return d


def days_since(iso):
    """Age in days of an ISO date string. Unparseable/absent -> 0 (treat as today,
    the conservative direction: a signal we cannot date does not get pre-decayed
    into invisibility, but it also never outranks a dated one of equal weight)."""
    if not iso:
        return 0
    for fmt in ("%Y-%m-%d", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%dT%H:%M:%S.%fZ", "%Y-%m-%dT%H:%M:%SZ"):
        try:
            d = datetime.strptime(iso[:len(fmt) + 4], fmt).date()
            return max(0, (date.today() - d).days)
        except ValueError:
            continue
    try:
        return max(0, (date.today() - date.fromisoformat(iso[:10])).days)
    except Exception:
        return 0


def slugify(s):
    s = re.sub(r"[^a-z0-9]+", "-", (s or "").lower()).strip("-")
    return s or "unknown"
