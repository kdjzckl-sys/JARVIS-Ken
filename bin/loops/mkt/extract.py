#!/usr/bin/env python3
"""extract.py - the read side of the [MKT] market-evidence bridge. Class C: deterministic,
no model, no network, no key.

Reads each market lab's GATED output (read-only), re-applies the bridge gate from
mkt-bridge.json on top of the lab's own gate, and prints ONE JSON document:

  {"fingerprint": "<sha16>", "sources": [<per-lab status>], "candidates": [<per-cell verdict>]}

reflect-mkt.ps1 turns the admitted candidates into curate.ps1 -FromMkt deltas. This file
never writes a ledger and never writes into os/altego/**: the startup lab's analyze.py is
imported with bytecode writing OFF, only to run the lab's OWN evaluate() with >100x posts
dropped (the lab itself runs no sensitivity check; the showcase lab does, and says FRAGILE).

Per-cell states, checked in this order (first hit wins):
  error       the lab could not be read; nothing from it moves this run
  own_posts   the cell is judged on OUR posts - that is [GT] territory, never labelled [MKT]
  anecdote    n < min_n: not evidence
  below_gate  failed the lab's gate or the bridge's (accounts, rest side, P(direction))
  fragile     fails the drop->100x sensitivity check: a hypothesis, never a constraint
  excluded    config says so (a subset of a rule already admitted)
  held        conflicts with a standing Kenneth preference: surfaced, not written
  upheld      Kenneth ruled for his preference: not written, no longer surfaced
  admitted    eligible for the [MKT] slots of every target ledger whose fields include it

Usage:  python -I -B bin/loops/mkt/extract.py [--config PATH] [--pretty]
"""
import hashlib, importlib.util, json, os, re, sys, datetime

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
TODAY = datetime.date.today()


def rel(p):
    return os.path.relpath(p, ROOT).replace("\\", "/")


def absp(p):
    return p if os.path.isabs(p) else os.path.join(ROOT, p.replace("/", os.sep))


def slug(s):
    return re.sub(r"[^A-Za-z0-9_.+=-]", "_", str(s))


def lvl(v):
    # JSON true/false and Python True/False both print as True/False, the labs' own spelling.
    if isinstance(v, bool):
        return "True" if v else "False"
    return str(v)


def norm_for_hold(field, level, direction):
    # A boolean cell can be stated from either side ("faceless cover loses" == "face on the
    # cover wins"). Holds are written from the True side, so fold False onto it.
    if level == "False":
        return field, "True", ("loses" if direction == "wins" else "wins")
    return field, level, direction


def fmt_x(x):
    return ("%.2f" % x).rstrip("0").rstrip(".") if isinstance(x, (int, float)) else str(x)


