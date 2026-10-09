"""Contact sheet of an account's cover thumbnails (4 across), numbered left-to-right, top-to-bottom, for hand labeling.
usage: python -I sheets.py <platform>_<handle> ... ; prints the numbered metadata and writes sheets/<name>.jpg"""
import json, os, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
S = os.path.dirname(os.path.abspath(__file__)); os.makedirs(os.path.join(S, "sheets"), exist_ok=True)
for name in sys.argv[1:]:
    a = json.load(open(os.path.join(S, "raw", name + ".json"), encoding="utf-8")); h = a["handle"]
    vs = [v for v in a["videos"] if os.path.exists(os.path.join(S, "thumbs", f"{h}_{v['id']}.img"))]
    cmd = ["ffmpeg", "-y", "-loglevel", "error"]
    for v in vs: cmd += ["-i", os.path.join(S, "thumbs", f"{h}_{v['id']}.img")]
    n = len(vs); cols = 4; rows = (n + cols - 1) // cols
    f = "".join(f"[{i}:v]scale=270:480:force_original_aspect_ratio=decrease,pad=270:480:(ow-iw)/2:(oh-ih)/2:black[v{i}];" for i in range(n))
    lay = "|".join(f"{(i%cols)*270}_{(i//cols)*480}" for i in range(n))
    f += "".join(f"[v{i}]" for i in range(n)) + f"xstack=inputs={n}:layout={lay}[o]"
    r = subprocess.run(cmd + ["-filter_complex", f, "-map", "[o]", "-frames:v", "1", "-q:v", "4", os.path.join(S, "sheets", name + ".jpg")], capture_output=True, text=True)
    print("##", name, a.get("followers"), "median", a["median_views_listed"], r.stderr[:200])
    for i, v in enumerate(vs, 1):
        print(i, v["id"], f"{v.get('duration')}s views={v.get('view_count')} likes={v.get('like_count')} rp={v.get('repost_count')}", "|", (v.get("description") or v.get("title") or "")[:140].replace("\n", " "), "|", (v.get("track") or "")[:30])
