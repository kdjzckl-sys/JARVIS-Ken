"""Keel carousel + reel builder (ANVIL worker, 2026-11-20).

  py -3 -I build.py            # slides + contact sheet + reel
  py -3 -I build.py --no-reel  # slides + contact sheet only

Inputs: real e2e screenshots (SCREENS below), brand tokens, brand logo SVGs.
No network, no generated imagery. Real screens are only scaled and
rounded; nothing is drawn over them. Every screen shown here was checked
and holds only the invented test inbox (Rae Calder, example.com), so no
mask is applied; PII handling per screen is recorded in NOTES.md.
Rendering the reel is gated on free RAM >= 1 GB and free C: >= 3 GB.
"""
import ctypes
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pymupdf as fitz  # PyMuPDF: rasterises the brand SVG logo (no font retyping)
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
KEEL = HERE.parents[1]
LOGO = KEEL / "brand" / "logo"
E2E = Path(os.environ["LOCALAPPDATA"]) / "jarvis" / "keel-e2e" / "2026-11-07T10-06-03-905Z" / "iphone-390-dark"
FFMPEG = ("C:/Users/lionelke/AppData/Local/Microsoft/WinGet/Packages/"
          "Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe/ffmpeg-8.1.1-full_build/bin/ffmpeg.exe")

# brand tokens, dark theme (tokens.json color.dark hex)
BG = "#091d1f"
SURFACE = "#0f2628"
LINE = "#2a4245"
LINE_STRONG = "#638182"
INK = "#e7f1ee"
INK2 = "#b8ccc9"
INK3 = "#93aaa8"

SANS_SB = "C:/Windows/Fonts/seguisb.ttf"   # Segoe UI Semibold (brand sans stack: Segoe UI)
SANS = "C:/Windows/Fonts/segoeui.ttf"

W, H = 1080, 1350
SCALE = 1.3
FOOT = "Real Keel screens. Test inbox: every person and address is invented."

# (screen file, headline, sub, footer)
SCREENS = [
    (E2E / "01-signin.png",
     "Reads and drafts. Cannot send.",
     "Keel is an inbox chief of staff for founders. It drafts the reply. You press send.", FOOT),
    (E2E / "03-queue-first-card.png",
     "Drafted and waiting. Nothing sent.",
     "Approve, hold or kill each one. Nothing goes out until you approve it.", FOOT),
    (E2E / "07-card-calendar-move.png",
     "A calendar conflict, laid out.",
     "Dashed is where it sits now, solid is where Keel would move it.", FOOT),
    (E2E / "12-card-editing.png",
     "It never picks who a reply goes to.",
     "The address comes from the thread's own headers. Approve opens Gmail with the draft. You press send.", FOOT),
    (E2E / "15-card-injection-confirm.png",
     "A mail tried to instruct Keel.",
     "Keel flagged it, drafted a reply to the sender, and made approval a second, deliberate confirm.",
     "Real Keel screen. Test inbox: mail, people and addresses are invented."),
    (E2E / "24-profile.png",
     "What it learned, on one page.",
     "Each fact shows where it came from. Edit or delete any of it.", FOOT),
    (E2E / "26-receipt.png",
     "A weekly receipt. Sent by Keel: 0.",
     "Keel's Google access is read-only. It can't send.",
     "Real Keel screen. Test inbox: the counts are from a test week."),
]
CTA = ("Closed beta.",
       "Keel is a prototype and not open to the public. DM to ask about a seat.")

# seconds per slide in the reel (last 0.45 s of a slot is the hand-off to the next)
DUR = [3.0, 2.8, 2.8, 3.0, 3.4, 2.8, 2.8, 3.0]
TRANS = 0.45
FPS = 30


def font(path, size):
    return ImageFont.truetype(path, size)


def logo(name, height):
    doc = fitz.open(str(LOGO / name))
    r = doc[0].rect
    z = height / r.height * 3
    pm = doc[0].get_pixmap(matrix=fitz.Matrix(z, z), alpha=True)
    im = Image.frombytes("RGBA", (pm.width, pm.height), pm.samples)
    return im.resize((round(im.width / 3), round(im.height / 3)), Image.LANCZOS)


def wrap(draw, text, fnt, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    return lines


def balanced(draw, text, fnt, maxw):
    """Same line count as greedy wrap, narrowest width that keeps it (no orphan words)."""
    n = len(wrap(draw, text, fnt, maxw))
    w = maxw
    while w > 120 and len(wrap(draw, text, fnt, w - 6)) == n:
        w -= 6
    return wrap(draw, text, fnt, w)


def put_text(im, xy, text, fnt, fill, maxw, lead, bal=False):
    d = ImageDraw.Draw(im)
    x, y = xy
    for ln in (balanced if bal else wrap)(d, text, fnt, maxw):
        d.text((x, y), ln, font=fnt, fill=fill)
        y += lead
    return y


def phone(path):
    s = Image.open(path).convert("RGB")
    s = s.resize((round(s.width * SCALE), round(s.height * SCALE)), Image.LANCZOS)
    r = 30
    mask = Image.new("L", s.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, s.width - 1, s.height - 1), r, fill=255)
    out = Image.new("RGB", (s.width + 6, s.height + 6), BG)
    ImageDraw.Draw(out).rounded_rectangle((0, 0, out.width - 1, out.height - 1), r + 3, outline=LINE_STRONG, width=3)
    out.paste(s, (3, 3), mask)
    return out


