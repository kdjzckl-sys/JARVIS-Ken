"""Score the career-changer niche corpus with the startup-reels lab's OWN functions (imported, not copied), so the
numbers are comparable to os/altego/startup-reels-lab/hypotheses.md. Writes nothing into the lab directory.

Inputs : raw/<platform>_<handle>.json (collect_niche.py) + labels.json (hand labels from cover sheet + caption)
Output : stdout (tables) + niche_results.json in this work dir.
Label row = [face_on_cover, hook_type, hook_text, format, on_screen_text, cta, notes, (optional) creator_on_camera]
"""
import json, os, glob, sys, importlib.util, statistics as st
sys.stdout.reconfigure(encoding="utf-8")
W = os.path.dirname(os.path.abspath(__file__))
LAB = os.path.abspath(os.path.join(W, "..", "..", "..", "..", "os", "altego", "startup-reels-lab", "analyze.py"))
spec = importlib.util.spec_from_file_location("lab_analyze", LAB); A = importlib.util.module_from_spec(spec); spec.loader.exec_module(A)

LAB_ACCT = json.load(open(os.path.join(W, "accounts.json"), encoding="utf-8"))   # handle -> {account_type, category}
labels = {}
for _lf in sorted(glob.glob(os.path.join(W, "labels", "*.json"))):
    labels.update(json.load(open(_lf, encoding="utf-8")))
PEOPLE_FMT = {"talking_head", "interview_street", "skit", "podcast_clip", "before_after", "green_screen"}
AGED_OUT = []
import re as _re
def angle_of(notes):
    m = _re.search(r"angle=([a-z_]+)", notes or "")
    return m.group(1) if m else None

rows = []
for p in sorted(glob.glob(os.path.join(W, "raw", "*.json"))):
    a = json.load(open(p, encoding="utf-8")); h = a["handle"]; meta = LAB_ACCT.get(h, {})
    for v in a["videos"]:
        L = labels.get(v["id"])
        if not L: continue
        face, hook_type, hook_text, fmt, ost, cta, notes, *ov = L
        # posts under 72h old at collection have not finished distributing: excluded from scoring (lab sampler does not do this)
        up, col = v.get("upload_date"), (a.get("collected") or "").replace("-", "")
        import datetime as _dt
        _d = lambda s: _dt.date(int(s[:4]), int(s[4:6]), int(s[6:8]))
        if up and col and len(str(up)) == 8 and (_d(col) - _d(str(up))).days < 3:
            AGED_OUT.append((h, v["id"], v.get("view_count"))); continue
        atype = meta.get("account_type", "founder_creator")
        if ov: on_cam = ov[0]
        elif atype in ("founder_personal", "founder_creator"): on_cam = bool(face)
        else: on_cam = None
        track = (v.get("track") or "")
        trend = None if a["platform"] == "youtube" else not ("original" in track.lower())
        if a["platform"] == "tiktok" and not track: trend = None
        rows.append({"account": h, "platform": a["platform"], "account_type": atype, "category": meta.get("category"),
                     "id": v["id"], "url": v.get("url"), "date": v.get("upload_date"), "views": v.get("view_count"),
                     "likes": v.get("like_count"), "comments": v.get("comment_count"), "repost_count": v.get("repost_count"),
                     "duration_s": v.get("duration"), "caption": (v.get("title") if a["platform"] == "youtube" else v.get("description")),
                     "audio": track or None, "trend_audio": trend, "founder_on_camera": on_cam, "face_in_first_second": face,
                     "hook_type": hook_type, "hook_text": hook_text, "format": fmt, "on_screen_text": ost, "shows_product_ui": False,
                     "cta": cta, "account_median_views_listed": a.get("median_views_listed"), "notes": notes,
                     "angle": angle_of(notes)})

scored = A.score(rows)
print(f"{len(scored)} rows scored, {len({r['account'] for r in scored})} accounts")
TESTS = [c for c in A.CLAIMS if c[0] in {"H01", "H01c", "H12", "H17", "H14", "H18", "H03", "H07", "H08", "H10", "H11", "H04", "H04c", "H05c", "H20", "H19", "H02"}]
res = []
for cid, f, v, sign, text in TESTS:
    e = A.evaluate(scored, f, v, sign)
    res.append({"id": cid, "claim": text, **e})
    eff = e.get("effect") or {}
    print(f"{cid:5} n={e['n']:3} ({e['n_accounts']} accts) rest={e['n_rest']:3} cell={eff.get('cell_median_ratio')}x rest={eff.get('rest_median_ratio')}x "
          f"brk {eff.get('cell_breakout')} vs {eff.get('rest_breakout')} P={e.get('P')} -> {e['status']} | {text}")
for cid, f, v, sign, text in A.SHARE_CLAIMS:
    e = A.evaluate(scored, f, v, sign, "share_rate")
    res.append({"id": cid, "claim": text, **e})
    print(f"{cid:5} n={e['n']:3} ({e['n_accounts']} accts) {e.get('effect')} P={e.get('P')} -> {e['status']}")

# hook-type and format tables (descriptive)
def table(key):
    by = {}
    for r in scored: by.setdefault(r.get(key), []).append(r)
    print(f"\n## by {key}")
    for k, rs in sorted(by.items(), key=lambda kv: -len(kv[1])):
        lr = [r["like_rate"] for r in rs if r.get("like_rate") is not None]
        print(f"{str(k):18} n={len(rs):3} accts={len({r['account'] for r in rs}):2} median={A.med([r['ratio'] for r in rs]):.2f}x "
              f"breakout={A.sh(rs):.0%} like_rate={st.median(lr) if lr else 0:.2%}")
print(f"aged out (<72h at collection, not scored): {len(AGED_OUT)}")
for k in ("hook_type", "angle", "format", "duration", "founder_on_camera", "trend_audio", "account"): table(k)
# niche-only claims on the angle tag (same evaluate(), same thresholds)
for cid, v, sign, text in [("N01", "money", +1, "Money / pay-reveal angle beats the account's normal"),
                           ("N02", "story", +1, "Personal career-story angle beats the account's normal"),
                           ("N03", "tactic", -1, "Plain job-search tactic angle lags the account's normal"),
                           ("N04", "identity", +1, "Identity angle (who you are -> what work fits) beats the account's normal")]:
    e = A.evaluate(scored, "angle", v, sign)
    res.append({"id": cid, "claim": text, **e}); eff = e.get("effect") or {}
    print(f"{cid:5} n={e['n']:3} ({e['n_accounts']} accts) cell={eff.get('cell_median_ratio')}x rest={eff.get('rest_median_ratio')}x "
          f"brk {eff.get('cell_breakout')} vs {eff.get('rest_breakout')} P={e.get('P')} -> {e['status']} | {text}")
json.dump({"rows": scored, "claims": res}, open(os.path.join(W, "niche_results.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
