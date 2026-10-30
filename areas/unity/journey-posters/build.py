"""Build the five Journey (Mon Nov 9) poster directions.

    py build.py                      # RSVP slot renders as "link pending"
    uv run --with segno python build.py --rsvp https://forms.office.com/r/XXXX

Writes posters.html (all five, also printed to posters.pdf), out/poster-0N.png
(2160x2700, Instagram 4:5 @2x) and out/contact-sheet.png, then copies the
review set to Downloads/Unity-Journey-Posters/.

Every event fact lives in FACTS below. Change it there, never in the template.
"""
import argparse
import base64
import os
import random
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
UNITY = os.path.dirname(HERE)
BRAND_FONTS = "C:/Users/lionelke/Downloads/unity-trendsetters-brand/fonts"
CHROME = "C:/Program Files/Google/Chrome/Application/chrome.exe"
SHIP = "C:/Users/lionelke/Downloads/Unity-Journey-Posters"

# Source: areas/unity/sponsor-decks/journey-students.tpl.html (Unity national's program)
# and nasdaq.com/about/our-people/jeff-thomas for the title.
# TIME set 2026-10-22 (Kenneth): Jeff only, 10:00-10:45, no executive panel. Arrival 9:30, fireside chat 10:00,
# student Q&A 10:30, close 10:45.
FACTS = {
    "TITLE": "Chief Revenue Officer &amp; Global Head of Listings",
    "DAY_LONG": "Monday, November 9",
    "DAY_SHORT": "MON NOV 9",
    "TIME_SHORT": "10 AM",
    "TIME_LONG": "10 &ndash; 10:45 a.m.",       # Kenneth 2026-10-30: "it runs from 10-10:45am", Trading Room, Seton Hall University
    "TIME_NOTE": "to 10:45",
    "PLACE": "Seton Hall &middot; South Orange campus",
    "PLACE_SHORT": "Seton Hall, South Orange",
    "T1": "9:30", "T2": "10:00", "T3": "10:30", "T4": "10:45",
}
TICKER_WORDS = ["THE JOURNEY", "CAPITAL", "GROWTH", "LEADERSHIP", "MON 11.09",
                "10 AM", "SETON HALL", "JEFF THOMAS", "UNITY TRENDSETTERS"]