def slide(i):
    im = Image.new("RGB", (W, H), BG)
    if i < len(SCREENS):
        path, head, sub, foot = SCREENS[i]
        ph = phone(path)
        im.paste(ph, (W - 53 - ph.width, (H - ph.height) // 2))
        lk = logo("keel-lockup-on-dark.svg", 60 if i == 0 else 46)
        im.paste(lk, (60, 64), lk)
        hf = font(SANS_SB, 64)
        y = put_text(im, (60, 300), head, hf, INK, 420, 76, bal=True)
        put_text(im, (60, y + 26), sub, font(SANS, 34), INK2, 420, 46)
        put_text(im, (60, H - 150), foot, font(SANS, 25), INK3, 420, 33)
    else:
        head, sub = CTA
        lk = logo("keel-lockup-on-dark.svg", 120)
        im.paste(lk, ((W - lk.width) // 2, 330), lk)
        d = ImageDraw.Draw(im)
        hf = font(SANS_SB, 104)
        d.text(((W - d.textlength(head, font=hf)) / 2, 560), head, font=hf, fill=INK)
        sf = font(SANS, 42)
        y = 730
        for ln in wrap(d, sub, sf, 780):
            d.text(((W - d.textlength(ln, font=sf)) / 2, y), ln, font=sf, fill=INK2)
            y += 58
        d.rectangle((W // 2 - 140, 960, W // 2 + 140, 962), fill=LINE_STRONG)
        tf = font(SANS_SB, 40)
        t = "Reads and drafts. Cannot send."
        d.text(((W - d.textlength(t, font=tf)) / 2, 1000), t, font=tf, fill=INK)
    return im


def contact(slides):
    cw, ch, g = 540, 675, 24
    cols, rows = 4, 2
    sh = Image.new("RGB", (cols * cw + (cols + 1) * g, rows * ch + (rows + 1) * g), "#020a0b")
    d = ImageDraw.Draw(sh)
    for i, s in enumerate(slides):
        x = g + (i % cols) * (cw + g)
        y = g + (i // cols) * (ch + g)
        sh.paste(s.resize((cw, ch), Image.LANCZOS), (x, y))
        d.rectangle((x, y, x + cw - 1, y + ch - 1), outline=LINE, width=2)
    return sh


# ---------- reel ----------
def gate():
    class MS(ctypes.Structure):
        _fields_ = [("l", ctypes.c_ulong), ("load", ctypes.c_ulong), ("tp", ctypes.c_ulonglong),
                    ("ap", ctypes.c_ulonglong), ("tpf", ctypes.c_ulonglong), ("apf", ctypes.c_ulonglong),
                    ("tv", ctypes.c_ulonglong), ("av", ctypes.c_ulonglong), ("ae", ctypes.c_ulonglong)]
    m = MS()
    m.l = ctypes.sizeof(MS)
    ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
    ram = m.ap / 2**30
    disk = shutil.disk_usage("C:/").free / 2**30
    print(f"render gate: free RAM {ram:.2f} GB (need >= 1), free C: {disk:.2f} GB (need >= 3)")
    if ram < 1 or disk < 3:
        sys.exit("STOP: render gate failed")


def ease(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3


def render_reel(slides, out):
    gate()
    starts, t = [], 0.0
    for d in DUR:
        starts.append(t)
        t += d
    total = t
    n = round(total * FPS)
    cmd = [FFMPEG, "-y", "-threads", "2", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920",
           "-r", str(FPS), "-i", "-", "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "17",
           "-pix_fmt", "yuv420p", "-r", str(FPS), "-movflags", "+faststart", "-threads", "2", str(out)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
    ytop = (1920 - H) // 2

    def place(canvas, idx, t0, x_off):
        # push-in from 1.00 to 1.035 across the slide's own time on screen
        life = DUR[idx] + (TRANS if idx > 0 else 0)
        u = (t0 - (starts[idx] - (TRANS if idx > 0 else 0))) / life
        s = 1.0 + 0.035 * max(0.0, min(1.0, u))
        sw, sh = round(W * s), round(H * s)
        im = slides[idx].resize((sw, sh), Image.BICUBIC)
        canvas.paste(im, (round((W - sw) / 2 + x_off), ytop + round((H - sh) / 2)))

    for f in range(n):
        tt = f / FPS
        idx = max(i for i in range(len(DUR)) if starts[i] <= tt)
        canvas = Image.new("RGB", (1080, 1920), BG)
        nxt = idx + 1
        if nxt < len(DUR) and tt >= starts[nxt] - TRANS:
            e = ease((tt - (starts[nxt] - TRANS)) / TRANS)
            place(canvas, idx, tt, -300 * e)
            place(canvas, nxt, tt, 1080 * (1 - e))
        else:
            place(canvas, idx, tt, 0)
        p.stdin.write(canvas.tobytes())
    p.stdin.close()
    if p.wait() != 0:
        sys.exit("ffmpeg failed")


def main():
    for pth, *_ in SCREENS:
        if not pth.exists():
            sys.exit(f"missing screen: {pth}")
    (HERE / "slides").mkdir(exist_ok=True)
    slides = []
    for i in range(len(SCREENS) + 1):
        s = slide(i)
        s.save(HERE / "slides" / f"{i + 1:02d}.png")
        slides.append(s)
    contact(slides).save(HERE / "contact-sheet.png")
    print(f"{len(slides)} slides + contact sheet written")
    if "--no-reel" not in sys.argv:
        render_reel(slides, HERE / "reel.mp4")
        print("reel written")


if __name__ == "__main__":
    main()
