#!/usr/bin/env python3
"""capture.py - stage 6 of the Reel Studio: capture -> outcome -> lessons. Class C.

The real capture is Kenneth's: he posts by hand, then runs the packet's register line
(/posted for Auctus, os/altego/cadence/daily.py post for Alt. Ego). The [GT] adapter
(bin/loops/mkt/gt-adapt.py) then derives the outcome view, reflect-gt.ps1 + curate.ps1
turn outcomes into [GT] lessons, and the next work order (concept.py) prints those
lessons verbatim. Nothing in this file writes an outcome.

  py -I -B os/forge/reel-studio/capture.py dryrun <reel-id> [--keep]
  py -I -B os/forge/reel-studio/capture.py selftest <auctus-cockpit-reel-id> [--keep]
      the Auctus path on an existing aston reel when no studio packet exists yet

The dry run proves that chain on a packet WITHOUT touching a real store:
  1. a fixture tree under state/dryrun/<id>/ gets copies of every file gt-adapt reads
     (both brands' performance stores, TORQUE's inbound files, PRISM's attribution and
     cadence files) - the real files are read, never written;
  2. the packet's own register command runs against the fixture store, the row marked
     as a test (Auctus: id `test-dryrun-<keyword>`; Alt. Ego: the row lives only in the
     fixture, whose folder is the mark);
  3. gt-adapt.py runs with GT_ADAPT_ROOT=<fixture>, which moves its OUTPUT into the
     fixture too (the adapter's own fixture switch), so bin/loops/mkt/gt/ is untouched;
  4. it checks the row resolved with a NULL outcome (pending), never a 0 or a number;
  5. it re-hashes every real store and the real [GT] view and fails if one byte moved;
  6. it deletes the fixture (the test row goes with it) unless --keep.

Exit: 0 resolved as expected | 1 a check failed | 2 usage / no packet
"""
import datetime
import hashlib
import json
import os
import shutil
import subprocess
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import studio_lib as L  # noqa: E402

COPY = [
    "areas/content/auctus/performance.jsonl",
    "areas/content/altego/performance.jsonl",
    "os/auctus/inbound/assets.jsonl",
    "os/auctus/inbound/inbound.jsonl",
    "os/altego/attribution/via-snapshot.json",
    "os/altego/attribution/views.json",
    "os/altego/cadence/config.json",
    "os/altego/cadence/snapshots.jsonl",
    "os/altego/startup-reels-lab/altego-labels.json",
]
WATCH = COPY + ["bin/loops/mkt/gt/auctus-content.jsonl", "bin/loops/mkt/gt/altego-content.jsonl",
                "bin/loops/mkt/gt/STATUS.md"]


def sha(p):
    if not os.path.exists(p):
        return None
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def run(cmd, env=None):
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=300, cwd=L.ROOT, env=env)
    return r.returncode, ((r.stdout or "") + (r.stderr or "")).strip()


def selftest(queue_id, keep=False):
    """The Auctus capture path on an EXISTING aston-authored cockpit reel, for when no studio
    packet exists yet (the 2026-10-13 aston run was skipped by the $30 shared pool). Builds
    the packet in memory and its caption.md inside the fixture: no media, no gate result
    asserted, nothing written to the outbox. Only reels that pass the hard check qualify."""
    import gates as G
    if not L.safe_id(queue_id) or not queue_id.startswith("auctus-"):
        print("capture: selftest takes an auctus cockpit-queue id")
        return 2
    spec = L.read_json(os.path.join(L.REELS_QUEUE, queue_id, "spec.json"))
    if not spec:
        print("capture: no spec for %s in areas/reels/queue" % queue_id)
        return 2
    kw = L.extract_keyword(spec.get("caption") or "", "")
    if not kw:
        print("capture: %s has no //keyword in its caption; pick a clean reel (gates.py --hard)" % queue_id)
        return 2
    fx = os.path.join(L.STATE, "dryrun", "selftest-" + queue_id)
    os.makedirs(fx, exist_ok=True)
    cap = os.path.join(fx, "caption.md")
    import packet as PK
    L.write_text(cap, PK.caption_text(spec))
    pk = {"id": "selftest-" + queue_id, "brand": "auctus", "platform": "linkedin", "keyword": kw,
          "hook": spec.get("hook"), "files": {"caption_md": L.rel(cap)}}
    return dryrun(pk["id"], keep, pk=pk, fx=fx)