def b64(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()


def fonts_css():
    css = open(os.path.join(UNITY, "nasdaq", "_fonts.css"), encoding="utf-8").read()
    for fam, fn in (("AntonX", "anton.woff2"), ("KaushanX", "kaushan.woff2")):
        css += ("@font-face{font-family:'%s';font-weight:400;font-style:normal;"
                "src:url(data:font/woff2;base64,%s) format('woff2');}\n"
                % (fam, b64(os.path.join(BRAND_FONTS, fn))))
    return css


def logos():
    rev = open(os.path.join(UNITY, "nasdaq", "_logo.svg.html"), encoding="utf-8").read()
    ink = rev.replace('fill="#FFFFFF"', 'fill="#101014"').replace('fill="#FFC426"', 'fill="#E0A400"')
    mono = rev.replace('fill="#FFFFFF"', 'fill="#101014"').replace('fill="#FFC426"', 'fill="#101014"')
    return rev, ink, mono


def candles_svg(seed=11):
    """A deterministic, data-free candlestick texture. Not a real chart of anything."""
    rnd = random.Random(seed)
    w, h, n = 1080, 1350, 46
    step = w / n
    price, out, ma, closes = 700.0, [], [], []
    for i in range(n):
        o = price
        c = o + rnd.gauss(-6, 38)
        hi, lo = max(o, c) + abs(rnd.gauss(0, 22)), min(o, c) - abs(rnd.gauss(0, 22))
        price = c
        closes.append(c)
        x = i * step + step / 2
        up = c < o  # y grows downward, so a smaller y means price went up
        col = "#5B6E99" if up else "#33415F"
        out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="2"/>' % (x, lo, x, hi, col))
        top, bh = min(o, c), max(abs(c - o), 4)
        out.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s"/>' % (x - step * .3, top, step * .6, bh, col))
        k = closes[-6:]
        ma.append("%.1f,%.1f" % (x, sum(k) / len(k)))
    grid = "".join('<line x1="0" y1="%d" x2="%d" y2="%d" stroke="#9AA3B8" stroke-opacity=".10" stroke-width="1"/>' % (y, w, y)
                   for y in range(90, h, 90))
    return ('<svg class="candles" viewBox="0 0 %d %d" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg">'
            '%s%s<polyline points="%s" fill="none" stroke="#FFC426" stroke-opacity=".35" stroke-width="3"/></svg>'
            % (w, h, grid, "".join(out), " ".join(ma)))


def ticker():
    one = "".join('<span style="padding:0 26px">%s</span><span style="opacity:.6">&#9650;</span>' % t for t in TICKER_WORDS)
    return one * 3


def qr_block(url):
    if not url:
        return '<div class="qr-pending">RSVP link<br>pending</div>'
    import segno
    import io
    buf = io.BytesIO()
    segno.make(url, error="h").save(buf, kind="svg", border=0, dark="#101014", xmldecl=False, svgns=True)
    return '<div class="qr">%s</div>' % buf.getvalue().decode()


def run_chrome(args):
    prof = tempfile.mkdtemp(prefix="ut-posters-")
    try:
        log = open(os.path.join(prof, "chrome.log"), "w")
        p = subprocess.Popen([CHROME, "--headless=new", "--disable-gpu", "--no-sandbox", "--hide-scrollbars",
                              "--user-data-dir=" + prof] + args, stdout=log, stderr=log)
        try:
            p.wait(timeout=120)
        except subprocess.TimeoutExpired:
            subprocess.run(["taskkill", "/T", "/F", "/PID", str(p.pid)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            raise SystemExit("chrome timed out: %s" % args[-1])
        log.close()
    finally:
        shutil.rmtree(prof, ignore_errors=True)


def file_url(p):
    return "file:///" + p.replace("\\", "/")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rsvp", default="", help="Microsoft Forms RSVP URL")
    ap.add_argument("--no-ship", action="store_true")
    a = ap.parse_args()
    if a.rsvp and not a.rsvp.startswith("https://"):
        raise SystemExit("refusing: --rsvp must be an https URL")

    rev, ink, mono = logos()
    tpl = open(os.path.join(HERE, "posters.tpl.html"), encoding="utf-8").read()
    subs = dict(FACTS, FONTS=fonts_css(), LOGO_REV=rev, LOGO_INK=ink, LOGO_MONO=mono,
                CANDLES=candles_svg(), TICKER=ticker(), QR=qr_block(a.rsvp))
    html = tpl
    for k, v in subs.items():
        html = html.replace("{{%s}}" % k, v)
    left = [t for t in ("{{",) if t in html.replace("{{BODYCLASS}}", "")]
    if left:
        raise SystemExit("unfilled placeholder in template")

    out = os.path.join(HERE, "out")
    os.makedirs(out, exist_ok=True)
    full = os.path.join(HERE, "posters.html")
    open(full, "w", encoding="utf-8").write(html.replace("{{BODYCLASS}}", ""))

    pngs = []
    for n in range(1, 6):
        solo = os.path.join(HERE, "_solo.html")
        hide = "<style>.poster{display:none}#p%d{display:block}</style></head>" % n
        open(solo, "w", encoding="utf-8").write(html.replace("{{BODYCLASS}}", "solo").replace("</head>", hide, 1))
        png = os.path.join(out, "poster-%02d.png" % n)
        if os.path.exists(png):
            os.remove(png)
        run_chrome(["--force-device-scale-factor=2", "--window-size=1080,1350",
                    "--virtual-time-budget=4000", "--screenshot=" + png, file_url(solo)])
        if not os.path.exists(png):
            raise SystemExit("render failed: poster %d" % n)
        pngs.append(png)
        print("  poster %d -> %s" % (n, os.path.relpath(png, HERE)))
    os.remove(os.path.join(HERE, "_solo.html"))

    pdf = os.path.join(HERE, "posters.pdf")
    tmp_pdf = pdf + ".tmp.pdf"
    run_chrome(["--no-pdf-header-footer", "--virtual-time-budget=4000", "--print-to-pdf=" + tmp_pdf,
                file_url(full)])
    if os.path.exists(tmp_pdf):
        os.replace(tmp_pdf, pdf)
        print("  pdf    -> posters.pdf")

    from PIL import Image
    thumbs = [Image.open(p).convert("RGB").resize((540, 675), Image.LANCZOS) for p in pngs]
    sheet = Image.new("RGB", (540 * 5 + 24 * 6, 675 + 48), (34, 38, 46))
    for i, t in enumerate(thumbs):
        sheet.paste(t, (24 + i * (540 + 24), 24))
    sheet.save(os.path.join(out, "contact-sheet.png"))
    print("  sheet  -> out/contact-sheet.png")

    if not a.rsvp:
        print("WARNING: no --rsvp URL; every poster shows 'RSVP link pending'. Do not post these.")
    if not a.no_ship:
        os.makedirs(SHIP, exist_ok=True)
        names = ["01-headliner", "02-save-the-date", "03-the-program", "04-the-conversation", "05-admit-one"]
        for p, nm in zip(pngs, names):
            shutil.copy(p, os.path.join(SHIP, "journey-%s.png" % nm))
        shutil.copy(os.path.join(out, "contact-sheet.png"), os.path.join(SHIP, "journey-contact-sheet.png"))
        if os.path.exists(pdf):
            shutil.copy(pdf, os.path.join(SHIP, "Unity-Journey-Posters-5-directions.pdf"))
        print("  shipped -> " + SHIP)


if __name__ == "__main__":
    main()
