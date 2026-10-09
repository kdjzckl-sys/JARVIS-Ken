"""Merge scratchpad raw/*.json (yt-dlp metadata) + labels/*.json (cover-frame labels) -> lab corpus.jsonl.
Label row = [face_in_first_second, hook_type, hook_text, format, on_screen_text, shows_product_ui, cta, notes].
Idempotent: rewrites the whole file from whatever accounts are labeled so far."""
import json, glob, os, sys
S = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1]
# shows_product_ui fixes: I mis-used index 5 as founder-on-camera on two accounts
UI_FIX = {"ovLAIhbk3ek": False, "HKZbGNRyaw8": False, "C64tVVgquhc": False}
# founder_on_camera, confirmed from cover frame + account identity; anything absent -> derived below
FOUNDER = {"ovLAIhbk3ek": True, "HKZbGNRyaw8": True, "hX7D1pMOEzw": True, "C64tVVgquhc": True, "y0c1W01YbP4": True}
PEOPLE_FMT = {"talking_head", "interview_street", "skit", "podcast_clip", "before_after"}
# Idempotent merge: rows already in corpus.jsonl for accounts that have NO raw/ file (the original 12, whose raw
# metadata was not kept) are carried over untouched; accounts with raw + labels are rebuilt from those.
_prev = []
if os.path.exists(OUT):
    _prev = [json.loads(l) for l in open(OUT, encoding="utf-8") if l.strip()]
# labels/<platform>_<handle>.json pairs with raw/<platform>_<handle>.json (case-insensitive FS: tiktok aliabdaal != youtube AliAbdaal)
_pairs = [(os.path.basename(p)[:-5], p) for p in sorted(glob.glob(os.path.join(S, "labels", "*_*.json")))
          if os.path.exists(os.path.join(S, "raw", os.path.basename(p)))]
_lower = {}
for key, _ in _pairs: _lower.setdefault(key.split("_", 1)[1].lower(), []).append(key)
EXCLUDE = set(json.load(open(os.path.join(S, "excluded.json"), encoding="utf-8"))) if os.path.exists(os.path.join(S, "excluded.json")) else set()
def account_name(key):
    plat, h = key.split("_", 1)
    return h + "@yt" if plat == "youtube" and len(_lower[h.lower()]) > 1 else h
_rebuilt = {account_name(k) for k, _ in _pairs}
rows = [r for r in _prev if r["account"] not in _rebuilt]
for key, lf in _pairs:
    if key in EXCLUDE: continue
    lab = json.load(open(lf, encoding="utf-8"))
    h = account_name(key)
    acct = json.load(open(os.path.join(S, "raw", key + ".json"), encoding="utf-8"))
    for v in acct["videos"]:
        L = lab["rows"].get(v["id"])
        if not L: continue
        face, hook_type, hook_text, fmt, ost, ui, cta, notes, *_ov = L   # optional 9th = founder_on_camera override (guest on screen)
        ui = UI_FIX.get(v["id"], ui)
        if face is None:
            face = True if fmt in PEOPLE_FMT else (False if fmt in {"faceless_broll", "motion_graphic", "meme", "list_graphic", "screen_demo"} else None)
        if _ov: founder = _ov[0]
        elif v["id"] in FOUNDER: founder = FOUNDER[v["id"]]
        elif lab["account_type"] in ("founder_personal", "founder_creator"): founder = bool(face)
        elif lab["account_type"] == "faceless_brand": founder = False
        else: founder = None  # founder-led brand / creator where identity on cover not confirmable
        track = (v.get("track") or "")
        trend = None if acct["platform"] == "youtube" else not ("original" in track.lower() or "sonido original" in track.lower() or "suono originale" in track.lower() or "suara asli" in track.lower() or "оригинальный" in track.lower() or "الصوت الأصلي" in track or "som original" in track.lower())
        rows.append({
            "account": h, "platform": acct["platform"], "account_type": lab["account_type"], "category": lab["category"],
            "followers": acct.get("followers") or v.get("channel_follower_count"),
            "id": v["id"], "url": v.get("url") or v.get("webpage_url"), "date": v.get("upload_date"),
            "views": v.get("view_count"), "likes": v.get("like_count"), "comments": v.get("comment_count"), "repost_count": v.get("repost_count"),
            "duration_s": v.get("duration"), "caption": (v.get("title") if acct["platform"] == "youtube" else v.get("description")),
            "audio": f"{v.get('track')} / {v.get('artist')}" if v.get("track") else None, "trend_audio": trend,
            "founder_on_camera": founder, "face_in_first_second": face, "hook_type": hook_type, "hook_text": hook_text,
            "format": fmt, "on_screen_text": ost, "shows_product_ui": ui, "cta": cta,
            "account_median_views_listed": acct.get("median_views_listed"), "account_listed_n": acct.get("listed_n"),
            "label_basis": "cover frame (thumbnail) + caption; not full-video watch", "metrics_source": "yt-dlp public metadata " + (acct.get("collected") or "2026-10-07"),
            "notes": notes})
with open(OUT, "w", encoding="utf-8") as f:
    for r in rows: f.write(json.dumps(r, ensure_ascii=False) + "\n")
print(len(rows), "rows,", len({r["account"] for r in rows}), "accounts ->", OUT)
