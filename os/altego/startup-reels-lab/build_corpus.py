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
rows = []
for lf in sorted(glob.glob(os.path.join(S, "labels", "*.json"))):
    lab = json.load(open(lf, encoding="utf-8"))
    h = os.path.basename(lf)[:-5]
    rf = [p for p in glob.glob(os.path.join(S, "raw", f"*_{h}.json"))]
    if not rf: continue
    acct = json.load(open(rf[0], encoding="utf-8"))
    for v in acct["videos"]:
        L = lab["rows"].get(v["id"])
        if not L: continue
        face, hook_type, hook_text, fmt, ost, ui, cta, notes = L
        ui = UI_FIX.get(v["id"], ui)
        if face is None:
            face = True if fmt in PEOPLE_FMT else (False if fmt in {"faceless_broll", "motion_graphic", "meme", "list_graphic", "screen_demo"} else None)
        if v["id"] in FOUNDER: founder = FOUNDER[v["id"]]
        elif lab["account_type"] == "founder_personal": founder = bool(face)
        elif lab["account_type"] == "faceless_brand": founder = False
        else: founder = None  # founder-led brand / creator where identity on cover not confirmable
        track = (v.get("track") or "")
        trend = None if acct["platform"] == "youtube" else not ("original" in track.lower() or "sonido original" in track.lower() or "suono originale" in track.lower() or "suara asli" in track.lower() or "оригинальный" in track.lower() or "الصوت الأصلي" in track or "som original" in track.lower())
        rows.append({
            "account": h, "platform": acct["platform"], "account_type": lab["account_type"], "category": lab["category"],
            "followers": acct.get("followers") or v.get("channel_follower_count"),
            "id": v["id"], "url": v.get("url") or v.get("webpage_url"), "date": v.get("upload_date"),
            "views": v.get("view_count"), "likes": v.get("like_count"), "comments": v.get("comment_count"),
            "duration_s": v.get("duration"), "caption": (v.get("title") if acct["platform"] == "youtube" else v.get("description")),
            "audio": f"{v.get('track')} / {v.get('artist')}" if v.get("track") else None, "trend_audio": trend,
            "founder_on_camera": founder, "face_in_first_second": face, "hook_type": hook_type, "hook_text": hook_text,
            "format": fmt, "on_screen_text": ost, "shows_product_ui": ui, "cta": cta,
            "account_median_views_listed": acct.get("median_views_listed"), "account_listed_n": acct.get("listed_n"),
            "label_basis": "cover frame (thumbnail) + caption; not full-video watch", "metrics_source": "yt-dlp public metadata 2026-10-07",
            "notes": notes})
with open(OUT, "w", encoding="utf-8") as f:
    for r in rows: f.write(json.dumps(r, ensure_ascii=False) + "\n")
print(len(rows), "rows,", len({r["account"] for r in rows}), "accounts ->", OUT)
