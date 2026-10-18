#!/usr/bin/env python3
"""studio.py - the Reel Studio front door: one brand, one reel, every stage, fail closed.

  py -I -B os/forge/reel-studio/studio.py run <brand> [--lane L] [--no-agent] [--angle F] [--set S]
      --angle  angles/<file>.md, Kenneth's angle, written into the order (outranks the row choice)
      --set    a pick-set: alternatives Kenneth chooses ONE of. The set holds one posting slot
               and one per_day slot, so "try all three" never needs a cap raised.
  py -I -B os/forge/reel-studio/studio.py status

`run` does, in order, stopping at the first failure:
  0. packet sync       mark packets posted from the real stores (Kenneth's register line)
  1. caps              [HOLD] (exit 0, no spend) when the brand has >= max_unposted packets
                       waiting, or per_day reels already started today. Posting is the
                       constraint: production never runs ahead of it.
  2. resume            an unfinished studio reel (status spec / rendered / gated) is finished
                       BEFORE any new concept is ordered, so a reboot or a busy mutex never
                       costs a second agent run.
  3. order             concept.py order  (Class C: ledger lessons, held rules, template, contract)
  4. agent             bin/agents/_runner.ps1 -Agent <runner_agent> -PromptTemplate <tpl>
                       -NoCache -SkipScoring -MaxBudgetUsd <cap> [-Model <full id>]
                       (the ONE model call that authors; --no-agent skips it and uses the
                       spec already in work/<brand>/)
  5. accept            concept.py accept (sanitize, id, keyword reservation)
  6. render            render.py (guards, shared mutex, truth test, cover, reap)
  7. gates             gates.py (readability, motion, brand, sourcing incl. the judge)
  8. packet            packet.py build -> outbox/<id>/ + outbox/index.html + one inbox.md line

Exit: 0 packed or held | 1 a stage failed | 3 deferred (mutex busy / box guard) | 2 usage
"""
import argparse
import datetime
import glob
import os
import subprocess
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import studio_lib as L  # noqa: E402
import packet as PK     # noqa: E402

PY = [sys.executable, "-I", "-B"]
HERE = L.HERE


def stage(name, cmd, timeout=1800):
    print("studio: -> %s" % name)
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, cwd=L.ROOT)
    out = ((r.stdout or "") + (r.stderr or "")).rstrip()
    for ln in out.splitlines()[-25:]:
        print("   " + ln)
    return r.returncode, out


def metas(brand=None):
    out = []
    for p in glob.glob(os.path.join(L.QUEUE, "*", "meta.json")):
        m = L.read_json(p, {}) or {}
        if m and (brand is None or m.get("brand") == brand):
            out.append(m)
    return sorted(out, key=lambda m: m.get("created") or "")


def caps(brand, cfg, pick_set=None):
    bc = cfg["brands"][brand]
    waiting = PK.unposted(brand)
    set_open = bool(pick_set) and any(p.get("pick_set") == pick_set and not p.get("posted") and not p.get("rejected")
                                      for p in PK.packets())
    if waiting >= int(bc["max_unposted"]) and not set_open:
        return "%d packet(s) unposted >= cap %d" % (waiting, bc["max_unposted"])
    today = datetime.date.today().isoformat()
    # A pick-set (N alternatives for ONE posting slot, Kenneth picks one) counts once.
    started = {("set:" + m["pick_set"]) if m.get("pick_set") else m.get("id")
               for m in metas(brand) if (m.get("created") or "").startswith(today)}
    if pick_set and ("set:" + pick_set) in started:
        return None
    if len(started) >= int(bc["per_day"]):
        return "%d reel slot(s) already started today >= per_day %d" % (len(started), bc["per_day"])
    return None


def finish(rid):
    """render -> gates -> packet for one accepted reel, from wherever it stopped."""
    m = L.read_json(os.path.join(L.QUEUE, rid, "meta.json"), {}) or {}
    st = m.get("status")
    if st in ("spec", "render_failed"):
        lane_cfg = (L.config()["brands"].get(m.get("brand"), {}).get("lanes") or {}).get(m.get("lane")) or {}
        if not lane_cfg.get("studio_renders"):
            # Draft-only lane (Alt. Ego, Kenneth 2026-10-14). The accepted, linted spec is the
            # hand-off to os/altego/reels; `drafted` is terminal here, so a resume never loops.
            m["status"] = "drafted"
            L.write_json(os.path.join(L.QUEUE, rid, "meta.json"), m)
            L.append_event("drafted", id=rid, brand=m.get("brand"), lane=m.get("lane"))
            print("studio: %s drafted (draft-only lane). Hand-off: os/forge/reel-studio/queue/%s/spec.json; "
                  "render it in os/altego/reels, never on the studio's shared templates." % (rid, rid))
            return 0
        if st == "render_failed" and (m.get("render") or {}).get("retried"):
            print("studio: %s failed its render twice; leaving it for a human" % rid)
            return 1
        rc, out = stage("render", PY + [os.path.join(HERE, "render.py"), rid])
        if rc in (3, 4):
            return 3
        if rc != 0:
            m = L.read_json(os.path.join(L.QUEUE, rid, "meta.json"), {}) or {}
            (m.setdefault("render", {}))["retried"] = True
            L.write_json(os.path.join(L.QUEUE, rid, "meta.json"), m)
            return 1
        st = "rendered"
    if st in ("rendered",):
        rc, out = stage("gates", PY + [os.path.join(HERE, "gates.py"), rid])
        if rc != 0:
            print("studio: gates exit %d for %s (1 = a gate failed, 2 = the judge could not run); see queue/%s/gates.json" % (rc, rid, rid))
            return 1
        st = "gated"
    if st == "gated":
        rc, out = stage("packet", PY + [os.path.join(HERE, "packet.py"), "build", rid])
        if rc == 5:
            print("studio: [HOLD] packet cap reached; %s stays gated until a post goes out" % rid)
            return 0
        if rc != 0:
            return 1
        pk = L.read_json(os.path.join(L.OUTBOX, rid, "packet.json"), {}) or {}
        note = ("\n- [reels] Reel Studio packet ready (%s, %s): \"%s\" keyword `%s`. Post by hand, then run its register line. "
                "os/forge/reel-studio/outbox/%s/PACKET.md (%s)" % (pk.get("brand"), pk.get("platform"), pk.get("hook"),
                                                                  pk.get("keyword"), rid, datetime.date.today().isoformat()))
        try:
            with open(L.P("inbox.md"), "a", encoding="utf-8", newline="\n") as f:
                f.write(note + "\n")
        except OSError as ex:
            print("studio: packet built but the inbox line failed: %s" % ex)
        return 0
    if st == "packed":
        return 0
    print("studio: %s is %r; nothing to finish" % (rid, st))
    return 1


