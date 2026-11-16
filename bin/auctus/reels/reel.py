"""Auctus reel renderer: a reel spec (JSON) in, a 1080x1920 Instagram Reel out.

Deterministic. The only model call is the TTS voice. Four stages, run in order:
  vo      voice each scene on the house "host" talk voice (vo.mjs -> ai-baby-reels TTS vendor, read-only)
  check   transcribe every VO clip on-box (faster-whisper base.en) and compare it with the script.
          Catches the TTS defects seen 11-12 (a line read twice, "Keel" heard as "kill").
  frames  compose one 1080x1920 PNG per shot from REAL screens (Playwright), plus a contact sheet
  build   ffmpeg: slow push per shot, short crossfades, captions timed to the actual speech,
          VO + quiet bed, loudness to -14 LUFS, then a full-decode check

Usage:
  py -3.14 bin/auctus/reels/reel.py <spec.json>                 # all four stages
  py -3.14 bin/auctus/reels/reel.py <spec.json> frames build    # some stages
  py -3.14 bin/auctus/reels/reel.py <spec.json> vo --redo 2     # re-voice scene 2
Flags: --force (build even if check failed), --redo n,n (vo stage), --min-free-mb N (RAM floor, default 1000)

Output: os/auctus/content/reels-lab/renders/<id>/  reel.mp4, cover.png, sheet.png, post.txt, report.json
Spec format: bin/auctus/reels/SPEC.md. Nothing here posts anything. Kenneth posts every reel by hand.
"""
import argparse
import ctypes
import difflib
import html
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
LAB = ROOT / "os/auctus/content/reels-lab"
RENDERS = LAB / "renders"
FONTS = ROOT / "jarvis-reels/public/fonts"
BED = ROOT / "jarvis-reels/public/audio/auctus-bed.mp3"
ASR_PY = ROOT / "jarvis-voice/.venv/Scripts/python.exe"
CALENDLY = "https://calendly.com/kenneth-lionel73/free-20-minute-call"

W, H, FPS = 1080, 1920, 30
WIN_X, WIN_W = 90, 900            # screen window, left edge and width
WIN_TOP, WIN_MAX_H = 560, 690     # window lives in y 560..1250
CAP_Y = 1330                      # caption box centre: under the window, above the IG caption overlay (~1450+)
LEAD, GAP, TAIL, XF = 0.25, 0.30, 1.6, 0.25
PUSH = 0.02                       # slow push-in per shot (2%)
ID_RE = re.compile(r"^[a-z0-9][a-z0-9-]{2,64}$")
# v2 (2026-11-14, from runs/2026-11-13-watch/renderer-v2.md): box = highlight hop, cut = how a shot is entered,
# zoom = punch-in on a 3x window layer. Every field is optional; a spec without them renders byte for byte as v1.
CUTS = {"fade": ("fade", XF), "whip": ("smoothleft", 0.2), "hard": (None, 0.0)}
K = 3                             # zoom layer resolution, x the window
EASE = {"linear": "{p}", "inout": "(1-cos(PI*{p}))/2", "out": "(1-pow(1-{p},3))", "in": "pow({p},3)"}
CARDS = ("end", "text", "stat", "quote")
# v3 (2026-11-14, Kenneth: "it should feel like someone is using it"): use shots record a live page at phone size,
# driven by a visible finger timed to the VO (use.py). Layout: a phone screen 774 x 972 at x 153, y 270.
USE_KINDS = ("tap", "type", "drag", "point", "scroll", "hide")
# Kenneth 2026-11-15: "make it a rule for Fable 5.2 to be used to the reels in house generation".
# Every in-house reel spec (concept, script, VO lines, captions) is written by Fable 5.2.
# Batches written before the rule are exempt; any other spec fails validate without it.
REEL_AUTHOR_MODEL = "claude-fable-5-2"
LEGACY_BATCHES = {"b0", "w1", "m1", "u1"}
USE_X, USE_Y, USE_TOP = 153, 270, 205
_USE = None


def use_mod():
    """use.py, loaded by path (reel.py also runs under -I, where its own folder is not on sys.path)."""
    global _USE
    if _USE is None:
        import importlib.util
        s = importlib.util.spec_from_file_location("reel_use", Path(__file__).resolve().parent / "use.py")
        _USE = importlib.util.module_from_spec(s)
        s.loader.exec_module(_USE)
    return _USE


# ---------------------------------------------------------------- helpers
def free_mb() -> int:
    class MS(ctypes.Structure):
        _fields_ = [("dwLength", ctypes.c_ulong), ("dwMemoryLoad", ctypes.c_ulong),
                    ("ullTotalPhys", ctypes.c_ulonglong), ("ullAvailPhys", ctypes.c_ulonglong),
                    ("ullTotalPageFile", ctypes.c_ulonglong), ("ullAvailPageFile", ctypes.c_ulonglong),
                    ("ullTotalVirtual", ctypes.c_ulonglong), ("ullAvailVirtual", ctypes.c_ulonglong),
                    ("ullAvailExtendedVirtual", ctypes.c_ulonglong)]
    m = MS()
    m.dwLength = ctypes.sizeof(MS)
    ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
    return int(m.ullAvailPhys // (1024 * 1024))


def gate(stage, floor):
    mb = free_mb()
    if mb < floor:
        raise SystemExit(f"{stage}: {mb} MB free RAM is under the {floor} MB floor. Not starting. Close something and rerun.")
    return mb


def run(cmd, cwd=None, quiet=True):
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, encoding="utf-8",
                       errors="replace", cwd=cwd)
    if r.returncode != 0:
        print((r.stdout or "")[-1500:])
        print((r.stderr or "")[-3000:])
        raise SystemExit(f"failed: {' '.join(str(c) for c in cmd[:5])} ...")
    if not quiet and r.stdout:
        print(r.stdout.rstrip())
    return r


def dur(p) -> float:
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).stdout.strip())


def rp(p) -> Path:
    q = Path(os.path.expandvars(str(p)))
    return q if q.is_absolute() else ROOT / q


NUMS = {"zero": "0", "one": "1", "two": "2", "three": "3", "four": "4", "five": "5", "six": "6", "seven": "7",
        "eight": "8", "nine": "9", "ten": "10", "eleven": "11", "twelve": "12", "thirteen": "13", "fourteen": "14",
        "fifteen": "15", "sixteen": "16", "seventeen": "17", "eighteen": "18", "nineteen": "19", "twenty": "20",
        "thirty": "30", "forty": "40", "fifty": "50", "sixty": "60", "seventy": "70", "eighty": "80", "ninety": "90",
        "hundred": "100"}


def norm(w: str) -> str:
    """One comparable token: lowercase alphanumerics, number words as digits (ASR writes 12, scripts say twelve)."""
    x = re.sub(r"[^a-z0-9]", "", w.lower())
    return NUMS.get(x, x)


# Words whose loss flips the meaning or the ask. Missing any of these fails the check outright.
CRITICAL = {"free", "keel", "keels", "auctus", "not", "never", "cant", "wont", "dont", "only", "no", "nothing"}


def toks(text: str):
    """Tokens for script-vs-transcript comparison: hyphens split ("twenty-minute" == "20 minute")."""
    text = re.sub(r"(\d)\s*,\s*(?=\d{3}\b)", r"\1", text)   # ASR splits "$675,000" as "$675 ,000"
    text = re.sub(r"(\d)\s+\.(?=\d)", r"\1.", text)          # ... and "$1.8 million" as "$1 .8 million"
    text = text.replace("%", " percent")                     # ASR writes "72 %", scripts say "seventy-two percent"
    out = []
    for t in (norm(w) for w in re.split(r"[\s\-]+", text)):
        if not t:
            continue
        if t.isdigit() and len(t) == 2 and t[1] != "0" and t[0] != "1":
            out += [t[0] + "0", t[1]]                        # "72" == "seventy-two" -> 70, 2 on both sides
        else:
            out.append(t)
    return out