def dryrun(rid, keep=False, pk=None, fx=None):
    pk = pk or L.read_json(os.path.join(L.OUTBOX, rid, "packet.json"))
    if not pk:
        print("capture: no packet for %s (packet.py build first)" % rid)
        return 2
    brand = pk["brand"]
    if fx is None:
        fx = os.path.join(L.STATE, "dryrun", rid)
        if os.path.exists(fx):
            shutil.rmtree(fx)
    before = {p: sha(L.P(*p.split("/"))) for p in WATCH}
    for p in COPY:
        src = L.P(*p.split("/"))
        if os.path.exists(src):
            dst = os.path.join(fx, *p.split("/"))
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(src, dst)
    res = {"id": rid, "brand": brand, "at": datetime.datetime.now().isoformat(timespec="seconds"),
           "fixture": L.rel(fx), "checks": []}

    def check(name, ok, detail):
        res["checks"].append({"name": name, "pass": bool(ok), "detail": detail})
        print("capture %-34s %s  %s" % (name, "PASS" if ok else "FAIL", detail))

    caption_md = L.P(*pk["files"]["caption_md"].split("/"))
    if brand == "auctus":
        store = os.path.join(fx, "areas", "content", "auctus", "performance.jsonl")
        test_id = "test-dryrun-%s" % pk["keyword"]
        cmd = ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", L.P("bin", "loops", "log-post.ps1"),
               "register", "-Draft", caption_md, "-Store", store,
               "-ArchiveDir", os.path.join(fx, "areas", "content", "auctus", "archive"),
               "-Platform", pk["platform"], "-Keyword", pk["keyword"], "-Id", test_id]
        rc, out = run(cmd)
        check("register (log-post.ps1, fixture)", rc == 0, out.splitlines()[0][:200] if out else "exit %s" % rc)
        rows = L.read_jsonl(store)
        row = next((r for r in rows if r.get("id") == test_id), None)
        check("row carries the packet keyword", bool(row) and row.get("cta_keyword") == pk["keyword"],
              "cta_keyword=%r" % (row or {}).get("cta_keyword"))
        check("row is unmeasured (no outcome written)", bool(row) and row.get("calls_booked") is None,
              "calls_booked=%r status=%r" % ((row or {}).get("calls_booked"), (row or {}).get("status")))
    else:
        store = os.path.join(fx, "areas", "content", "altego", "performance.jsonl")
        cad = os.path.join(fx, "os", "altego", "cadence")
        cmd = [sys.executable, "-I", "-B", L.P("os", "altego", "cadence", "daily.py"),
               "--config", os.path.join(cad, "config.json"), "--store", store,
               "--snaps", os.path.join(cad, "snapshots.jsonl"),
               "--labels", os.path.join(fx, "os", "altego", "startup-reels-lab", "altego-labels.json"),
               "post", "--lane", pk.get("lane") or "meme", "--hook", pk["hook"],
               "--duration", str(pk.get("seconds") or 0), "--file", pk["files"]["mp4"]]
        rc, out = run(cmd)
        check("register (daily.py post, fixture)", rc == 0, (out.splitlines() or ["exit %s" % rc])[0][:200])
        rows = L.read_jsonl(store)
        row = next((r for r in rows if rid in str(r.get("file") or "")), None)
        test_id = (row or {}).get("id")
        check("row carries a ?via= tag", bool(row) and bool(row.get("via")), "via=%r id=%r" % ((row or {}).get("via"), test_id))
        check("row is unmeasured (no outcome written)", bool(row) and row.get("outcome_value") is None,
              "outcome_value=%r" % (row or {}).get("outcome_value"))

    env = dict(os.environ, GT_ADAPT_ROOT=fx)
    rc, out = run([sys.executable, "-I", "-B", L.P("bin", "loops", "mkt", "gt-adapt.py")], env=env)
    line = next((ln for ln in out.splitlines() if ln.startswith("gt-adapt[%s]" % brand)), out[:200])
    check("gt-adapt.py ran on the fixture", rc == 0, line[:220])
    view = os.path.join(fx, "bin", "loops", "mkt", "gt", "%s-content.jsonl" % brand)
    vrows = L.read_jsonl(view)
    vrow = next((r for r in vrows if r.get("id") == test_id), None) if test_id else None
    if brand == "auctus":
        check("[GT] view resolves the row as pending", bool(vrow) and vrow.get("calls_booked") is None,
              "view row: %s" % (json.dumps({k: (vrow or {}).get(k) for k in ("id", "calls_booked", "outcome_source", "origin")})))
    else:
        blocked = "BLOCKED" in line
        if vrow:
            check("[GT] view resolves the row as pending", vrow.get("outcome_value") is None,
                  "view row: %s" % json.dumps({k: vrow.get(k) for k in ("id", "via", "outcome_value")}))
        else:
            check("[GT] adapter state is the documented one", blocked,
                  "no view row; adapter says BLOCKED (os/altego/attribution/via-snapshot.json absent: PRISM's via-readout --json contract)" if blocked else "no view row and not BLOCKED")
            res["altego_blocked"] = blocked
    after = {p: sha(L.P(*p.split("/"))) for p in WATCH}
    moved = [p for p in WATCH if before[p] != after[p]]
    check("real stores + real [GT] view untouched", not moved, "changed: %s" % (", ".join(moved) or "none"))
    res["pass"] = all(c["pass"] for c in res["checks"])
    if not keep:
        shutil.rmtree(fx, ignore_errors=True)
        res["fixture_removed"] = not os.path.exists(fx)
        check("test row removed with the fixture", res["fixture_removed"], L.rel(fx))
        res["pass"] = res["pass"] and res["fixture_removed"]
    try:
        d = L.reel_dir(rid)
        if os.path.isdir(d):        # a selftest has no studio reel; never create one for it
            L.write_json(os.path.join(d, "capture-dryrun.json"), res)
        else:
            L.write_json(os.path.join(L.STATE, "capture-%s.json" % rid), res)
    except ValueError:
        pass
    L.append_event("capture_dryrun", id=rid, brand=brand, passed=res["pass"])
    print("capture: dry run %s" % ("PASS" if res["pass"] else "FAIL"))
    return 0 if res["pass"] else 1


def main(argv):
    if len(argv) >= 3 and argv[1] == "dryrun" and L.safe_id(argv[2]):
        return dryrun(argv[2], keep="--keep" in argv)
    if len(argv) >= 3 and argv[1] == "selftest":
        return selftest(argv[2], keep="--keep" in argv)
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
