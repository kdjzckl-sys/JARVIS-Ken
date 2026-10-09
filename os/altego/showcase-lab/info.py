"""Labeling helper: print the facts next to each contact sheet (python info.py [account] [--unlabeled])."""
import json, glob, os, sys
S = os.path.dirname(os.path.abspath(__file__))
sys.stdout.reconfigure(encoding="utf-8")
lab = json.load(open(os.path.join(S, "labels.json"), encoding="utf-8")) if os.path.exists(os.path.join(S, "labels.json")) else {}
ex = {json.loads(l)["id"]: json.loads(l) for l in open(os.path.join(S, "extract.jsonl"), encoding="utf-8") if l.strip()}
for fn in sorted(glob.glob(os.path.join(S, "raw", "*.json"))):
    a = json.load(open(fn, encoding="utf-8"))
    if len(sys.argv) > 1 and not sys.argv[1].startswith("--") and a["handle"] != sys.argv[1]: continue
    for v in a["videos"]:
        e = ex.get(v["id"])
        if not e or e.get("status") != "ok": continue
        if "--unlabeled" in sys.argv and v["id"] in lab: continue
        cap = (v.get("title") if a["platform"] == "youtube" else v.get("description")) or ""
        print(f"{a['handle']} {v['id']} views={v.get('view_count')} reach={round((v.get('view_count') or 0)/a['median_views_listed'],2)} "
              f"dur={e['duration_s']} hard={e['hard_cuts'][:10]} soft={e['soft_transitions'][:8]} shotmed={e['shot_median_s']} "
              f"Y={e['yavg']} wps={e.get('speech_wps')} | cap: {cap[:110]!r} | asr: {(e.get('asr_text') or '')[:120]!r}")
