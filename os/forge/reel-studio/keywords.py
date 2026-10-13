#!/usr/bin/env python3
"""keywords.py - the UNIQUE CTA keyword registry for the Reel Studio. Class C.

Why: attribution is keyword-based (log-post.ps1, performance.ts, gt-adapt.py). On 2026-10-13,
125 of 305 Auctus queue captions carried `//workflow` and 32 carried no keyword at all, so a
booked call could only ever be traced to the batch. A keyword is unique when NO other reel,
packet or posted row anywhere in the repo uses it.

Where it looks (all read-only):
  areas/reels/queue/*/spec.json            caption then outro, the cockpit's own extraction
  os/forge/reel-studio/queue/*/spec.json   the studio's reels
  areas/content/*/performance.jsonl        cta_keyword of every registered post
  os/forge/reel-studio/state/keywords.json reservations (a keyword held by a reel in flight)

Usage:
  py -I -B os/forge/reel-studio/keywords.py check <kw> [--self <reel-id>]   exit 0 free | 1 taken/invalid
  py -I -B os/forge/reel-studio/keywords.py suggest <word> [<word> ...]     prints the first free candidate
  py -I -B os/forge/reel-studio/keywords.py reserve <kw> <reel-id>          exit 0 reserved | 1
  py -I -B os/forge/reel-studio/keywords.py stats                           how shared the corpus is
"""
import collections
import glob
import os
import re
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import studio_lib as L  # noqa: E402

KW_RE = re.compile(r"^[a-z0-9][a-z0-9_-]+$")
RES_PATH = os.path.join(L.STATE, "keywords.json")


def corpus():
    """keyword -> [owner ids]. Every place a keyword can already mean something."""
    uses = collections.defaultdict(list)
    for root, tag in ((L.REELS_QUEUE, "queue"), (L.QUEUE, "studio")):
        for p in glob.glob(os.path.join(root, "*", "spec.json")):
            s = L.read_json(p, {}) or {}
            kw = L.extract_keyword(s.get("caption") or "", s.get("outro") or "")
            if kw:
                uses[kw].append("%s:%s" % (tag, os.path.basename(os.path.dirname(p))))
    for p in glob.glob(L.P("areas", "content", "*", "performance.jsonl")):
        brand = os.path.basename(os.path.dirname(p))
        for r in L.read_jsonl(p):
            kw = (r.get("cta_keyword") or "").strip().lower()
            if kw:
                uses[kw].append("posted:%s:%s" % (brand, r.get("id")))
    res = L.read_json(RES_PATH, {}) or {}
    for kw, owner in res.items():
        uses[kw].append("reserved:%s" % owner)
    return uses


def valid(kw, cfg=None):
    cfg = cfg or L.config()
    k = cfg["keywords"]
    if not kw or not KW_RE.match(kw):
        return False, "must be lowercase letters, digits, _ or -"
    if not (k["min_len"] <= len(kw) <= k["max_len"]):
        return False, "length %d outside %d-%d" % (len(kw), k["min_len"], k["max_len"])
    if kw in k["banned"]:
        return False, "'%s' is banned (shared or generic)" % kw
    return True, ""


def owners_other_than(kw, self_id, uses):
    """A reel's own spec (and its own reservation) does not collide with itself. The same id
    can appear in the studio queue and in the cockpit queue only if it is the same reel."""
    out = []
    for o in uses.get(kw, []):
        tail = o.split(":")[-1]
        if self_id and (tail == self_id or o == "reserved:%s" % self_id):
            continue
        out.append(o)
    return out


def check(kw, self_id=None, uses=None):
    kw = (kw or "").strip().lstrip("/").lower()
    ok, why = valid(kw)
    if not ok:
        return False, why
    uses = uses if uses is not None else corpus()
    others = owners_other_than(kw, self_id, uses)
    if others:
        return False, "taken by %d: %s" % (len(others), ", ".join(others[:3]))
    return True, "free"


def suggest(words):
    uses = corpus()
    cands = []
    clean = [re.sub(r"[^a-z0-9]", "", w.lower()) for w in words if w]
    clean = [w for w in clean if w]
    for w in clean:
        cands += [w, w + "gap", w + "file", w + "leak"]
    if len(clean) >= 2:
        cands.append(clean[0] + clean[1])
    for c in cands:
        ok, _ = check(c, uses=uses)
        if ok:
            return c
    return None


def reserve(kw, rid):
    kw = kw.strip().lstrip("/").lower()
    ok, why = check(kw, self_id=rid)
    if not ok:
        return False, why
    res = L.read_json(RES_PATH, {}) or {}
    res[kw] = rid
    L.write_json(RES_PATH, res)
    return True, "reserved"


def stats():
    uses = corpus()
    shared = {k: v for k, v in uses.items() if len([o for o in v if not o.startswith("reserved:")]) > 1}
    total = sum(len(v) for v in uses.values())
    print("keywords in use: %d distinct across %d uses" % (len(uses), total))
    for k, v in sorted(shared.items(), key=lambda kv: -len(kv[1]))[:10]:
        print("  SHARED %-16s %d uses" % (k, len(v)))
    return 0


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    cmd = argv[1]
    if cmd == "check" and len(argv) >= 3:
        self_id = argv[argv.index("--self") + 1] if "--self" in argv else None
        ok, why = check(argv[2], self_id)
        print("keyword %s: %s" % (argv[2], why))
        return 0 if ok else 1
    if cmd == "suggest" and len(argv) >= 3:
        s = suggest(argv[2:])
        print(s or "(no free candidate from those words)")
        return 0 if s else 1
    if cmd == "reserve" and len(argv) >= 4:
        ok, why = reserve(argv[2], argv[3])
        print("keyword %s: %s" % (argv[2], why))
        return 0 if ok else 1
    if cmd == "stats":
        return stats()
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
