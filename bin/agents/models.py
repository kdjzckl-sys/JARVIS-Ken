"""Every model the fleet can reach -- Claude, third-party, open-weight, local -- in one catalog.

    python bin/agents/models.py            # print the catalog summary (reads, writes nothing)
    python bin/agents/models.py --apply    # write bin/agents/models.json (catalog + tier alternates)
    python bin/agents/models.py --used     # only what is pinned somewhere today
    python bin/agents/models.py --tier think   # the ranked candidates for one tier

Builds from evidence that already exists; it never calls a model itself:

  supply     runtime/modellab/liveness.json      CALL results (probe.mjs: is it alive for THIS key)
             runtime/modellab/scout/last-catalog.json + liveness LIST   (what each provider serves)
             bin/modellab/catalog.json            provider lane, jurisdiction, cost, blocked
             bin/modellab/open-weight.json        which ids are open-weight
  quality    runtime/modellab/bench/*/results.json  deterministic pass rate, hangs, research.nofab
  demand     where each id is pinned today: Hermes profiles, cockpit .env.local, revolver
             chambers, loop configs, cron registry, tiers.json, routing/catalog.json
  local      an Ollama server on 127.0.0.1:11434, if one is running

A listing is not an entitlement: an id counts as `live` only if probe.mjs got a real
completion from it. Refresh the evidence first with `node bin/modellab/probe.mjs`.

Tier alternates (models.json `tier_alternates`, copied into profile.json by homes.py) are the best LIVE non-Anthropic ids for each tier's job.
They run only on the Hermes lane (agent `engine: hermes` in tiers.json), under the payload
egress guard. Class A ceiling is the sensitivity gate (CLAUDE.md sec 8), not this script's
call. modellab's hard gates apply: a hang bars a model everywhere; a research.nofab failure
bars it from think/produce.
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import re
import sys
import urllib.request
from collections import defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
ML = REPO / "runtime" / "modellab"
TIERS = REPO / "bin" / "agents" / "tiers.json"
OUT = REPO / "bin" / "agents" / "models.json"
HERMES = Path(os.environ.get("LOCALAPPDATA", "")) / "hermes" / "profiles"

ANTHROPIC_CURRENT = {
    "claude-fable-5-2": "frontier",
    "claude-opus-5-5": "think/build",
    "claude-sonnet-5-5": "produce",
    "claude-haiku-5-5": "fast",
}


def jload(p: Path, default=None):
    try:
        return json.loads(p.read_text(encoding="utf-8-sig"))
    except Exception:  # noqa: BLE001
        return default


def pins() -> dict[str, list[str]]:
    """id -> list of places it is pinned today."""
    where: dict[str, list[str]] = defaultdict(list)

    def add(mid: str, place: str) -> None:
        mid = mid.strip().strip('"').strip("'")
        if mid and place not in where[mid]:
            where[mid].append(place)

    for cfg in sorted(HERMES.glob("*/config.yaml")):
        txt = cfg.read_text(encoding="utf-8", errors="replace")
        m = re.search(r"^model:\s*\n(?:\s+#.*\n)*\s+default:\s*(\S+)", txt, re.M)
        if m:
            add(m.group(1), f"hermes:{cfg.parent.name}")
    env = REPO / "jarvis-ui" / "apps" / "web" / ".env.local"
    if env.exists():
        for ln in env.read_text(encoding="utf-8", errors="replace").splitlines():
            m = re.match(r"^([A-Z0-9_]*_MODEL)=(\S+)", ln)
            if m:
                add(m.group(2), f"cockpit:{m.group(1)}")
    ch = jload(REPO / "bin" / "revolver" / "chambers.json", {}) or {}
    for cname, c in (ch.get("chambers") or {}).items():
        ms = c.get("models") or {}
        for v in (ms.values() if isinstance(ms, dict) else ms):
            ids = v if isinstance(v, list) else [v.get("id") if isinstance(v, dict) else v]
            for i in ids:
                if isinstance(i, str):
                    add(i, f"revolver:{cname}")
    for lc in sorted((REPO / "bin" / "loops" / "configs").glob("*.loop.json")):
        d = jload(lc, {}) or {}
        if isinstance(d.get("model"), str):
            add(d["model"], f"loop:{lc.name.split('.')[0]}")
    reg = REPO / "bin" / "agents" / "registry.ps1"
    if reg.exists():
        for m in re.finditer(r'Model\s*=\s*"([^"]+)"', reg.read_text(encoding="utf-8", errors="replace")):
            add(m.group(1), "cron:registry.ps1")
    t = jload(TIERS, {}) or {}
    for tn, tv in (t.get("tiers") or {}).items():
        if isinstance(tv.get("model"), str):
            add(tv["model"], f"tier:{tn}")
    rc = jload(REPO / "routing" / "catalog.json", {}) or {}
    for rn, rv in (rc.get("routes") or {}).items():
        if isinstance(rv, dict) and isinstance(rv.get("model"), str):
            add(rv["model"], f"route:{rn}")
    return where


def bench() -> dict[str, dict]:
    """provider:id -> {pass, n, hang, nofab_fail} over each model's two newest results PER TASK
    (a bench of only new candidates must not erase older models' evidence).

    Per task, not per run (2026-11-15): a reaped sweep resumed with `bench.mjs --tasks` lands in
    several directories, one slice of the battery each. "Newest 2 runs" then saw only the last two
    slices - NVIDIA would have been scored on 5 hard tasks and none of the base battery."""
    out: dict[str, dict] = defaultdict(lambda: {"pass": 0, "n": 0, "calls": 0, "errors": 0,
                                                "hang": False, "nofab_fail": False})
    seen: dict[tuple, int] = defaultdict(int)
    files = glob.glob(str(ML / "bench" / "*" / "results.json"))
    files += glob.glob(str(ML / "bench" / "*" / "results.partial.json"))  # reaper-killed runs (checkpoint or log-recovered)
    for f in sorted(files, reverse=True):
        for x in (jload(Path(f), {}) or {}).get("results", []):
            ref = x.get("ref") or f"{x.get('provider')}:{x.get('model')}"
            key = (ref, x.get("task"))
            if seen[key] >= 2:
                continue
            seen[key] += 1
            r = out[ref]
            r["calls"] += 1
            if not x.get("ok", True):
                r["errors"] += 1
            if x.get("kind") == "hang":
                r["hang"] = True
            if x.get("graded") == "deterministic":
                r["n"] += 1
                r["pass"] += 1 if x.get("pass") else 0
                if str(x.get("task", "")).startswith("hard."):  # battery v2: scored apart, v1 saturates
                    r["hard_n"] = r.get("hard_n", 0) + 1
                    r["hard_pass"] = r.get("hard_pass", 0) + (1 if x.get("pass") else 0)
            if x.get("task") == "research.nofab" and x.get("pass") is False:
                r["nofab_fail"] = True
    return out


def local_models() -> list[str]:
    try:
        with urllib.request.urlopen("http://127.0.0.1:11434/api/tags", timeout=1.5) as r:
            return [m["name"] for m in json.loads(r.read()).get("models", [])]
    except Exception:  # noqa: BLE001 - not installed / not running
        return []


def tags_for(mid: str, pats: dict[str, list[str]]) -> list[str]:
    return [t for t, ps in pats.items()
            if not t.startswith("_") and isinstance(ps, list) and any(re.search(p, mid, re.I) for p in ps)]


def build() -> dict:
    t = jload(TIERS, {}) or {}
    pats = t.get("capability_patterns", {})
    cat = jload(REPO / "bin" / "modellab" / "catalog.json", {}) or {}
    provs = cat.get("providers", {})
    ow = jload(REPO / "bin" / "modellab" / "open-weight.json", {}) or {}
    inc, exc = ow.get("include", []), ow.get("exclude", [])
    live = jload(ML / "liveness.json", {}) or {}
    scout = jload(ML / "scout" / "last-catalog.json", {}) or {}
    where = pins()
    bq = bench()

    listed: dict[str, set] = defaultdict(set)
    for p, v in (live.get("providers") or {}).items():
        listed[p].update(v.get("ids") or [])
    for p, ids in (scout.get("ids") or {}).items():
        listed[p].update(ids if isinstance(ids, list) else [])

    called: dict[tuple, dict] = {}
    for x in (live.get("candidates") or []) + (live.get("pins") or []):
        if x.get("model"):
            called[(x["provider"], x["model"])] = x

    models = []
    seen = set()

    def is_open(mid: str) -> bool:
        if any(re.search(p, mid, re.I) for p in exc):
            return False
        return any(re.search(p, mid, re.I) for p in inc)

    for p in sorted(set(listed) | {k[0] for k in called}):
        pv = provs.get(p, {})
        for mid in sorted(listed[p] | {k[1] for k in called if k[0] == p}):
            if any(re.search(e, mid, re.I) for e in exc):
                continue  # embedders, rerankers, guards, speech, image
            c = called.get((p, mid))
            b = bq.get(f"{p}:{mid}")
            state = c["kind"] if c else ("blocked" if pv.get("lane") == "blocked" else "listed")
            models.append({
                "id": mid, "provider": p, "lane": pv.get("lane", "third_party_fleet"),
                "class_ceiling": "B", "jurisdiction": pv.get("jurisdiction"),
                "open_weight": is_open(mid), "state": state,
                "ms": c.get("ms") if c else None,
                "bench": ({"det_pass": b["pass"], "det_n": b["n"], "hang": b["hang"],
                           "hard_pass": b.get("hard_pass", 0), "hard_n": b.get("hard_n", 0),
                           "nofab_fail": b["nofab_fail"],
                           "reliability": round(1 - b["errors"] / b["calls"], 3) if b["calls"] else None}
                          if b else None),
                "tags": tags_for(mid, pats), "pinned_in": where.get(mid, []),
                "used": bool(where.get(mid)),
            })
            seen.add(mid)

    for mid, role in ANTHROPIC_CURRENT.items():
        models.append({"id": mid, "provider": "anthropic", "lane": "anthropic", "class_ceiling": "A",
                       "open_weight": False, "state": "current", "tags": [role],
                       "pinned_in": where.get(mid, []), "used": bool(where.get(mid))})
        seen.add(mid)
    for mid, places in where.items():
        if mid.startswith("claude-") and mid not in seen:
            models.append({"id": mid, "provider": "anthropic", "lane": "anthropic", "class_ceiling": "A",
                           "open_weight": False, "state": "legacy-pinned", "tags": [],
                           "pinned_in": places, "used": True})
            seen.add(mid)
    for mid in local_models():
        models.append({"id": mid, "provider": "ollama", "lane": "local", "class_ceiling": "A",
                       "open_weight": True, "state": "installed", "tags": tags_for(mid, pats),
                       "pinned_in": where.get(mid, []), "used": bool(where.get(mid))})
    for mid, places in where.items():
        if mid not in seen and not mid.startswith("claude-"):
            models.append({"id": mid, "provider": "?", "lane": "?", "class_ceiling": "B",
                           "open_weight": is_open(mid), "state": "pinned-not-listed",
                           "tags": tags_for(mid, pats), "pinned_in": places, "used": True})

    return {"_generated": "bin/agents/models.py -- do not hand-edit; refresh evidence with node bin/modellab/probe.mjs",
            "evidence": {"probed_at": live.get("probed_at"), "scout_date": scout.get("date")},
            "models": models}


def rank(models: list[dict], tier: str, limit: int) -> list[dict]:
    out = []
    for m in models:
        if m["lane"] not in ("third_party_fleet", "local") or m["state"] not in ("ok", "installed"):
            continue
        if tier not in m["tags"]:
            continue
        b = m.get("bench") or {}
        if b.get("hang"):
            continue  # modellab hard gate: a hang bars a model from every seat
        if b.get("nofab_fail") and tier in ("think", "produce"):
            continue  # modellab hard gate: fabricated on research.nofab
        # Battery v2 (2026-11-15): the v1 tasks saturate, so base and hard are scored apart and hard counts
        # double. A model never run on the hard family gets a neutral 0.5 there - not the perfect score that
        # pooling handed Gemini 3.5 Flash, which was rate-limited out before reaching a single hard task.
        hn, hp = b.get("hard_n", 0), b.get("hard_pass", 0)
        bn, bp = b.get("det_n", 0) - hn, b.get("det_pass", 0) - hp
        if b.get("det_n"):
            base = bp / bn if bn else 0.5
            hard = hp / hn if hn else 0.5
            rate = (base + 2 * hard) / 3
        else:
            rate = 0.5   # unbenched = neutral
        rel = b.get("reliability")
        # Floor: a fallback that is usually wrong, or answers less than 4 calls in 5, is worse than a short
        # list - it reads as a working seat. codestral (15/33) and mistral-large-4 (59% reliable) held build
        # slots before this.
        if b.get("det_n") and (rate < 0.6 or (rel is not None and rel < 0.8)):
            continue
        score = rate * (rel if rel is not None else 1.0)  # a model that errors half its calls is half as useful
        out.append((-score, m["ms"] or 99999, m))
    out.sort(key=lambda r: (r[0], r[1]))
    res = []
    for neg, ms, m in out[:limit]:
        b = m.get("bench") or {}
        res.append({"ref": f"{m['provider']}:{m['id']}", "open_weight": m["open_weight"],
                    "bench": (f"{b['det_pass']}/{b['det_n']}"
                              + (f" hard {b.get('hard_pass', 0)}/{b['hard_n']}" if b.get("hard_n") else " hard -")
                              + (f" rel {round(b['reliability'] * 100)}%" if b.get("reliability") is not None else "")
                              if b.get("det_n") else "unbenched"),
                    "ms": m["ms"], "used": m["used"]})
    return res


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--used", action="store_true")
    ap.add_argument("--tier")
    a = ap.parse_args()

    cat = build()
    ms = cat["models"]
    t = jload(TIERS, {}) or {}
    per_tier = int(t.get("alternates_per_tier", 3))

    if a.tier:
        for r in rank(ms, a.tier, 20):
            print(f"  {r['ref']:<58} bench {r['bench']:<10} {str(r['ms'] or '-'):>6} ms  "
                  f"{'open' if r['open_weight'] else 'closed':<6} {'USED' if r['used'] else 'unused'}")
        return 0

    rows = [m for m in ms if m["used"]] if a.used else ms
    by = defaultdict(lambda: defaultdict(int))
    for m in ms:
        by[m["provider"]][m["state"]] += 1
        by[m["provider"]]["used" if m["used"] else "unused"] += 1
        if m.get("open_weight"):
            by[m["provider"]]["open-weight"] += 1
    print(f"  evidence: probe {cat['evidence']['probed_at']} · scout {cat['evidence']['scout_date']}")
    print(f"  {'provider':<10} states")
    for p, c in sorted(by.items()):
        print(f"  {p:<10} " + ", ".join(f"{k} {v}" for k, v in sorted(c.items())))
    print()
    if a.used or not a.apply:
        for m in sorted(rows, key=lambda m: (m["provider"], m["id"])):
            if a.used or m["state"] in ("ok", "current", "installed", "legacy-pinned", "pinned-not-listed") or m["used"]:
                print(f"  {m['provider']:<9} {m['id']:<50} {m['state']:<17} "
                      f"{'open' if m.get('open_weight') else '':<5} {','.join(m['tags']):<22} "
                      f"{', '.join(m['pinned_in'])[:60]}")
    print()
    alts = {tn: rank(ms, tn, per_tier) for tn in (t.get("tiers") or {}) if tn != "frontier"}
    for tn, rs in alts.items():
        print(f"  {tn:<8} alternates: " + (", ".join(f"{r['ref']} ({r['bench']})" for r in rs) or "none live"))

    if a.apply:
        cat["tier_alternates"] = alts
        OUT.write_text(json.dumps(cat, indent=2) + "\n", encoding="utf-8")
        print(f"\n  wrote {OUT.relative_to(REPO).as_posix()} ({len(ms)} models + tier alternates). "
              "Run python bin/agents/homes.py --apply to put them in each agent's profile.json.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
