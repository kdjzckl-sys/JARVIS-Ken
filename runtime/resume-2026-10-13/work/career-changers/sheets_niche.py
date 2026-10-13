"""Contact sheet per account for cover-frame labeling: 7 across, numbered L->R, T->B (same order as the printed list).
Reads/writes only this work dir. usage: python -I sheets_niche.py <platform>_<handle> ..."""
import json, os, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
W = os.path.dirname(os.path.abspath(__file__)); os.makedirs(os.path.join(W, "sheets"), exist_ok=True)
FONT = "C" + chr(92) + ":/Windows/Fonts/arial.ttf"   # ffmpeg filter syntax needs the drive colon escaped
for name in sys.argv[1:]:
    a = json.load(open(os.path.join(W, "raw", name + ".json"), encoding="utf-8")); h = a["handle"]
    yt = a["platform"] == "youtube"
    vs = a["videos"]
    have = [v for v in vs if os.path.exists(os.path.join(W, "thumbs", f"{h}_{v['id']}.img"))]
    print("##", name, "median", a["median_views_listed"], "listed", a["listed_n"], "covers", len(have))
    if have:
        cw, ch = (240, 180) if yt else (180, 320)
        cols = 7
        cmd = ["ffmpeg", "-y", "-loglevel", "error"]
        for v in have: cmd += ["-i", os.path.join(W, "thumbs", f"{h}_{v['id']}.img")]
        n = len(have)
        f = "".join(f"[{i}:v]scale={cw}:{ch}:force_original_aspect_ratio=decrease,pad={cw}:{ch}:(ow-iw)/2:(oh-ih)/2:black,"
                    f"drawtext=fontfile='{FONT}':text='{i + 1}':x=6:y=6:fontsize=26:fontcolor=yellow:box=1:boxcolor=black@0.7[v{i}];" for i in range(n))
        lay = "|".join(f"{(i % cols) * cw}_{(i // cols) * ch}" for i in range(n))
        f += "".join(f"[v{i}]" for i in range(n)) + (f"xstack=inputs={n}:layout={lay}:fill=black[o]" if n > 1 else "null[o]")
        r = subprocess.run(cmd + ["-filter_complex", f, "-map", "[o]", "-frames:v", "1", "-q:v", "6",
                                  os.path.join(W, "sheets", name + ".jpg")], capture_output=True, text=True, timeout=90)
        if r.stderr: print("ffmpeg:", r.stderr[:300])
    med = a["median_views_listed"] or 1
    idx = {v["id"]: i + 1 for i, v in enumerate(have)}
    for v in vs:
        cap = ((v.get("title") if yt else v.get("description")) or v.get("title") or "")
        print(idx.get(v["id"], "-"), v["id"], f"{v.get('duration')}s {(v.get('view_count') or 0) / med:.2f}x v={v.get('view_count')} "
              f"l={v.get('like_count')} c={v.get('comment_count')} rp={v.get('repost_count')} {v.get('upload_date')} {(v.get('track') or '')[:18]}",
              "|", cap[:150].replace("\n", " "))
