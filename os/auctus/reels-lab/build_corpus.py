"""Merge raw/*.json (yt-dlp public metadata) + raw/*.captions.json + labels/*.json -> corpus.jsonl.
Adapted from os/altego/startup-reels-lab/build_corpus.py (untouched). Idempotent: rewrites the whole file.
Label row = [face, hook_type, hook_text, format, on_screen_text, shows_product_ui, cta_seen,
             screen_recording, client_proof, niche_callout, notes, (opt) founder_on_camera override]
Derived here, deterministically: number_in_hook (regex on hook_text), cta (regex on the caption, else what the
labeller saw on the cover), format = carousel when TikTok metadata shows a photo-mode post.
usage: py -I build_corpus.py corpus.jsonl"""
import json, glob, os, re, sys
BS = chr(92)  # backslash, built at runtime so shell patching can't collapse it
# "one" is left out on purpose: it is a pronoun far more often than a figure in hooks ("the one tool", "no one")
NUMW = ("two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|fifteen|twenty|thirty|forty|fifty|sixty|seventy|eighty|"
        "ninety|hundred|thousand|million|billion|dozen|half|double|triple|twice")
YEAR = re.compile(BS + "b(19|20)" + BS + "d" + BS + "d" + BS + "b")
# Version and episode numbers are names, not figures: "GPT-6", "Fable 5.1", "Kimi K3", "Opus 4.8", "Part 3", "Day 1"
NAMENUM = re.compile(BS + "b(gpt|opus|fable|sonnet|haiku|claude|kimi|k|gemini|aleph|llama|qwen|grok|image|model|v|ep|episode|part|day|week|version|mythos)"
                     "[ -]?" + BS + "d+(" + BS + "." + BS + "d+)?" + BS + "b", re.I)
NUM = re.compile("[0-9$%]|" + BS + "b(" + NUMW + ")" + BS + "b", re.I)
def number_in(text):
    """True if the hook carries a figure: a digit, $, %, or a spelled-out quantity.
    A bare year, a model version or an episode number does not count."""
    if not text: return None
    return bool(NUM.search(NAMENUM.sub(" ", YEAR.sub(" ", text))))
QUOTES = "\"'“”‘’"
KEYWORD = "([" + QUOTES + "][^" + QUOTES + "]{2,24}[" + QUOTES + "]|" + BS + "b[A-Z0-9]{3,}" + BS + "b)"
COMMENT = re.compile(BS + "b[Cc]omment(ing)?" + BS + "b[^.\n]{0,25}?" + KEYWORD)
DM = re.compile(BS + "b(dm|DM|Dm|message|Message)" + BS + "b[^.\n]{0,15}?" + KEYWORD)
LINK = re.compile("link in (my |the )?bio|in my bio|link below|linktr" + BS + ".ee|https?://|bit" + BS + ".ly", re.I)
FOLLOW = re.compile(BS + "bfollow (me|us|@|for)", re.I)
def cta_of(caption, seen):
    """Caption CTA, strongest first. Falls back to what the labeller saw on the cover. Spoken end-CTAs are not visible."""
    c = caption or ""
    if COMMENT.search(c): return "comment_keyword"
    if DM.search(c): return "dm_keyword"
    if LINK.search(c): return "link_or_bio"
    if FOLLOW.search(c): return "follow"
    return seen if seen and seen != "none" else "none"
S = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(S, sys.argv[1] if len(sys.argv) > 1 else "corpus.jsonl")
PEOPLE_FMT = {"talking_head", "interview_street", "skit", "podcast_clip", "before_after", "green_screen", "stage_clip"}
NO_FACE_FMT = {"faceless_broll", "motion_graphic", "meme", "list_graphic", "screen_demo", "carousel"}
EXCLUDE = set(json.load(open(os.path.join(S, "excluded.json"), encoding="utf-8"))) if os.path.exists(os.path.join(S, "excluded.json")) else set()
ORIGINAL = ("original", "sonido original", "som original", "suono originale", "son original")
rows = []
for lf in sorted(glob.glob(os.path.join(S, "labels", "*_*.json"))):
    key = os.path.basename(lf)[:-5]
    rawp = os.path.join(S, "raw", key + ".json")
    if key in EXCLUDE or not os.path.exists(rawp): continue
    lab = json.load(open(lf, encoding="utf-8")); acct = json.load(open(rawp, encoding="utf-8"))
    cp = rawp[:-5] + ".captions.json"; caps = json.load(open(cp, encoding="utf-8")) if os.path.exists(cp) else {}
    for v in acct["videos"]:
        L = lab["rows"].get(v["id"])
        if not L: continue
        face, hook_type, hook_text, fmt, ost, ui, cta_seen, screen, proof, niche, notes, *ov = L
        cap0 = caps.get(v["id"]) or {}
        if cap0.get("photo"): fmt = "carousel"
        caption = v.get("title") if acct["platform"] == "youtube" else v.get("description")
        cta = cta_of(caption, cta_seen); num = number_in(hook_text)
        if face is None:
            face = True if fmt in PEOPLE_FMT else (False if fmt in NO_FACE_FMT else None)
        if ov: founder = ov[0]
        elif lab["account_type"] in ("founder_personal", "founder_creator"): founder = bool(face) if face is not None else None
        elif lab["account_type"] == "faceless_brand": founder = False
        else: founder = None  # brand account with more than one person on screen: not confirmable from the cover
        track = (v.get("track") or "").lower()
        trend = None if acct["platform"] == "youtube" else (None if not track else not any(o in track for o in ORIGINAL))
        cap = caps.get(v["id"]) or {}
        rows.append({
            "account": acct["handle"], "platform": acct["platform"], "account_type": lab["account_type"],
            "audience": lab["audience"], "category": lab["category"],
            "followers": acct.get("followers") or v.get("channel_follower_count"),
            "id": v["id"], "url": v.get("url"), "date": v.get("upload_date"), "age_days": v.get("age_days"),
            "views": v.get("view_count"), "likes": v.get("like_count"), "comments": v.get("comment_count"),
            "repost_count": v.get("repost_count"), "save_count": v.get("save_count"), "duration_s": v.get("duration"),
            "caption": caption, "photo_post": cap0.get("photo"),
            "spoken_open": cap.get("head"), "spoken_words": cap.get("words"),
            "audio": f"{v.get('track')} / {v.get('artist')}" if v.get("track") else None, "trend_audio": trend,
            "founder_on_camera": founder, "face_in_first_second": face, "hook_type": hook_type, "hook_text": hook_text,
            "format": fmt, "on_screen_text": ost, "shows_product_ui": ui, "cta": cta,
            "number_in_hook": num, "screen_recording": screen, "client_proof": proof, "niche_callout": niche,
            "account_median_views_listed": acct.get("median_views_listed"), "account_listed_n": acct.get("listed_n"),
            "label_basis": "cover frame (thumbnail) + caption + opening auto-caption words where available; not a full watch",
            "metrics_source": "yt-dlp public metadata " + acct.get("collected", ""), "notes": notes})
with open(OUT, "w", encoding="utf-8") as f:
    for r in rows: f.write(json.dumps(r, ensure_ascii=False) + "\n")
print(len(rows), "rows,", len({r["account"] for r in rows}), "accounts ->", OUT)
