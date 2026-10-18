"""Claude vs Base44 learning layer scorer (forked from opc-2026-10). Class C: no LLM, no network, stdlib only.

Reads hypotheses.json + evidence.jsonl (append-only, one JSON object per line):
  {"date": "YYYY-MM-DD", "pass": "<run id>", "h": "H1", "dir": "+"|"-"|"0",
   "tier": "firsthand"|"primary"|"trade"|"scraped", "verified": true|false,
   "claim": "...", "url": "https://...", "event_date": "YYYY-MM-DD"|null}
Writes LEDGER.md. Dedupes by (h, url). Weight = tier weight x (1.0 verified, 0.5 not).
"""
import json, os, sys
from collections import defaultdict
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
TIER = {"firsthand": 1.0, "primary": 1.0, "trade": 0.6, "scraped": 0.3}
GRADE_TIERS = ("primary", "firsthand")  # count toward the quality grade
SIGN = {"+": 1, "-": -1, "0": 0}


def load():
    hyps = json.load(open(os.path.join(HERE, "hypotheses.json"), encoding="utf-8"))["hypotheses"]
    rows, bad, seen = [], 0, set()
    path = os.path.join(HERE, "evidence.jsonl")
    if os.path.exists(path):
        for line in open(path, encoding="utf-8"):
            line = line.strip()
            if not line:
                continue
            try:
                r = json.loads(line)
                key = (r["h"], r["url"])
                if r["dir"] not in SIGN or r["tier"] not in TIER or key in seen:
                    bad += key not in seen
                    continue
                seen.add(key)
                rows.append(r)
            except (ValueError, KeyError):
                bad += 1
    return hyps, rows, bad


def label(score, n):
    if n == 0:
        return "NO EVIDENCE"
    if score >= 2:
        return "SUPPORTED"
    if score >= 0.6:
        return "LEANING YES"
    if score <= -2:
        return "CONTRADICTED"
    if score <= -0.6:
        return "LEANING NO"
    return "CONTESTED"


def main():
    hyps, rows, bad = load()
    held = defaultdict(int)
    hp = os.path.join(HERE, "held.jsonl")
    if os.path.exists(hp):
        for line in open(hp, encoding="utf-8"):
            try:
                held[json.loads(line)["h"]] += 1
            except (ValueError, KeyError):
                pass
    by = defaultdict(list)
    for r in rows:
        by[r["h"]].append(r)
    last_pass = max((r.get("pass", "") for r in rows), default="")
    out = [f"# Claude vs Base44 ledger (generated {date.today().isoformat()} by score.py; do not hand-edit)", "",
           f"Evidence rows: {len(rows)} | rejected/duplicate lines: {bad} | latest pass: {last_pass or 'none'}", "",
           "Quality grade = net sign of PRIMARY/FIRSTHAND + VERIFIED rows only, computed for every hypothesis. Trade/scraped rows can move Status but cannot pass a kill check. FLAG = Status and quality grade point different ways (or the grade has n<3): read the grade, not the status. firsthand = Kenneth's own repo/operating data (repo: urls). Sign convention: + favors Base44 on that hypothesis, - favors Claude.", "",
           "| H | Kill-relevant | Status | Score | Quality grade | Flag | +/-/0 | New this pass | Claim |", "|---|---|---|---|---|---|---|---|---|"]
    for h in hyps:
        ev = by.get(h["id"], [])
        s = sum(SIGN[r["dir"]] * TIER[r["tier"]] * (1.0 if r.get("verified") else 0.5) for r in ev)
        cnt = {k: sum(1 for r in ev if r["dir"] == k) for k in SIGN}
        new = sum(1 for r in ev if last_pass and r.get("pass") == last_pass)
        pv = [r for r in ev if r["tier"] in GRADE_TIERS and r.get("verified")]
        ps = sum(SIGN[r["dir"]] for r in pv)
        grade = f"{label(ps, len(pv))} ({ps:+d}, n={len(pv)})"
        flag = f"HELD {held[h['id']]} (status unreliable until reviewed)" if held.get(h["id"]) else "THIN" if len(pv) < 3 else ("DISAGREE" if (s > 0.5 and ps <= 0) or (s < -0.5 and ps >= 0) else "")
        out.append(f"| {h['id']} | {'YES' if h.get('kill_relevant') else ''} | {label(s, len(ev))} | {s:+.2f} | {grade} | {flag} | "
                   f"{cnt['+']}/{cnt['-']}/{cnt['0']} | {new} | {h['claim']} |")
    out += ["", "## Latest evidence (newest pass first)", ""]
    for r in sorted(rows, key=lambda r: (r.get("pass", ""), r.get("date", "")), reverse=True)[:40]:
        v = "verified" if r.get("verified") else "unverified"
        out.append(f"- **{r['h']} {r['dir']}** ({r['tier']}, {v}, {r.get('event_date') or r['date']}): {r['claim']} [{r['url']}]({r['url']})")
    open(os.path.join(HERE, "LEDGER.md"), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
    print(f"ledger written: {len(rows)} rows, {bad} rejected")
    return 0


if __name__ == "__main__":
    sys.exit(main())