class Bridge:
    def __init__(self, cfg_path):
        self.cfg_path = cfg_path
        self.cfg = json.load(open(cfg_path, encoding="utf-8-sig"))
        self.g = self.cfg["gate"]
        self.fp_parts = []
        self.sources = []
        self.cands = []

    # ---------------------------------------------------------------- fingerprint
    def fp_add(self, path):
        p = absp(path)
        h = hashlib.sha256()
        h.update(rel(p).encode())
        if os.path.exists(p):
            with open(p, "rb") as f:
                h.update(f.read())
        else:
            h.update(b"<missing>")
        self.fp_parts.append(h.hexdigest())

    def fingerprint(self):
        h = hashlib.sha256()
        for part in self.fp_parts:
            h.update(part.encode())
        return h.hexdigest()[:16]

    # ---------------------------------------------------------------- shared verdict
    def verdict(self, c):
        """Apply the bridge gate, exclusions and holds to one candidate, in order."""
        g = self.g
        if c.get("own_posts"):
            return "own_posts", "judged on our own posts: [GT] territory, never [MKT]"
        if c["n"] < g["min_n"]:
            return "anecdote", "n=%d < %d" % (c["n"], g["min_n"])
        if not c["lab_gate"]:
            return "below_gate", c.get("lab_why") or "the lab's own gate does not pass this cell"
        if c["accounts"] < g["min_accounts"]:
            return "below_gate", "%d accounts < %d" % (c["accounts"], g["min_accounts"])
        if c.get("rest_n") is not None and c["rest_n"] < g["min_rest_n"]:
            return "below_gate", "comparison side n=%d < %d" % (c["rest_n"], g["min_rest_n"])
        if c["p_direction"] < g["min_p_direction"]:
            return "below_gate", "P(direction)=%.3f < %.2f" % (c["p_direction"], g["min_p_direction"])
        s = c["sensitivity"]
        if not s.get("ok"):
            return "fragile", s.get("note") or "fails the drop->100x check"
        for x in self.cfg.get("exclude", []):
            if x.get("key") == c["key"]:
                return "excluded", x.get("reason", "excluded by config")
        nf, nl, nd = norm_for_hold(c["field"], c["level"], c["direction"])
        for hd in self.cfg.get("holds", []):
            m = hd.get("match", {})
            if m.get("field") != nf or str(m.get("level")) != nl or m.get("direction") != nd:
                continue
            if m.get("source") and m["source"] != c["source"]:
                continue
            st = hd.get("status", "held")
            c["hold"] = {"preference": hd.get("preference", ""), "preference_source": hd.get("preference_source", ""), "status": st}
            if st == "cleared":
                break
            if st == "upheld":
                return "upheld", "Kenneth upheld his preference: " + hd.get("preference", "")
            return "held", "conflicts with standing preference: " + hd.get("preference", "")
        return "admitted", ""

    def sensitivity_check(self, direction, p2_dir, n2, note_extra=""):
        g = self.g
        if p2_dir is None:
            return {"ok": False, "p_direction": None, "n": n2, "note": "cell empty without >100x posts" + note_extra}
        ok = p2_dir >= g["sensitivity_min_p_direction"] and (n2 or 0) >= g["sensitivity_min_n"]
        note = "" if ok else ("without >100x posts P(direction)=%.3f, n=%s" % (p2_dir, n2))
        return {"ok": ok, "p_direction": round(p2_dir, 3), "n": n2, "note": note}

    # ---------------------------------------------------------------- showcase lab
    def read_showcase(self, src):
        path = absp(src["path"])
        cells_path = os.path.join(os.path.dirname(path), "cells.json")
        feats_path = os.path.join(os.path.dirname(path), "features.jsonl")
        self.fp_add(src["path"]); self.fp_add(rel(cells_path))
        led = json.load(open(path, encoding="utf-8"))
        cells = {}
        if os.path.exists(cells_path):
            for c in json.load(open(cells_path, encoding="utf-8")):
                cells[(c["feature"], str(c["level"]))] = c
        # The lab swaps in our own cells once account `altego` has >= 20 scored rows. From
        # then on a showcase lesson may be about OUR audience, which is [GT], not [MKT].
        own = 0
        if os.path.exists(feats_path):
            with open(feats_path, encoding="utf-8") as f:
                for line in f:
                    if '"account": "altego"' in line or '"account":"altego"' in line:
                        own += 1
        out = []
        for key, v in led.items():
            e = v.get("evidence", {})
            text = v.get("text", "")
            d = v.get("dir")
            field, level = e.get("field"), lvl(e.get("level"))
            pb = e.get("p_better")
            pdir = (pb if d == "wins" else 1 - pb) if pb is not None else 0.0
            m = re.search(r"median reach (\d+(?:\.\d+)?)x vs (\d+(?:\.\d+)?)x", text)
            w = re.search(r"within-account (\d+(?:\.\d+)?)x across (\d+) accounts, (\d+)% agree", text)
            s = re.search(r"without >100x posts: (\d+(?:\.\d+)?)x vs (\d+(?:\.\d+)?)x, n=(\d+), P=(\d+(?:\.\d+)?)", text)
            if s:
                p2 = float(s.group(4)); n2 = int(s.group(3))
                sens = self.sensitivity_check(d, p2 if d == "wins" else 1 - p2, n2)
            else:
                sens = {"ok": False, "p_direction": None, "n": None, "note": "the lab printed no sensitivity clause"}
            if "**FRAGILE**" in text and sens["ok"]:
                sens = dict(sens, ok=False, note="the lab marks this cell FRAGILE")
            cell = cells.get((field, level), {})
            c = {
                "key": "sc:" + slug(key), "source": "sc", "lab": src["lab"], "file": rel(path),
                "field": field, "level": level, "direction": d, "metric": "reach",
                "cell": float(m.group(1)) if m else cell.get("median_reach"),
                "rest": float(m.group(2)) if m else cell.get("rest_median_reach"),
                "effect": e.get("effect"), "n": int(e.get("n") or 0), "accounts": int(e.get("accounts") or 0),
                "rest_n": cell.get("rest_n"), "p_direction": round(pdir, 3),
                "within": ("within-account %sx across %s accounts, %s%% agree" % w.groups()) if w else "",
                "sensitivity": sens,
                "lab_gate": v.get("status") == "active",
                "lab_why": "" if v.get("status") == "active" else "lab status: %s" % v.get("status"),
                "date": v.get("revised") or v.get("added") or "",
                "scope": "product-showcase posts" if text.startswith("In product-showcase") else "all sampled posts",
                "own_posts": own >= 20,
            }
            out.append(c)
        return out, {"own_rows": own}

    # ---------------------------------------------------------------- startup-reels lab
    def read_srl(self, src):
        path = absp(src["path"])
        for k in ("path", "analyzer", "corpus"):
            self.fp_add(src[k])
        H = json.load(open(path, encoding="utf-8"))
        # THE LAB'S OWN EVALUATOR, not a copy of it: a re-implementation would drift the
        # first time PRISM touches analyze.py, and the sensitivity number would quietly
        # stop meaning what the lab means. Bytecode is off, so nothing lands in their dir.
        spec = importlib.util.spec_from_file_location("srl_analyze_readonly", absp(src["analyzer"]))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        ext = mod.score(mod.load_external())
        ext2 = [r for r in ext if r.get("ratio") is not None and r["ratio"] <= 100]
        dropped = len(ext) - len(ext2)
        out = []
        for c in H.get("claims", []):
            status = c.get("status")
            claim_dir = "wins" if c.get("direction") == "beats" else "loses"
            killed = status == "killed"
            d = ({"wins": "loses", "loses": "wins"}[claim_dir]) if killed else claim_dir
            P = c.get("P")
            pdir = 0.0 if P is None else (1 - P if killed else P)
            sign = 1 if c.get("direction") == "beats" else -1
            e2 = mod.evaluate(ext2, c["feature"], c["value"], sign, c.get("metric", "ratio"))
            P2 = e2.get("P")
            p2dir = None if P2 is None else (1 - P2 if killed else P2)
            sens = self.sensitivity_check(d, p2dir, e2.get("n"))
            eff = c.get("effect") or {}
            if c.get("metric") == "share_rate":
                cellv, restv, metric = eff.get("cell_median_share_rate"), eff.get("rest_median_share_rate"), "share rate"
            else:
                cellv, restv, metric = eff.get("cell_median_ratio"), eff.get("rest_median_ratio"), "reach"
            effect = round(cellv / restv, 2) if cellv is not None and restv else None
            hist = c.get("history") or []
            out.append({
                "key": "srl:" + slug(c["id"]), "source": "srl", "lab": src["lab"], "file": rel(path),
                "field": c["feature"], "level": lvl(c["value"]), "direction": d, "metric": metric,
                "claim": c.get("claim", ""), "claim_status": status,
                "cell": cellv, "rest": restv, "effect": effect,
                "n": int(c.get("n") or 0), "accounts": int(c.get("n_accounts") or 0), "rest_n": c.get("n_rest"),
                "p_direction": round(pdir, 3), "within": "",
                "sensitivity": sens,
                "lab_gate": status in ("holding", "killed"),
                "lab_why": "" if status in ("holding", "killed") else ("lab status %s: %s" % (status, c.get("why", ""))),
                "date": (hist[-1].get("date") if hist else "") or c.get("status_since", ""),
                "scope": "",
                "own_posts": c.get("source") != "external",
            })
        return out, {"rows_scored": len(ext), "dropped_over_100x": dropped,
                     "altego_rows": H.get("altego_rows_scored"), "altego_outranks": H.get("altego_outranks_external")}

    # ---------------------------------------------------------------- auctus reels lab
    def read_arl(self, src):
        """os/auctus/reels-lab (aston's lab, 2026-10-13): 379 posts / 11 accounts selling or
        teaching what Auctus sells. Same metric and thresholds as the startup-reels lab, adapted
        by its owner. Like that lab it runs no drop->100x check, so the bridge runs the lab's
        OWN evaluate() with >100x posts dropped - and with any of OUR accounts dropped too, so
        an Auctus post can never make a cell look like market evidence ([GT] is ours)."""
        path = absp(src["path"])
        for k in ("path", "analyzer", "corpus"):
            self.fp_add(src[k])
        H = json.load(open(path, encoding="utf-8"))
        spec = importlib.util.spec_from_file_location("arl_analyze_readonly", absp(src["analyzer"]))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        rows = mod.score(mod.load())
        own = set(a.lower() for a in src.get("own_accounts", []))
        own_rows = sum(1 for r in rows if str(r.get("account", "")).lower() in own)
        rows2 = [r for r in rows if r.get("ratio") is not None and r["ratio"] <= 100
                 and str(r.get("account", "")).lower() not in own]
        dropped = len(rows) - len(rows2)
        date = datetime.date.fromtimestamp(os.path.getmtime(path)).isoformat()
        out = []
        for c in H.get("claims", []):
            status = c.get("status")
            claim_dir = "wins" if c.get("direction") == "beats" else "loses"
            killed = status == "killed"
            d = ({"wins": "loses", "loses": "wins"}[claim_dir]) if killed else claim_dir
            P = c.get("P")
            pdir = 0.0 if P is None else (1 - P if killed else P)
            sign = 1 if c.get("direction") == "beats" else -1
            metric_key = c.get("metric", "ratio")
            e2 = mod.evaluate(rows2, c["feature"], c["value"], sign, metric_key)
            P2 = e2.get("P")
            p2dir = None if P2 is None else (1 - P2 if killed else P2)
            sens = self.sensitivity_check(d, p2dir, e2.get("n"))
            eff = c.get("effect") or {}
            if metric_key == "save_rate":
                cellv, restv, metric = eff.get("cell_median"), eff.get("rest_median"), "save rate"
            else:
                cellv, restv, metric = eff.get("cell_median_ratio"), eff.get("rest_median_ratio"), "reach"
            effect = round(cellv / restv, 2) if cellv is not None and restv else None
            out.append({
                "key": "arl:" + slug(c["id"]), "source": "arl", "lab": src["lab"], "file": rel(path),
                "field": c["feature"], "level": lvl(c["value"]), "direction": d, "metric": metric,
                "claim": c.get("claim", ""), "claim_status": status,
                "cell": cellv, "rest": restv, "effect": effect,
                "n": int(c.get("n") or 0), "accounts": int(c.get("n_accounts") or 0), "rest_n": c.get("n_rest"),
                "p_direction": round(pdir, 3),
                "within": ("%s accounts agree" % c["acct_agree"]) if c.get("acct_agree") else "",
                "sensitivity": sens,
                "lab_gate": status in ("holding", "killed"),
                "lab_why": "" if status in ("holding", "killed") else ("lab status %s: %s" % (status, c.get("why", ""))),
                "date": date,
                "scope": "",
                "own_posts": False,
            })
        return out, {"rows_scored": len(rows), "dropped_over_100x_or_own": dropped, "own_rows": own_rows}

    # ---------------------------------------------------------------- the lesson text
    def lesson_text(self, c):
        phrase = self.cfg.get("phrases", {}).get(c["key"] + "|" + c["direction"]) or \
            "%s = %s %s on %s against each account's own median" % (c["field"], c["level"], c["direction"], c["metric"])
        if c["metric"] in ("share rate", "save rate"):
            ev = "%s=%s %s on %s: %.2f%% vs %.2f%% for the rest" % (
                c["field"], c["level"], c["direction"], c["metric"], 100 * (c["cell"] or 0), 100 * (c["rest"] or 0))
        else:
            ev = "%s=%s %s: median reach %sx vs %sx for the rest, in units of each account's own median (%sx effect)" % (
                c["field"], c["level"], c["direction"], fmt_x(c["cell"]), fmt_x(c["rest"]), fmt_x(c["effect"]))
        ev += "; n=%d, %d accounts, P(direction)=%.3f" % (c["n"], c["accounts"], c["p_direction"])
        if c.get("within"):
            ev += "; " + c["within"]
        s = c["sensitivity"]
        ev += "; without >100x posts P(direction)=%.3f, n=%s" % (s["p_direction"], s["n"])
        ev += "; source %s, lab run %s" % (c["file"], c["date"])
        return "%s. Evidence: mkt-key=%s; %s. Borrowed from other accounts, not our audience: our own posts ([GT]) overrule it." % (
            phrase.rstrip(". "), c["key"], ev)

    # ---------------------------------------------------------------- run
    def run(self):
        self.fp_add(rel(self.cfg_path))
        self.fp_add(rel(os.path.abspath(__file__)))
        self.fp_add("bin/loops/reflect-mkt.ps1")
        targets = {k: v for k, v in self.cfg.get("targets", {}).items() if not k.startswith("_")}
        for src in self.cfg.get("sources", []):
            path = absp(src["path"])
            brand = src.get("brand", "altego")
            st = {"id": src["id"], "lab": src["lab"], "path": src["path"], "brand": brand, "exists": os.path.exists(path)}
            if st["exists"]:
                mt = datetime.date.fromtimestamp(os.path.getmtime(path))
                st["mtime"] = mt.isoformat()
                st["age_days"] = (TODAY - mt).days
                st["stale"] = st["age_days"] > int(self.cfg.get("lab_stale_days", 30))
            elif src.get("pending_ok"):
                # A lab that is declared but not built yet. Its missing path is still
                # fingerprinted, so the night it lands every ledger re-derives; until then it
                # is "pending", not an error, so it cannot block the other labs' fingerprint.
                self.fp_add(src["path"])
                st.update({"ok": True, "pending": True, "cells": 0, "states": {}})
                self.sources.append(st)
                continue
            try:
                if not st["exists"]:
                    raise FileNotFoundError(src["path"])
                reader = {"showcase_lessons": self.read_showcase, "srl_hypotheses": self.read_srl,
                          "arl_hypotheses": self.read_arl}[src["kind"]]
                cands, extra = reader(src)
                st.update(extra)
                st["ok"] = True
            except Exception as ex:  # fail closed: this lab moves nothing this run
                st["ok"] = False
                st["error"] = "%s: %s" % (type(ex).__name__, ex)
                cands = []
            for c in cands:
                c["brand"] = brand
                c["state"], c["state_reason"] = self.verdict(c)
                c.setdefault("hold", None)
                # BRAND WALL, independent of field routing: a lab feeds only the ledgers of its
                # own brand. aston (Auctus) is fed by Auctus labs only; ferrari/midas/pagani by
                # Alt. Ego labs only. The aston name check is a second, hard-coded wall.
                c["targets"] = [t for t, spec in targets.items()
                                if c["field"] in spec.get("fields", [])
                                and spec.get("brand", "altego") == brand
                                and (brand == "auctus") == os.path.basename(t).lower().startswith("aston")]
                hi = c["p_direction"] >= self.g["high_confidence_p_direction"]
                c["rank"] = [1 if hi else 0, c["accounts"], c["n"]]
                c["confidence"] = "high" if hi else "medium"
                c["phrase"] = self.cfg.get("phrases", {}).get(c["key"] + "|" + c["direction"], "")
                c["text"] = self.lesson_text(c) if c["sensitivity"].get("p_direction") is not None else ""
            counts = {}
            for c in cands:
                counts[c["state"]] = counts.get(c["state"], 0) + 1
            st["cells"] = len(cands)
            st["states"] = counts
            self.sources.append(st)
            self.cands.extend(cands)
        return {
            "generated": TODAY.isoformat(),
            "fingerprint": self.fingerprint(),
            "mkt_max_per_ledger": int(self.cfg.get("mkt_max_per_ledger", 4)),
            "targets": sorted(targets.keys()),
            "sources": self.sources,
            "candidates": self.cands,
        }


def main():
    args = sys.argv[1:]
    cfg = os.path.join(HERE, "mkt-bridge.json")
    if "--config" in args:
        cfg = args[args.index("--config") + 1]
    doc = Bridge(os.path.abspath(cfg)).run()
    sys.stdout.write(json.dumps(doc, indent=1 if "--pretty" in args else None, ensure_ascii=True) + "\n")


if __name__ == "__main__":
    main()
