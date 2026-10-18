"""Claude vs Base44 learning layer: deterministic merge step (forked from opc-2026-10). Class C (no LLM, no network, stdlib only).

Folds every learning/inbox-*.jsonl that hasn't been merged yet into evidence.jsonl, then rebuilds
LEDGER.md through score.py. Guardrails:
  - schema check: every row needs h/dir/tier/claim/url, valid enums, and an h in hypotheses.json
  - dedupe on (h, url); a second clause from the same document gets a #fragment instead of being dropped
  - KILL-RELEVANT GATE: a row on a kill-relevant hypothesis (see hypotheses.json) whose direction contradicts the
    hypothesis's current sign is NOT merged automatically. It goes to held.jsonl for ANVIL / Kenneth.
  - merged.log records each inbox file merged, so a re-run is idempotent
Usage: python merge.py            (merge everything pending)
       python merge.py --dry-run  (report only)
       python merge.py --release-held "<reviewer + reason>"  (after a human-directed review: move every
         held.jsonl row into evidence.jsonl, stamped with released_by; held.jsonl is archived, not deleted)
"""
import glob, hashlib, json, os, re, subprocess, sys
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
TIER = {"firsthand": 1.0, "primary": 1.0, "trade": 0.6, "scraped": 0.3}
SIGN = {"+": 1, "-": -1, "0": 0}
DRY = "--dry-run" in sys.argv


def jl(path):
    out = []
    if os.path.exists(path):
        for line in open(path, encoding="utf-8"):
            line = line.strip()
            if line:
                try:
                    out.append(json.loads(line))
                except ValueError:
                    pass
    return out


def release(note):
    path = os.path.join(HERE, "held.jsonl")
    rows = jl(path)
    if not rows:
        print("nothing held")
        return 0
    stamp = datetime.now().astimezone().isoformat(timespec="seconds")
    with open(os.path.join(HERE, "evidence.jsonl"), "a", encoding="utf-8", newline="\n") as f:
        for r in rows:
            r["released_by"] = f"{note} ({stamp})"
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    os.replace(path, os.path.join(HERE, f"held-released-{stamp[:10]}-{len(rows)}.jsonl"))
    subprocess.run([sys.executable, os.path.join(HERE, "score.py")], check=False)
    with open(os.path.join(HERE, "runs.log"), "a", encoding="utf-8", newline="\n") as f:
        f.write(f"{stamp} release-held: {len(rows)} rows; {note}\n")
    print(f"released {len(rows)} held rows")
    return 0


def main():
    if "--release-held" in sys.argv:
        i = sys.argv.index("--release-held")
        if i + 1 >= len(sys.argv) or len(sys.argv[i + 1]) < 10:
            print("--release-held needs a reviewer/reason note"); return 2
        return release(sys.argv[i + 1])
    hyps = {h["id"]: h for h in json.load(open(os.path.join(HERE, "hypotheses.json"), encoding="utf-8"))["hypotheses"]}
    ev = jl(os.path.join(HERE, "evidence.jsonl"))
    seen = {(r["h"], r["url"]) for r in ev if "h" in r and "url" in r}
    score = {}
    for r in ev:
        if r.get("h") in hyps and r.get("dir") in SIGN and r.get("tier") in TIER:
            score[r["h"]] = score.get(r["h"], 0) + SIGN[r["dir"]] * TIER[r["tier"]] * (1.0 if r.get("verified") else 0.5)
    merged_log = os.path.join(HERE, "merged.log")
    done = set(l.strip() for l in open(merged_log, encoding="utf-8")) if os.path.exists(merged_log) else set()

    added, held, rejected, files = [], [], 0, []
    for path in sorted(glob.glob(os.path.join(HERE, "inbox-*.jsonl"))):
        name = os.path.basename(path)
        if name in done:
            continue
        files.append(name)
        for r in jl(path):
            ok = (isinstance(r, dict) and r.get("h") in hyps and r.get("dir") in SIGN and r.get("tier") in TIER
                  and isinstance(r.get("claim"), str) and len(r["claim"]) > 10
                  and isinstance(r.get("url"), str) and r["url"].startswith(("http", "repo:")))
            if not ok:
                rejected += 1
                continue
            key = (r["h"], r["url"])
            if key in seen:
                m = re.search(r"(?:sec|§|clause|item|section)\s*([\w.]+)", r["claim"], re.I)
                # fork fix 2026-10-15: a distinct claim from the same document is evidence, not a duplicate.
                # Fall back to a claim-hash fragment; an identical claim hashes the same and is still rejected.
                frag = m.group(1) if m else "c" + hashlib.sha1(r["claim"].encode("utf-8")).hexdigest()[:8]
                r["url"] = r["url"].split("#")[0] + "#" + frag
                key = (r["h"], r["url"])
                if key in seen:
                    rejected += 1
                    continue
            cur = score.get(r["h"], 0)
            if hyps[r["h"]].get("kill_relevant") and r["dir"] != "0" and cur != 0 and SIGN[r["dir"]] * cur < 0:
                r["held_reason"] = f"contradicts kill-relevant {r['h']} (current score {cur:+.2f})"
                held.append(r)
            else:
                added.append(r)
            seen.add(key)

    stamp = datetime.now().astimezone().isoformat(timespec="seconds")
    summary = f"{stamp} merge: files={files or 'none'} added={len(added)} held={len(held)} rejected={rejected}"
    if DRY:
        print("[dry-run] " + summary)
        return 0
    with open(os.path.join(HERE, "evidence.jsonl"), "a", encoding="utf-8", newline="\n") as f:
        for r in added:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    if held:
        with open(os.path.join(HERE, "held.jsonl"), "a", encoding="utf-8", newline="\n") as f:
            for r in held:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
    with open(merged_log, "a", encoding="utf-8", newline="\n") as f:
        for n in files:
            f.write(n + "\n")
    subprocess.run([sys.executable, os.path.join(HERE, "score.py")], check=False)
    with open(os.path.join(HERE, "runs.log"), "a", encoding="utf-8", newline="\n") as f:
        f.write(summary + "\n")
    print(summary)
    return 0


if __name__ == "__main__":
    sys.exit(main())