def esc(s) -> str:
    return html.escape(str(s or ""))


def flat_shots(spec):
    out = []
    for si, sc in enumerate(spec["scenes"]):
        for sj, sh in enumerate(sc["shots"]):
            out.append((si, sj, sh))
    return out


# ---------------------------------------------------------------- spec
def validate(spec):
    errs, warns = [], []
    if not ID_RE.match(str(spec.get("id", ""))):
        errs.append("id must be lowercase letters, digits and hyphens (3-65 chars)")
    if spec.get("batch") not in LEGACY_BATCHES and spec.get("author_model") != REEL_AUTHOR_MODEL:
        errs.append(f"author_model must be {REEL_AUTHOR_MODEL!r}: in-house reels are written by "
                    f"Fable 5.2 (Kenneth 2026-11-15); got {spec.get('author_model')!r}")
    scenes = spec.get("scenes") or []
    if not scenes:
        errs.append("scenes is empty")
    has_end = False
    for si, sc in enumerate(scenes):
        tag = f"scene {si + 1}"
        if not str(sc.get("vo", "")).strip():
            errs.append(f"{tag}: vo text missing")
        shots = sc.get("shots") or []
        if not shots:
            errs.append(f"{tag}: no shots")
        toks = [norm(w) for w in str(sc.get("vo", "")).split()]
        for sj, sh in enumerate(shots):
            st = f"{tag} shot {sj + 1}"
            card = sh.get("card")
            cut = sh.get("cut")
            if cut is not None and cut not in CUTS:
                errs.append(f"{st}: cut must be one of {sorted(CUTS)}")
            if cut and si == 0 and sj == 0:
                warns.append(f"{st}: cut on the reel's first shot is ignored")
            if card and (sh.get("box") or sh.get("zoom")):
                errs.append(f"{st}: box and zoom work on screen shots, not cards")
            if sh.get("box") and sh.get("zoom"):
                errs.append(f"{st}: one effect per shot: box or zoom, not both")
            if sh.get("zoom"):
                z = sh["zoom"]
                if not isinstance(z, dict) or "to" not in z:
                    errs.append(f"{st}: zoom needs a 'to' box (or \"full\")")
                elif z.get("ease", "inout") not in EASE:
                    errs.append(f"{st}: zoom ease must be one of {sorted(EASE)}")
            if sh.get("use"):
                if card or sh.get("src") or sh.get("box") or sh.get("zoom"):
                    errs.append(f"{st}: a use shot records a live page: no card, src, box or zoom")
                sess = (spec.get("sessions") or {}).get(sh["use"])
                if not sess:
                    errs.append(f"{st}: use session {sh['use']!r} is not in spec.sessions")
                elif not (sess.get("url") or (sess.get("src") and rp(sess["src"]).exists())):
                    errs.append(f"{st}: session {sh['use']!r} needs a url, or a src that exists")
                if sh.get("headline"):
                    warns.append(f"{st}: use shots have no headline (the screen is the subject); it is ignored")
                for ai, a in enumerate(sh.get("do") or []):
                    kinds = [k for k in USE_KINDS if k in a]
                    if len(kinds) != 1:
                        errs.append(f"{st} action {ai + 1}: needs exactly one of {USE_KINDS}")
                        continue
                    if kinds[0] == "type" and "text" not in a:
                        errs.append(f"{st} action {ai + 1}: type needs text")
                    if kinds[0] == "drag" and "value" not in a:
                        errs.append(f"{st} action {ai + 1}: drag needs value")
                    if a.get("at") and find_phrase(toks, a["at"]) is None:
                        errs.append(f"{st} action {ai + 1}: 'at' phrase not in the scene's vo: {a['at']!r}")
            if card == "end":
                has_end = True
            elif card == "text":
                if not sh.get("lines"):
                    errs.append(f"{st}: text card needs lines")
            elif card == "stat":
                if not (sh.get("big") and sh.get("label") and sh.get("source")):
                    errs.append(f"{st}: stat card needs big, label and source")
            elif card == "quote":
                if not (sh.get("quote") and sh.get("source")):
                    errs.append(f"{st}: quote card needs quote and source")
            elif card:
                errs.append(f"{st}: unknown card '{card}'")
            elif not sh.get("use"):
                src = sh.get("src")
                if not src or not rp(src).exists():
                    errs.append(f"{st}: src missing or not found: {src}")
                elif rp(src).suffix.lower() == ".png" and sh.get("crop") and len(sh["crop"]) != 4:
                    errs.append(f"{st}: crop must be [x, y, w, h]")
                elif rp(src).suffix.lower() in (".html", ".htm") and not (sh.get("anchor") or "y" in sh):
                    errs.append(f"{st}: an html shot needs anchor (text to start at) or y (css px)")
            at = sh.get("at")
            if sj == 0 and at:
                errs.append(f"{st}: the first shot of a scene starts with the scene; drop 'at'")
            if at and find_phrase(toks, at) is None:
                errs.append(f"{st}: 'at' phrase not in the scene's vo: {at!r}")
            hl = sh.get("headline", sc.get("headline"))
            if hl and len(str(hl).split()) > 8:
                warns.append(f"{st}: headline is {len(str(hl).split())} words; keep it to 7 or fewer")
    if not has_end:
        warns.append("no end card ({\"card\": \"end\"}); the reel has no on-screen CTA")
    if has_end and not spec.get("end"):
        errs.append("an end card needs spec.end {headline, cta, sub}")
    if not spec.get("claims"):
        warns.append("no claims list: every spoken or on-screen claim needs a source line")
    if not spec.get("caption"):
        warns.append("no caption")
    return errs, warns


def find_phrase(toks, phrase):
    p = [norm(w) for w in str(phrase).split() if norm(w)]
    t = [x for x in toks]
    for i in range(len(t) - len(p) + 1):
        if t[i:i + len(p)] == p:
            return i
    return None


def load(spec_path):
    spec = json.loads(Path(spec_path).read_text(encoding="utf-8"))
    errs, warns = validate(spec)
    for w in warns:
        print("WARN", w)
    if errs:
        for e in errs:
            print("ERROR", e)
        raise SystemExit("spec has errors; nothing rendered")
    out = RENDERS / spec["id"]
    for d in ("vo", "frames", "clips"):
        (out / d).mkdir(parents=True, exist_ok=True)
    return spec, out


