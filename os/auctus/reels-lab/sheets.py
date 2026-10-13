"""Contact sheets of an account's cover frames for hand labelling. Adapted from the Alt. Ego lab's sheets.py.
12 covers per sheet (6 across, 2 down), numbered left-to-right, top-to-bottom, continuing across sheets.
BLIND by design: prints caption, duration and the opening caption words, NOT views, likes or ratios,
so the labeller can't see which posts won while labelling.
usage: py -I sheets.py <platform>_<handle> ... ; writes sheets/<name>_<k>.jpg"""
import json, os, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
S = os.path.dirname(os.path.abspath(__file__)); os.makedirs(os.path.join(S, "sheets"), exist_ok=True)
W, H, COLS, PER = 240, 427, 6, 12
for name in sys.argv[1:]:
    a = json.load(open(os.path.join(S, "raw", name + ".json"), encoding="utf-8")); h = a["handle"]
    cp = os.path.join(S, "raw", name + ".captions.json")
    caps = json.load(open(cp, encoding="utf-8")) if os.path.exists(cp) else {}
    vs = [v for v in a["videos"] if os.path.exists(os.path.join(S, "thumbs", f"{h}_{v['id']}.img")) and os.path.getsize(os.path.join(S, "thumbs", f"{h}_{v['id']}.img")) > 0]
    print("##", name, "followers", a.get("followers"), "posts", len(vs), "range", a.get("date_range"))
    for k in range(0, len(vs), PER):
        chunk = vs[k:k + PER]; n = len(chunk)
        cmd = ["ffmpeg", "-y", "-loglevel", "error"]
        for v in chunk: cmd += ["-i", os.path.join(S, "thumbs", f"{h}_{v['id']}.img")]
        f = "".join(f"[{i}:v]scale={W-4}:{H-4}:force_original_aspect_ratio=decrease,setsar=1,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:black[v{i}];" for i in range(n))
        if n == 1:
            f = f.rstrip(";"); f = f.replace("[v0]", "[o]")
        else:
            lay = "|".join(f"{(i % COLS) * W}_{(i // COLS) * H}" for i in range(n))
            f += "".join(f"[v{i}]" for i in range(n)) + f"xstack=inputs={n}:layout={lay}:fill=black[o]"
        out = os.path.join(S, "sheets", f"{name}_{k // PER + 1}.jpg")
        r = subprocess.run(cmd + ["-filter_complex", f, "-map", "[o]", "-frames:v", "1", "-q:v", "3", out], capture_output=True, text=True)
        print(f"-- sheet {out} {r.stderr[:200]}")
        for i, v in enumerate(chunk, k + 1):
            cap = (v.get("description") or v.get("title") or "")[:220].replace("\n", " ")
            spoken = (caps.get(v["id"]) or {}).get("head", "")[:260]
            print(f"{i} {v['id']} {v.get('duration')}s | CAP: {cap} | SAID: {spoken}")