def run(brand, lane=None, no_agent=False, angle=None, pick_set=None):
    cfg = L.config()
    bc = cfg["brands"][brand]
    stage("packet sync", PY + [os.path.join(HERE, "packet.py"), "sync"])
    open_ = [m for m in metas(brand) if m.get("status") in ("spec", "rendered", "gated")
             or (m.get("status") == "render_failed" and not (m.get("render") or {}).get("retried"))]
    if open_:
        rid = open_[0]["id"]
        print("studio: resuming %s (status %s) before ordering anything new" % (rid, open_[0]["status"]))
        return finish(rid)
    held = caps(brand, cfg, pick_set)
    if held:
        print("studio[%s]: [HOLD] %s; no agent run, no spend" % (brand, held))
        L.append_event("hold", brand=brand, why=held)
        return 0
    cmd = PY + [os.path.join(HERE, "concept.py"), "order", brand] + (["--lane", lane] if lane else []) \
        + (["--angle", angle] if angle else []) + (["--set", pick_set] if pick_set else [])
    rc, _ = stage("order", cmd)
    if rc != 0:
        return 1
    if not no_agent and bc.get("runner_engine") == "hermes":
        # Open-weight lane (hermes_draft.py): drafts + lints work/<brand>/spec.json with no Claude spend.
        rc, _ = stage("agent (hermes %s)" % (bc.get("open_lane") or {}).get("model"),
                      PY + [os.path.join(HERE, "hermes_draft.py"), brand], timeout=2400)
        if rc == 3:
            print("studio: [DEFERRED] the open-weight lane could not run (guard block or provider down); nothing accepted, no spend")
            L.append_event("deferred", brand=brand, why="hermes lane deferred")
            return 3
        if rc != 0:
            print("studio: the hermes draft exited %d; nothing accepted" % rc)
            return 1
    elif not no_agent:
        ps = ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", L.P("bin", "agents", "_runner.ps1"),
              "-Agent", bc["runner_agent"], "-PromptTemplate", bc["runner_template"],
              "-MaxBudgetUsd", str(bc["runner_max_usd"]), "-NoCache", "-SkipScoring"]
        if bc.get("runner_model"):
            ps += ["-Model", bc["runner_model"]]
        rc, out = stage("agent (%s)" % bc["runner_agent"], ps, timeout=2400)
        if rc != 0:
            print("studio: the agent run exited %d; nothing accepted" % rc)
            return 1
        if " SKIPPED - " in out:
            # The runner exits 0 when a budget guard skips the run (daily pool, weekly group
            # cap). That is a deferral, not a failure: no spend, nothing to accept, and the
            # budget is Kenneth's ceiling, so the studio never passes -IgnoreBudget.
            print("studio: [DEFERRED] the runner skipped %s on a budget guard; nothing accepted, no spend" % bc["runner_agent"])
            L.append_event("deferred", brand=brand, why="runner budget skip")
            return 3
    rc, out = stage("accept", PY + [os.path.join(HERE, "concept.py"), "accept", brand])
    if rc != 0:
        return 1
    rid = out.strip().splitlines()[-1].strip()
    if not L.safe_id(rid):
        print("studio: accept printed no reel id")
        return 1
    return finish(rid)


def status():
    for b in ("auctus", "altego"):
        ms = metas(b)
        by = {}
        for m in ms:
            by[m.get("status")] = by.get(m.get("status"), 0) + 1
        print("%s: %d studio reel(s) %s | unposted packets %d" % (b, len(ms), by, PK.unposted(b)))
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["run", "status"])
    ap.add_argument("brand", nargs="?", choices=["altego", "auctus"])
    ap.add_argument("--lane")
    ap.add_argument("--no-agent", action="store_true")
    ap.add_argument("--angle", help="os/forge/reel-studio/angles/<file>.md: Kenneth's angle for this reel")
    ap.add_argument("--set", dest="pick_set", help="pick-set name: alternatives for ONE posting slot")
    a = ap.parse_args()
    if a.cmd == "status":
        return status()
    if not a.brand:
        print(__doc__)
        return 2
    return run(a.brand, a.lane, a.no_agent, a.angle, a.pick_set)


if __name__ == "__main__":
    sys.exit(main())