# ---------------------------------------------------------------- stage: vo
def stage_vo(spec_path, spec, out, redo):
    cmd = ["node", HERE / "vo.mjs", Path(spec_path).resolve(), out / "vo"]
    if redo:
        cmd += ["--redo", redo]
    r = subprocess.run([str(c) for c in cmd], text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        raise SystemExit("vo: at least one scene failed to voice (see above). Rerun vo; cached scenes are kept.")


# ---------------------------------------------------------------- stage: check
def stage_check(spec, out, floor):
    clips = [out / "vo" / f"s{i + 1}.mp3" for i in range(len(spec["scenes"]))]
    missing = [c.name for c in clips if not c.exists()]
    if missing:
        raise SystemExit(f"check: run vo first; missing {', '.join(missing)}")
    if not ASR_PY.exists():
        raise SystemExit(f"check: no speech checker at {ASR_PY}")
    gate("check", floor)
    run([ASR_PY, "-I", HERE / "asr.py", "base.en", *clips], quiet=False)
    asr = json.loads((out / "vo" / "asr.json").read_text(encoding="utf-8"))
    rows, ok = [], True
    for i, sc in enumerate(spec["scenes"]):
        key = f"s{i + 1}"
        tw = toks(sc["vo"])
        aw = toks(" ".join(w["w"] for w in asr.get(key, [])))
        ratio = difflib.SequenceMatcher(a=tw, b=aw, autojunk=False).ratio()
        too_long = len(aw) > 1.25 * len(tw) + 2      # the "read twice" defect
        lost = sorted(t for t in set(tw) if t in CRITICAL and t not in set(aw))   # "Free" heard as "Three"
        passed = ratio >= 0.88 and not too_long and not lost
        ok &= passed
        heard = " ".join(w["w"] for w in asr.get(key, []))
        rows.append({"scene": key, "pass": passed, "match": round(ratio, 3), "lost_critical": lost, "words_heard": len(aw),
                     "words_script": len(tw), "heard": heard, "seconds": round(dur(clips[i]), 2)})
        print(f"{key} {'PASS' if passed else 'FAIL'}  match {ratio:.2f}  words {len(aw)}/{len(tw)}"
              + (f"  LOST: {', '.join(lost)}" if lost else ""))
        if not passed:
            print(f"     script: {sc['vo']}")
            print(f"     heard:  {heard}")
    (out / "check.json").write_text(json.dumps({"pass": ok, "scenes": rows}, indent=1), encoding="utf-8")
    if not ok:
        raise SystemExit("check FAILED. Re-voice the failing scene (vo --redo n) or fix the script, then check again.")
    print("check PASS")


# ---------------------------------------------------------------- stage: frames
BASE_CSS = f"""
@font-face{{font-family:Fraunces;src:url('{(FONTS / "fraunces-600.woff2").as_uri()}') format('woff2');font-weight:600}}
@font-face{{font-family:InterX;src:url('{(FONTS / "inter-500.woff2").as_uri()}') format('woff2');font-weight:500}}
:root{{--ink:#0D0D0B;--cream:#ECE7DA;--green:#16B36A;--muted:#A8A396}}
html,body{{margin:0;width:{W}px;height:{H}px;background:var(--ink);color:var(--cream);overflow:hidden;
  font-family:InterX,'Segoe UI',sans-serif}}
.top{{position:absolute;left:{WIN_X}px;width:{WIN_W}px;top:300px;display:flex;justify-content:space-between;
  align-items:center;gap:20px}}
.kicker{{font-size:26px;letter-spacing:.16em;text-transform:uppercase;color:var(--green);white-space:nowrap}}
.chip{{font-size:21px;padding:7px 16px;border:1px solid rgba(236,231,218,.32);border-radius:999px;
  color:rgba(236,231,218,.84);white-space:nowrap}}
h1{{position:absolute;left:{WIN_X}px;width:{WIN_W}px;top:356px;margin:0;font-family:Fraunces,Georgia,serif;
  font-weight:600;font-size:70px;line-height:1.06;letter-spacing:-.01em}}
.win{{position:absolute;left:{WIN_X}px;width:{WIN_W}px;overflow:hidden;border-radius:26px;
  border:2px solid rgba(236,231,218,.16);box-shadow:0 30px 80px rgba(0,0,0,.55);background:#111}}
.win img{{display:block;width:{WIN_W}px}}
.card{{background:#151512;padding:40px 56px;box-sizing:border-box}}
.card ul{{list-style:none;margin:0;padding:0}}
.card li{{font-family:Fraunces,Georgia,serif;font-size:62px;line-height:1.1;padding:30px 0;
  border-bottom:1px solid rgba(236,231,218,.14)}}
.card li:last-child{{border-bottom:0}}
.card li:before{{content:'';display:inline-block;width:18px;height:18px;background:var(--green);
  margin-right:28px;vertical-align:middle}}
"""

FIT_JS = """() => {
  const h = document.getElementById('hl'); if (!h) return 0;
  let s = parseFloat(getComputedStyle(h).fontSize); const max = parseFloat(h.dataset.max || 170);
  while (h.offsetHeight > max && s > 44) { s -= 2; h.style.fontSize = s + 'px'; }
  return s;
}"""

ANCHOR_JS = """(t) => {
  const els = [...document.querySelectorAll('h1,h2,h3,h4,h5,p,li,th,td,blockquote,div,span,strong,b,em')];
  let best = null;
  for (const e of els) {
    const tc = e.textContent || '';
    if (tc.includes(t) && (!best || tc.length < (best.textContent || '').length)) best = e;
  }
  if (!best) return null;
  const r = best.getBoundingClientRect();
  return { top: r.top + window.scrollY, left: r.left + window.scrollX };
}"""


BOX_JS = """([sel, text, row, ry0, ry1]) => {
  // ry0/ry1: the shot's visible band in page CSS px; a text match outside it is skipped (the same words often
  // appear again further down the page, e.g. a table cell repeating a heading's term)
  const inBand = e => { if (ry0 == null) return true; const r = e.getBoundingClientRect();
    return r.bottom + scrollY > ry0 && r.top + scrollY < ry1; };
  let els = [];
  if (sel) els = [...document.querySelectorAll(sel)];
  else {
    let best = null;
    for (const e of document.querySelectorAll('h1,h2,h3,h4,h5,p,li,th,td,blockquote,div,span,strong,b,em,label,output,summary'))
      if ((e.textContent || '').includes(text) && inBand(e) && (!best || e.textContent.length < best.textContent.length)) best = e;
    if (best) els = [best];
  }
  els = els.filter(e => e.getClientRects().length);
  if (!els.length) return null;
  let rs = els.map(e => e.getBoundingClientRect());
  if (row) {
    const rg = document.createRange(); rg.selectNodeContents(els[0]);
    const rows = [];
    for (const q of rg.getClientRects()) {
      if (q.width < 1) continue;
      const o = rows.find(o => Math.abs(o.top - q.top) < 3);
      if (o) { o.left = Math.min(o.left, q.left); o.right = Math.max(o.right, q.right); o.bottom = Math.max(o.bottom, q.bottom); }
      else rows.push({top: q.top, left: q.left, right: q.right, bottom: q.bottom});
    }
    rows.sort((a, b) => a.top - b.top);
    const o = rows[row - 1]; if (!o) return null;
    rs = [o];
  }
  const L = Math.min(...rs.map(r => r.left)), T = Math.min(...rs.map(r => r.top));
  const R = Math.max(...rs.map(r => r.right)), B = Math.max(...rs.map(r => r.bottom));
  return [L + scrollX, T + scrollY, R - L, B - T];
}"""

HOP_CSS = (".hop{position:absolute;box-sizing:border-box;border:6px solid var(--green);border-radius:14px;"
           "box-shadow:0 0 0 2px rgba(13,13,11,.55),0 0 28px rgba(22,179,106,.45)}")


def resolve_box(b, src: Path, hpg, dpr, band=(None, None)):
    """A spec box -> [x, y, w, h] in captured px (image px for a PNG; CSS px x dpr for HTML), plus pad in output px.
    Forms: [x, y, w, h] in source units; {"name": n} from the PNG's <stem>.boxes.json (capture_site.py);
    {"sel": css} / {"text": anchor} (+ "row": n) on HTML sources."""
    pad = 6.0
    if isinstance(b, dict):
        pad = float(b.get("pad", pad))
        if "name" in b:
            side = src.with_suffix(".boxes.json")
            if not side.exists():
                raise SystemExit(f"frames: box name {b['name']!r} needs {side.name} next to {src.name}")
            r = json.loads(side.read_text(encoding="utf-8"))["boxes"].get(b["name"])
            if not r:
                raise SystemExit(f"frames: no box {b['name']!r} in {side.name}")
            return [float(v) for v in r], pad
        if hpg is None:
            raise SystemExit(f"frames: sel/text boxes need an HTML source, not {src.name}")
        r = hpg.evaluate(BOX_JS, [b.get("sel"), b.get("text"), b.get("row"), band[0], band[1]])
        if not r:
            raise SystemExit(f"frames: box not found or not visible in {src.name}: {b!r}")
        return [v * dpr for v in r], pad
    u = dpr if hpg is not None else 1.0
    return [float(v) * u for v in b], pad


def fit_zoom(bw, win_h):
    """A window-px box -> a layer-px box at the window's aspect, never tighter than 3x, clamped inside the layer."""
    lw, lh = WIN_W * K, win_h * K
    if bw == "full":
        return [0.0, 0.0, float(lw), float(lh)]
    cx, cy = (bw[0] + bw[2] / 2) * K, (bw[1] + bw[3] / 2) * K
    w, h = bw[2] * K, bw[3] * K
    a = WIN_W / win_h
    w, h = (h * a, h) if w / max(h, 1) < a else (w, w / a)
    w = max(w, WIN_W * K / 3)
    w = min(w, lw)
    h = w / a
    if h > lh:
        h, w = lh, lh * a
    return [min(max(cx - w / 2, 0), lw - w), min(max(cy - h / 2, 0), lh - h), w, h]


STAT_CSS = """.stat{position:absolute;left:%dpx;width:%dpx;top:%dpx}
.stat .big{font-family:Fraunces,Georgia,serif;font-weight:600;font-size:300px;line-height:.9;color:var(--green);
  letter-spacing:-.03em;margin:0 0 34px}
.stat .lbl{font-family:Fraunces,Georgia,serif;font-weight:600;font-size:64px;line-height:1.12;margin:0 0 40px}
.stat .src{font-size:28px;line-height:1.4;color:var(--muted);border-top:1px solid rgba(236,231,218,.18);padding-top:24px}
.quote .q{font-family:Fraunces,Georgia,serif;font-weight:600;font-size:76px;line-height:1.12;margin:0 0 40px}
.quote .q:before{content:'\\201C';display:block;color:var(--green);font-size:200px;line-height:.7;height:110px}
.quote .q em{font-style:normal;color:var(--green)}""" % (WIN_X, WIN_W, WIN_TOP - 10)


def top_html(kicker, chip, headline, hl_max=170):
    k = f"<div class=kicker>{esc(kicker)}</div>" if kicker else "<div></div>"
    c = f"<div class=chip>{esc(chip)}</div>" if chip else ""
    h = f"<h1 id=hl data-max={hl_max}>{esc(headline)}</h1>" if headline else ""
    return f"<div class=top>{k}{c}</div>{h}"


def page_doc(body, extra_css=""):
    return f"<!doctype html><meta charset=utf-8><style>{BASE_CSS}{extra_css}</style>{body}"


def use_css():
    u = use_mod()
    return (f".top{{left:{USE_X - 12}px;width:{u.SCR_W + 24}px;top:{USE_TOP}px}}"
            f".bezel{{position:absolute;left:{USE_X - 12}px;top:{USE_Y - 12}px;width:{u.SCR_W + 24}px;"
            f"height:{u.SCR_H + 24}px;border-radius:48px;background:#1b1b18;border:1.5px solid rgba(236,231,218,.16);"
            f"box-shadow:0 40px 100px rgba(0,0,0,.6);box-sizing:border-box}}"
            f".screen{{position:absolute;left:{USE_X}px;top:{USE_Y}px;width:{u.SCR_W}px;height:{u.SCR_H}px;"
            f"border-radius:36px;background:#000}}")


def use_mask(path):
    from PIL import Image, ImageDraw
    u = use_mod()
    if not path.exists():
        m = Image.new("L", (u.SCR_W, u.SCR_H), 0)
        ImageDraw.Draw(m).rounded_rectangle((0, 0, u.SCR_W - 1, u.SCR_H - 1), radius=36, fill=255)
        m.save(path)
    return path


def use_compose(plate_png, screen_img, mask_png, dest):
    from PIL import Image
    plate = Image.open(plate_png).convert("RGB")
    scr = Image.open(screen_img).convert("RGB")
    u = use_mod()
    if scr.size != (u.SCR_W, u.SCR_H):
        scr = scr.resize((u.SCR_W, u.SCR_H), Image.LANCZOS)
    plate.paste(scr, (USE_X, USE_Y), Image.open(mask_png))
    plate.save(dest)


def make_sheet(out, made):
    from PIL import Image
    thumbs = [Image.open(p).resize((270, 480), Image.LANCZOS) for p in made]
    cols = min(5, len(thumbs))
    rows = (len(thumbs) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * 280, rows * 490), (40, 40, 40))
    for i, t in enumerate(thumbs):
        sheet.paste(t, ((i % cols) * 280 + 5, (i // cols) * 490 + 5))
    sheet.save(out / "sheet.png")
    shutil.copyfile(made[0], out / "cover.png")


def use_acts(sh, words, tt, scene_start, shot_start):
    """A use shot's actions -> use.py's form, each with its time on the reel clock."""
    acts = []
    for a in sh.get("do") or []:
        kind = next(k for k in USE_KINDS if k in a)
        b = dict(a)
        b["kind"] = kind
        if kind == "drag":
            b["on"] = a["drag"]
        elif kind in ("tap", "type", "point", "scroll"):
            b["to"] = a[kind]
        if a.get("at"):
            k = find_phrase([norm(w) for w in words], a["at"])
            b["ta"] = scene_start + tt[k][0]
        else:
            b["ta"] = shot_start + float(a.get("t", 0.3))
        acts.append(b)
    return acts


def capture_html(pw_browser, src: Path, vw: int, dpr: float, cache_dir: Path):
    """Full-page screenshot of a local report page at phone width; cached per (file, width, dpr)."""
    key = f"_{src.stem}-{vw}-{str(dpr).replace('.', 'p')}"
    png = cache_dir / f"{key}.png"
    ctx = pw_browser.new_context(viewport={"width": vw, "height": 932}, device_scale_factor=dpr)
    pg = ctx.new_page()
    pg.goto(src.as_uri())
    pg.evaluate("document.fonts.ready.then(() => true)")
    pg.wait_for_timeout(250)
    if not png.exists() or png.stat().st_mtime < src.stat().st_mtime:
        pg.screenshot(path=str(png), full_page=True)
    return ctx, pg, png


def stage_frames(spec, out, floor):
    from PIL import Image, ImageFilter
    from playwright.sync_api import sync_playwright

    gate("frames", floor)
    fr = out / "frames"
    for old in [*fr.glob("[0-9][0-9]*.png"), *fr.glob("[0-9][0-9]-layer.json")]:
        old.unlink()
    chip0, kick0 = spec.get("chip"), spec.get("kicker")
    shots = flat_shots(spec)
    made = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        html_pages = {}
        use_snaps = set()
        canvas = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        for n, (si, sj, sh) in enumerate(shots):
            sc = spec["scenes"][si]
            headline = sh.get("headline", sc.get("headline", ""))
            kicker = sh.get("kicker", sc.get("kicker", kick0))
            chip = sh.get("chip", sc.get("chip", chip0))
            card = sh.get("card")
            if card == "end":
                e = spec["end"]
                brand = esc(e.get("brand", "Auctus Systems & Ops · AI consultancy"))   # positioning 2026-11-13
                body = (f"<div class=end><div class=rule></div><div class=brand>{brand}</div>"
                        f"<h1 id=hl data-max=300>{esc(e.get('headline'))}</h1><p class=cta>{esc(e.get('cta'))}</p>"
                        f"<p class=sub>{esc(e.get('sub'))}</p><div class=url>auctussystemsops.com</div></div>")
                doc = page_doc(body, f""".end{{position:absolute;left:{WIN_X}px;width:{WIN_W}px;top:620px}}
.rule{{width:84px;height:6px;background:var(--green);margin-bottom:34px}}
.brand{{font-size:26px;letter-spacing:.16em;text-transform:uppercase;color:var(--green);margin-bottom:28px}}
.end h1{{position:static;width:auto;font-size:88px;margin:0 0 42px}}
.cta{{font-size:56px;color:var(--green);margin:0 0 14px}}
.sub{{font-size:40px;margin:0 0 34px}}
.url{{font-size:30px;color:var(--muted)}}""")
            elif card == "text":
                items = "".join(f"<li>{esc(x)}</li>" for x in sh["lines"])
                body = top_html(kicker, chip, headline) + f"<div class='win card' style='top:{WIN_TOP + 40}px'><ul>{items}</ul></div>"
                doc = page_doc(body)
            elif card == "stat":
                body = top_html(kicker, chip, headline) + (
                    f"<div class=stat><p class=big>{esc(sh['big'])}</p><p class=lbl>{esc(sh['label'])}</p>"
                    f"<div class=src>{esc(sh['source'])}</div></div>")
                doc = page_doc(body, STAT_CSS)
            elif card == "quote":
                q = esc(sh["quote"])
                if sh.get("em"):
                    q = q.replace(esc(sh["em"]), f"<em>{esc(sh['em'])}</em>", 1)
                body = top_html(kicker, chip, headline) + (
                    f"<div class='stat quote'><p class=q>{q}</p><div class=src>{esc(sh['source'])}</div></div>")
                doc = page_doc(body, STAT_CSS)
            elif sh.get("use"):
                headline = ""
                body = top_html(kicker, chip, "") + "<div class=bezel></div><div class=screen></div>"
                doc = page_doc(body, use_css())
            else:
                src = rp(sh["src"])
                if src.suffix.lower() in (".html", ".htm"):
                    vw, dpr = int(sh.get("vw", 430)), float(sh.get("dpr", 2.5))
                    k = (str(src), vw, dpr)
                    if k not in html_pages:
                        html_pages[k] = capture_html(b, src, vw, dpr, fr)
                    _, hpg, full = html_pages[k]
                    if "y" in sh:
                        top_css = float(sh["y"])
                    else:
                        a = hpg.evaluate(ANCHOR_JS, sh["anchor"])
                        if not a:
                            raise SystemExit(f"frames: anchor not found in {src.name}: {sh['anchor']!r}")
                        top_css = max(0.0, a["top"] - float(sh.get("pad", 14)))
                    x_css = float(sh.get("x", 0))
                    w_css = float(sh.get("w", vw))
                    h_css = float(sh.get("h", WIN_MAX_H * w_css / WIN_W))
                    box = [x_css * dpr, top_css * dpr, w_css * dpr, h_css * dpr]
                    im = Image.open(full)
                else:
                    im = Image.open(src)
                    box = sh.get("crop") or [0, 0, im.width, im.height]
                x, y, cw, ch = [float(v) for v in box]
                x2, y2 = min(im.width, x + cw), min(im.height, y + ch)
                crop = im.convert("RGB").crop((int(x), int(y), int(x2), int(y2)))
                scale = WIN_W / crop.width
                win_h = min(WIN_MAX_H, round(crop.height * scale))
                big = crop.resize((WIN_W, round(crop.height * scale)), Image.LANCZOS)
                if scale > 1.4:
                    big = big.filter(ImageFilter.UnsharpMask(radius=1.2, percent=60, threshold=2))
                big = big.crop((0, 0, WIN_W, win_h))
                srcpng = fr / f"{n:02d}-src.png"
                big.save(srcpng)
                top = WIN_TOP + round((WIN_MAX_H - win_h) * 0.35)
                is_html = src.suffix.lower() in (".html", ".htm")
                bpg, bdpr = (hpg, dpr) if is_html else (None, 1.0)
                band = (y / bdpr, (y + win_h / scale) / bdpr) if is_html else (None, None)

                def to_win(r, x=x, y=y, scale=scale):
                    return [(r[0] - x) * scale, (r[1] - y) * scale, r[2] * scale, r[3] * scale]

                hop, extra = "", ""
                if sh.get("box"):
                    r, pad = resolve_box(sh["box"], src, bpg, bdpr, band)
                    l, t, bw_, bh_ = to_win(r)
                    ix = max(0.0, min(l + bw_, WIN_W) - max(l, 0.0)) * max(0.0, min(t + bh_, win_h) - max(t, 0.0))
                    if ix < 0.5 * bw_ * bh_:
                        raise SystemExit(f"frames: shot {n:02d} box is mostly outside the window: {sh['box']!r}")
                    if ix < bw_ * bh_ - 1:
                        print(f"WARN shot {n:02d}: box is partly outside the window and will be clipped")
                    e = pad + 6
                    hop = (f"<div class=hop style='left:{l - e:.1f}px;top:{t - e:.1f}px;"
                           f"width:{bw_ + 2 * e:.1f}px;height:{bh_ + 2 * e:.1f}px'></div>")
                    extra = HOP_CSS
                if sh.get("zoom"):
                    z = sh["zoom"]

                    def zbox(spec_b):
                        if spec_b == "full":
                            return fit_zoom("full", win_h)
                        r, pad = resolve_box(spec_b, src, bpg, bdpr, band)
                        l, t, bw_, bh_ = to_win(r)
                        ix = max(0.0, min(l + bw_, WIN_W) - max(l, 0.0)) * max(0.0, min(t + bh_, win_h) - max(t, 0.0))
                        if ix < 0.5 * bw_ * bh_:
                            raise SystemExit(f"frames: shot {n:02d} zoom target is mostly outside the window: {spec_b!r}")
                        return fit_zoom([l - pad, t - pad, bw_ + 2 * pad, bh_ + 2 * pad], win_h)

                    zfrom, zto = zbox(z.get("from", "full")), zbox(z["to"])
                    if zto[2] * zto[3] > 0 and not is_html:
                        mag = scale * WIN_W * K / zto[2]
                        if mag > 2.5:
                            print(f"WARN shot {n:02d}: zoom magnifies the PNG {mag:.1f}x per source px; text may go soft")
                    lw, lh = WIN_W * K, win_h * K
                    if is_html:
                        w_css = cw / dpr
                        lctx = b.new_context(viewport={"width": vw, "height": 932}, device_scale_factor=WIN_W * K / w_css)
                        lpg = lctx.new_page()
                        lpg.goto(src.as_uri())
                        lpg.evaluate("document.fonts.ready.then(() => true)")
                        lpg.wait_for_timeout(250)
                        raw = fr / f"{n:02d}-layer-raw.png"
                        lpg.screenshot(path=str(raw), full_page=True,
                                       clip={"x": x / dpr, "y": y / dpr, "width": w_css, "height": win_h * w_css / WIN_W})
                        lctx.close()
                        layer = Image.open(raw).convert("RGB").resize((lw, lh), Image.LANCZOS)
                        raw.unlink()
                    else:
                        layer = im.convert("RGB").crop((int(x), int(y), int(x + cw), int(y + win_h / scale))) \
                            .resize((lw, lh), Image.LANCZOS)
                    layer.save(fr / f"{n:02d}-win.png")
                    from PIL import ImageDraw
                    mask = Image.new("L", (WIN_W, win_h), 0)
                    ImageDraw.Draw(mask).rounded_rectangle((0, 0, WIN_W - 1, win_h - 1), radius=24, fill=255)
                    mask.save(fr / f"{n:02d}-mask.png")
                    (fr / f"{n:02d}-layer.json").write_text(json.dumps(
                        {"kind": "zoom", "k": K, "top": top, "win_h": win_h, "from": [round(v, 2) for v in zfrom],
                         "to": [round(v, 2) for v in zto], "ease": z.get("ease", "inout"), "dur": z.get("dur", 0.5),
                         "delay": z.get("delay", 0), "drift": z.get("drift", 0.03)}), encoding="utf-8")
                    body = top_html(kicker, chip, headline) + f"<div class=win style='top:{top}px;height:{win_h}px'></div>"
                    doc = page_doc(body)
                else:
                    body = top_html(kicker, chip, headline) + \
                        f"<div class=win style='top:{top}px;height:{win_h}px'><img src='{srcpng.as_uri()}'>{hop}</div>"
                    doc = page_doc(body, extra)
            f = fr / f"{n:02d}.html"
            f.write_text(doc, encoding="utf-8")
            canvas.goto(f.as_uri())
            canvas.evaluate("document.fonts.ready.then(() => true)")
            canvas.wait_for_timeout(120)
            size = canvas.evaluate(FIT_JS)
            png = fr / f"{n:02d}.png"
            if sh.get("zoom") and not card:
                plate_p = fr / f"{n:02d}-plate.png"
                canvas.screenshot(path=str(plate_p))
                lay = json.loads((fr / f"{n:02d}-layer.json").read_text(encoding="utf-8"))
                fx, fy, fw, fh = lay["from"]
                first = Image.open(fr / f"{n:02d}-win.png").resize((WIN_W, lay["win_h"]), Image.LANCZOS,
                                                                   box=(fx, fy, fx + fw, fy + fh))
                plate = Image.open(plate_p).convert("RGB")
                plate.paste(first, (WIN_X + 2, lay["top"] + 2), Image.open(fr / f"{n:02d}-mask.png"))
                plate.save(png)
            elif sh.get("use"):
                # the plate is the phone with an empty screen; the preview frame is the live page as the session opens
                # (build replaces it with the recorded frame once the session is recorded)
                plate_p = fr / f"{n:02d}-plate.png"
                canvas.screenshot(path=str(plate_p))
                snap = fr / f"_use-{sh['use']}.png"
                if not snap.exists() or sh["use"] not in use_snaps:
                    use_mod().snapshot(b, spec["sessions"][sh["use"]], ROOT, snap)
                    use_snaps.add(sh["use"])
                use_compose(plate_p, snap, use_mask(fr / "use-mask.png"), png)
            else:
                canvas.screenshot(path=str(png))
            made.append(png)
            label = card or (f"use:{sh['use']}" if sh.get("use") else Path(str(sh.get("src", ""))).name)
            print(f"frame {n:02d} scene {si + 1}.{sj + 1} {label}  headline {size:.0f}px  {headline}")
        for ctx, _, _ in html_pages.values():
            ctx.close()
        b.close()
    make_sheet(out, made)   # contact sheet for review; cover = frame 0
    print(f"frames: {len(made)} -> {fr}  sheet: {out / 'sheet.png'}")


# ---------------------------------------------------------------- timing
def word_times(text, asr_words, d):
    """Script words -> (start, end) seconds within the clip, from the on-box transcript.
    Unmatched words are spaced evenly between their matched neighbours; no transcript = even spacing."""
    tw = text.split()
    tn = [norm(w) for w in tw]
    aw = [(norm(x["w"]), x["s"], x["e"]) for x in (asr_words or [])]
    aw = [x for x in aw if x[0]]
    t = [None] * len(tw)
    if aw:
        idx = [i for i, n in enumerate(tn) if n]
        sm = difflib.SequenceMatcher(a=[tn[i] for i in idx], b=[x[0] for x in aw], autojunk=False)
        for a, bb, n in sm.get_matching_blocks():
            for k in range(n):
                t[idx[a + k]] = (aw[bb + k][1], aw[bb + k][2])
    i = 0
    while i < len(t):
        if t[i] is not None:
            i += 1
            continue
        j = i
        while j < len(t) and t[j] is None:
            j += 1
        lo = t[i - 1][1] if i > 0 else 0.0
        hi = t[j][0] if j < len(t) else d
        hi = max(hi, lo)
        step = (hi - lo) / (j - i)
        for k in range(i, j):
            t[k] = (lo + step * (k - i), lo + step * (k - i + 1))
        i = j
    return tw, t


def cap_chunks(words, maxw=7):
    """Caption chunks: one clause per caption; a long clause is split into equal parts, never 6 + an orphan."""
    clauses, cur = [], []
    for i, w in enumerate(words):
        cur.append(i)
        if re.search(r"[.,?!;:]$", w):
            clauses.append(cur)
            cur = []
    if cur:
        clauses.append(cur)
    parts = []
    for c in clauses:
        if len(c) <= maxw:
            parts.append(c)
            continue
        n = -(-len(c) // maxw)
        size = -(-len(c) // n)
        parts += [c[k:k + size] for k in range(0, len(c), size)]
    out = []
    for c in parts:   # a one-word clause rides with its neighbour when they fit together
        if out and (len(c) == 1 or len(out[-1]) == 1) and len(out[-1]) + len(c) <= maxw:
            out[-1] = out[-1] + c
        else:
            out.append(c)
    return out


def ts(x):
    h, r = divmod(max(0.0, x), 3600)
    m, s = divmod(r, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"


# ---------------------------------------------------------------- stage: build
def stage_build(spec, out, floor, force):
    chk = out / "check.json"
    if not force:
        if not chk.exists():
            raise SystemExit("build: run check first (or pass --force)")
        if not json.loads(chk.read_text(encoding="utf-8")).get("pass"):
            raise SystemExit("build: the last check FAILED; fix the VO or pass --force")
    shots = flat_shots(spec)
    frames = [out / "frames" / f"{n:02d}.png" for n in range(len(shots))]
    if not all(f.exists() for f in frames):
        raise SystemExit("build: run frames first")
    mb = gate("build", floor)
    nsc = len(spec["scenes"])
    vo = [out / "vo" / f"s{i + 1}.mp3" for i in range(nsc)]
    vo_dur = [dur(v) for v in vo]
    asr_p = out / "vo" / "asr.json"
    asr = json.loads(asr_p.read_text(encoding="utf-8")) if asr_p.exists() else {}

    starts, t = [], LEAD
    for d in vo_dur:
        starts.append(t)
        t += d + GAP
    END = starts[-1] + vo_dur[-1] + TAIL
    timed = [word_times(sc["vo"], asr.get(f"s{i + 1}"), vo_dur[i]) for i, sc in enumerate(spec["scenes"])]

    # shot start times
    sstart = []
    for n, (si, sj, sh) in enumerate(shots):
        if n == 0:
            s0 = 0.0
        elif sj == 0:
            s0 = starts[si] - GAP / 2
        else:
            words, tt = timed[si]
            k = find_phrase([norm(w) for w in words], sh["at"])
            s0 = starts[si] + tt[k][0] - 0.08
        cuts_n = "fade" if n == 0 else sh.get("cut", "fade")
        floor_gap = 0.25 if cuts_n == "hard" else 0.6
        sstart.append(round(max(s0, sstart[-1] + floor_gap if sstart else 0.0), 3))
        if n and sstart[-1] > s0 + 0.05:
            print(f"WARN shot {n:02d} starts {sstart[-1] - s0:.2f} s after its cue (min gap)")
    bounds = sstart + [END]
    cuts = ["fade"] + [sh.get("cut", "fade") for _, _, sh in shots[1:]]

    # hop groups: consecutive shots on the same screen joined by hard cuts share ONE continuous push (no snap-back)
    def screen_key(sh):
        if sh.get("zoom") or sh.get("use"):
            return None
        if sh.get("card"):
            return ("card", sh["card"]) if sh["card"] != "end" else None
        return tuple(json.dumps(sh.get(k), sort_keys=True) for k in ("src", "crop", "anchor", "x", "y", "w", "h", "vw", "dpr", "pad"))

    group = list(range(len(shots)))
    for n in range(1, len(shots)):
        kp, kn = screen_key(shots[n - 1][2]), screen_key(shots[n][2])
        if cuts[n] == "hard" and kn is not None and kn == kp:
            group[n] = group[n - 1]

    # use sessions: consecutive use shots on the same session are ONE continuous recording, cut per shot
    use_group, n = {}, 0
    while n < len(shots):
        u = shots[n][2].get("use")
        m = n
        while u and m + 1 < len(shots) and shots[m + 1][2].get("use") == u:
            m += 1
        if u:
            for q in range(n, m + 1):
                use_group[q] = (n, m)
        n = m + 1
    rec, use_blocked, pw, browser = {}, set(), None, None
    made = [out / "frames" / f"{q:02d}.png" for q in range(len(shots))]

    # pass 1: one clip per shot
    clips = []
    for n, (si, sj, sh) in enumerate(shots):
        L = bounds[n + 1] - bounds[n] + (XF if n < len(shots) - 1 and cuts[n + 1] != "hard" else 0)
        nf = int(round(L * FPS))
        clip = out / "clips" / f"{n:02d}.mp4"
        if sh.get("use"):
            U = use_mod()
            g0, gl = use_group[n]
            if g0 not in rec:
                if browser is None:
                    from playwright.sync_api import sync_playwright
                    pw = sync_playwright().start()
                    browser = pw.chromium.launch()
                T0 = bounds[g0]
                T1 = bounds[gl + 1] + (XF if gl + 1 < len(shots) and cuts[gl + 1] != "hard" else 0)
                acts = []
                for q in range(g0, gl + 1):
                    qsi = shots[q][0]
                    acts += use_acts(shots[q][2], timed[qsi][0], timed[qsi][1], starts[qsi], bounds[q])
                rdir = out / "rec" / f"{g0:02d}-{sh['use']}"
                _, bl = U.record(browser, spec["sessions"][sh["use"]], ROOT, acts, T0, T1, FPS, rdir)
                use_blocked.update(bl)
                rec[g0] = (T0, rdir)
            T0, rdir = rec[g0]
            a0 = int(round((bounds[n] - T0) * FPS))
            fr = out / "frames"
            mask = use_mask(fr / "use-mask.png")
            fgu = (f"[1:v]trim=start_frame={a0}:end_frame={a0 + nf},setpts=PTS-STARTPTS,"
                   f"scale={U.SCR_W}:{U.SCR_H},format=rgb24[s];"
                   f"[2:v]format=gray[m];[s][m]alphamerge[sa];"
                   f"[0:v][sa]overlay=x={USE_X}:y={USE_Y}:shortest=1,format=yuv420p[v]")
            run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-threads", "2",
                 "-loop", "1", "-framerate", FPS, "-t", f"{L:.3f}", "-i", fr / f"{n:02d}-plate.png",
                 "-i", rdir.with_suffix(".mp4"),
                 "-loop", "1", "-framerate", FPS, "-t", f"{L:.3f}", "-i", mask,
                 "-filter_complex", fgu, "-map", "[v]", "-frames:v", nf, "-c:v", "libx264", "-preset", "veryfast",
                 "-crf", "14", "-pix_fmt", "yuv420p", clip])
            # review frame: the recorded screen at the shot's start (frame 0 of the reel stays clean for the cover)
            pick = rdir / f"f{min(a0 + (0 if n == 0 else 12), a0 + nf - 1):05d}.jpg"
            use_compose(fr / f"{n:02d}-plate.png", pick, mask, made[n])
            clips.append(clip)
            print(f"clip {n:02d} start {bounds[n]:6.2f}  len {L:5.2f}  use:{sh['use']}" +
                  (f"  {cuts[n]}" if cuts[n] != "fade" else ""))
            continue
        if sh.get("zoom") and not sh.get("card"):
            fr = out / "frames"
            lay = json.loads((fr / f"{n:02d}-layer.json").read_text(encoding="utf-8"))
            a, b2 = lay["from"], lay["to"]
            dr = float(lay.get("drift", 0.03))
            c = [b2[0] + b2[2] * dr / 2, b2[1] + b2[3] * dr / 2, b2[2] * (1 - dr)]
            f0 = round(float(lay.get("delay", 0)) * FPS)
            fn = nf - f0 if lay.get("dur") == "shot" else max(1, round(float(lay.get("dur", 0.5)) * FPS))
            rest = max(1, nf - f0 - fn)
            e1 = EASE[lay["ease"]].format(p=f"clip((on-{f0})/{fn},0,1)")
            e2 = f"clip((on-{f0 + fn})/{rest},0,1)"
            BX, BY, BW = [f"({a[i]:.2f}+({b2[i] - a[i]:.2f})*{e1}+({c[i] - b2[i]:.2f})*{e2})" for i in range(3)]
            fgz = (f"[1:v]format=rgb24,zoompan=z='iw/{BW}':x='{BX}':y='{BY}':d=1:s={WIN_W}x{lay['win_h']}:fps={FPS}[w];"
                   f"[2:v]format=gray[m];[w][m]alphamerge[wa];"
                   f"[0:v][wa]overlay=x={WIN_X + 2}:y={lay['top'] + 2}:shortest=1,format=yuv420p[v]")
            ins = []
            for f_ in (f"{n:02d}-plate.png", f"{n:02d}-win.png", f"{n:02d}-mask.png"):
                ins += ["-loop", "1", "-framerate", FPS, "-t", f"{L:.3f}", "-i", fr / f_]
            run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-threads", "2", *ins, "-filter_complex", fgz,
                 "-map", "[v]", "-frames:v", nf, "-c:v", "libx264", "-preset", "veryfast", "-crf", "14",
                 "-pix_fmt", "yuv420p", clip])
            clips.append(clip)
            print(f"clip {n:02d} start {bounds[n]:6.2f}  len {L:5.2f}  zoom")
            continue
        still = sh.get("card") == "end" or spec.get("motion") == "still"
        g = [i for i in range(len(shots)) if group[i] == group[n]]
        if len(g) > 1 and not still:
            G0, G1 = bounds[g[0]], bounds[g[-1] + 1]
            ga, gb = (bounds[n] - G0) / (G1 - G0), (bounds[n + 1] - G0) / (G1 - G0)
            z = f"1+{PUSH}*({ga:.5f}+{gb - ga:.5f}*on/{nf})"
        else:
            z = "1" if still else f"1+{PUSH}*on/{nf}"
        vf = (f"scale={W * 2}:{H * 2}:flags=lanczos,zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
              f":d=1:s={W}x{H}:fps={FPS},format=yuv420p")
        run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-threads", "2", "-loop", "1", "-framerate", FPS,
             "-t", f"{L:.3f}", "-i", frames[n], "-vf", vf, "-frames:v", nf, "-c:v", "libx264", "-preset", "veryfast",
             "-crf", "14", "-pix_fmt", "yuv420p", clip])
        clips.append(clip)
        print(f"clip {n:02d} start {bounds[n]:6.2f}  len {L:5.2f}" + (f"  {cuts[n]}" if cuts[n] != "fade" else ""))

    if browser is not None:
        browser.close()
        pw.stop()
    if rec:
        make_sheet(out, made)

    # captions, timed to the speech
    ass = ["[Script Info]", "ScriptType: v4.00+", f"PlayResX: {W}", f"PlayResY: {H}", "WrapStyle: 0", "",
           "[V4+ Styles]",
           "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, "
           "Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, "
           "MarginR, MarginV, Encoding",
           "Style: Cap,Segoe UI Semibold,62,&H00DAE7EC,&H00DAE7EC,&H1A0B0D0D,&H1A0B0D0D,0,0,0,0,100,100,0,0,3,16,0,5,"
           "90,90,0,1",
           "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    caps = []
    for si, (words, tt) in enumerate(timed):
        for ch in cap_chunks(words):
            text = " ".join(words[i] for i in ch)
            text = re.sub(r"[.,;:]$", "", text).replace("{", "(").replace("}", ")")
            caps.append([starts[si] + tt[ch[0]][0] - 0.05, starts[si] + tt[ch[-1]][1] + 0.12, text])
    for i in range(len(caps)):
        if i + 1 < len(caps):
            caps[i][1] = min(caps[i][1], caps[i + 1][0])
        caps[i][1] = max(caps[i][1], caps[i][0] + 0.45)
    for a, b2, text in caps:
        ass.append(f"Dialogue: 0,{ts(a)},{ts(b2)},Cap,,0,0,0,,{{\\an5\\pos({W // 2},{CAP_Y})}}{text}")
    (out / "captions.ass").write_text("\n".join(ass) + "\n", encoding="utf-8")

    # pass 2: crossfades + captions + audio
    final = out / "reel.mp4"
    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-threads", "2"]
    for c in clips:
        cmd += ["-i", c]
    for v in vo:
        cmd += ["-i", v]
    use_bed = spec.get("bed", True) and BED.exists()
    if use_bed:
        cmd += ["-stream_loop", "-1", "-i", BED]
    nv = len(clips)
    hard = any(c == "hard" for c in cuts[1:])
    fg = [f"[{i}:v]fps={FPS},settb=AVTB[n{i}]" for i in range(nv)] if hard else []
    prev = "[n0]" if hard else "[0:v]"
    for i in range(1, nv):
        cur = f"[n{i}]" if hard else f"[{i}:v]"
        if cuts[i] == "hard":
            fg.append(f"{prev}{cur}concat=n=2:v=1:a=0[v{i}]")
        else:
            tr, d = CUTS[cuts[i]]
            fg.append(f"{prev}{cur}xfade=transition={tr}:duration={d}:offset={bounds[i]:.3f}[v{i}]")
        prev = f"[v{i}]"
    fg.append(f"{prev}subtitles=captions.ass,format=yuv420p[vout]")
    labs = []
    for k in range(nsc):
        ms = int(starts[k] * 1000)
        fg.append(f"[{nv + k}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={ms}|{ms}[a{k}]")
        labs.append(f"[a{k}]")
    fg.append("".join(labs) + f"amix=inputs={nsc}:normalize=0,apad,atrim=0:{END:.3f}[vom]")
    if use_bed:
        fg.append(f"[{nv + nsc}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{END:.3f},volume=0.08,"
                  f"afade=t=in:d=0.8,afade=t=out:st={END - 1.6:.3f}:d=1.6[bed]")
        fg.append("[vom][bed]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[aout]")
    else:
        fg.append("[vom]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[aout]")
    cmd += ["-filter_complex", ";".join(fg), "-map", "[vout]", "-map", "[aout]", "-t", f"{END:.3f}",
            "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-profile:v", "high", "-pix_fmt", "yuv420p",
            "-r", FPS, "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", final.name]
    run(cmd, cwd=str(out))

    # verify: full decode, geometry, duration, loudness
    dec = subprocess.run(["ffmpeg", "-v", "error", "-i", str(final), "-f", "null", "-"], capture_output=True,
                         text=True, encoding="utf-8", errors="replace").stderr.strip().splitlines()
    pr = json.loads(run(["ffprobe", "-v", "error", "-show_entries",
                         "format=duration,size:stream=codec_type,codec_name,width,height,r_frame_rate",
                         "-of", "json", final]).stdout)
    eb = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(final), "-af", "ebur128=framelog=quiet",
                         "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
    lufs = re.findall(r"I:\s+(-?[\d.]+) LUFS", eb)
    v = next(s for s in pr["streams"] if s["codec_type"] == "video")
    got = float(pr["format"]["duration"])
    checks = {
        "decode_errors": len(dec),
        "size_ok": (v["width"], v["height"]) == (W, H),
        "duration_s": round(got, 2),
        "duration_ok": abs(got - END) < 0.2 and 15 <= got <= 60,
        "lufs": float(lufs[-1]) if lufs else None,
    }
    ok = checks["decode_errors"] == 0 and checks["size_ok"] and checks["duration_ok"]
    # Instagram has ONE clickable link (the bio); caption and comment links don't click. So the booking link is shared
    # by every reel, and per-reel attribution comes from Insights (profile activity, link taps) plus the booking date.
    utm = f"{CALENDLY}?utm_source=instagram&utm_medium=reel&utm_campaign=ig-reels"
    report = {"id": spec["id"], "pass": ok, "checks": checks, "free_mb_at_build": mb,
              "timeline": {"scene_starts": [round(s, 3) for s in starts], "vo_seconds": [round(d, 3) for d in vo_dur],
                           "shot_starts": sstart, "end": round(END, 3)},
              "captions": len(caps), "bed": bool(use_bed), "file": str(final), "link": utm,
              "use_sessions_blocked_hosts": sorted(use_blocked)}
    (out / "report.json").write_text(json.dumps(report, indent=1), encoding="utf-8")
    post = [f"REEL {spec['id']}  ({checks['duration_s']} s)  -- post by hand on Instagram; nothing posts on its own",
            f"Video: {final}", f"Cover: {out / 'cover.png'}", "", "Caption:", spec.get("caption", "").strip(), "",
            f"Bio link (one for every reel; set it once): {utm}",
            "Per-reel attribution: Insights > this reel > profile activity and link taps, plus the booking date.", "",
            f"After posting: python os/auctus/inbound/inbound.py posted {spec['id']}",
            f"At 72 h: add a row for {spec['id']} to os/auctus/content/reels-lab/results.csv"]
    (out / "post.txt").write_text("\n".join(post) + "\n", encoding="utf-8")
    if spec.get("linkedin"):
        # LinkedIn posts carry a clickable link, so the booking link goes in the post itself, one tap, per-reel UTM.
        li_link = f"{CALENDLY}?utm_source=linkedin&utm_medium=video&utm_campaign=li-reels&utm_content={spec['id']}"
        li = [f"LINKEDIN {spec['id']}  -- post by hand as a native video; nothing posts on its own (no LinkedIn automation)",
              f"Video: {final}", "", "Post text:", spec["linkedin"].strip(), li_link]
        (out / "linkedin.txt").write_text("\n".join(li) + "\n", encoding="utf-8")
    print(json.dumps(checks))
    print(f"{'PASS' if ok else 'FAIL'}  {final}")
    if not ok:
        raise SystemExit("build: output failed verification (see report.json)")


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("spec")
    ap.add_argument("stages", nargs="*", default=[])
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--redo", default="")
    ap.add_argument("--min-free-mb", type=int, default=1000)
    a = ap.parse_args()
    stages = a.stages or ["vo", "check", "frames", "build"]
    bad = [s for s in stages if s not in ("vo", "check", "frames", "build", "validate")]
    if bad:
        raise SystemExit(f"unknown stage(s): {bad}")
    spec, out = load(a.spec)
    print(f"reel {spec['id']} -> {out}  ({free_mb()} MB free)")
    for s in stages:
        if s == "vo":
            stage_vo(a.spec, spec, out, a.redo)
        elif s == "check":
            stage_check(spec, out, a.min_free_mb)
        elif s == "frames":
            stage_frames(spec, out, a.min_free_mb)
        elif s == "build":
            stage_build(spec, out, a.min_free_mb, a.force)


if __name__ == "__main__":
    main()
