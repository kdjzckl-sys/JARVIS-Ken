"""Build the twenty v3 Journey (Mon Nov 9) posters, numbered 11-30.

    py prep.py                    # once: the coarse screenprint halftone (other assets come from v2)
    py build.py                   # all twenty -> out/, contact sheets, ships to Downloads/Unity-Journey-Posters/v3/
    py build.py --only 11-15      # a batch, for iteration (no sheet, no ship)
    py build.py --rsvp https://forms.office.com/r/XXXX   # needs segno

Facts, fonts, QR and the Chrome runner come from ../journey-posters/build.py; the logo, registration
mark and guilloche generators come from ../journey-posters-v2/build.py. Change FACTS in v1, never here.
Image assets are read from ../journey-posters-v2/assets/ and ../journey-posters/assets/.
"""
import argparse
import html as htmllib
import importlib.util
import json
import os
import re
import shutil
import subprocess
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
UNITY = os.path.dirname(HERE)


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


v1 = load("journey_v1", os.path.join(UNITY, "journey-posters", "build.py"))
v2 = load("journey_v2", os.path.join(UNITY, "journey-posters-v2", "build.py"))

SHIP = os.path.join(v1.SHIP, "v3")
NAMES = {
    11: "letterpress", 12: "screenprint", 13: "split-flap", 14: "boarding-pass", 15: "order-ticket",
    16: "film-strip", 17: "magazine", 18: "memo", 19: "ink-stamps", 20: "blueprint",
    21: "bauhaus", 22: "type-only", 23: "calendar", 24: "postcard", 25: "record-sleeve",
    26: "gallery-wall", 27: "envelope", 28: "receipt", 29: "trading-card", 30: "swiss-numerals",
}
NAVY, GOLD = "#0E1526", "#FFC426"

# Posters whose layout is asserted before every render (13 has been re-laid out by hand several times).
# Every direct child of the poster must sit inside the housing and clear every other child; decoration
# that is meant to sit under or over everything is listed in DECOR.
CHECKED = {13: {"housing": (36, 36, 1044, 1314), "role_lines": 1, "max_right": {"role": 750}}}
DECOR = re.compile(r"^(housing|bgfx|glare|grain-soft|grain)$")
MEASURE_JS = """<script>
document.fonts.ready.then(function () {
  var sec = document.getElementById('p%d'), o = sec.getBoundingClientRect(), items = [], imgs = [], role = null;
  Array.prototype.forEach.call(sec.children, function (el, i) {
    var cls = typeof el.className === 'string' ? el.className : '';
    if (getComputedStyle(el).display === 'none') return;
    var r = el.getBoundingClientRect();
    items.push({i: i, cls: cls, text: (el.textContent || '').replace(/\\s+/g, ' ').trim().slice(0, 28),
                x0: r.left - o.left, y0: r.top - o.top, x1: r.right - o.left, y1: r.bottom - o.top});
  });
  sec.querySelectorAll('.mark img').forEach(function (im) {
    var r = im.getBoundingClientRect();
    imgs.push({src: im.getAttribute('src'), w: r.width, h: r.height, nw: im.naturalWidth, nh: im.naturalHeight});
  });
  var re_ = sec.querySelector('.role');
  if (re_) role = re_.getBoundingClientRect().height / parseFloat(getComputedStyle(re_).lineHeight);
  var pre = document.createElement('pre');
  pre.id = '__measure';
  pre.textContent = JSON.stringify({items: items, imgs: imgs, role_lines: role});
  document.body.appendChild(pre);
});
</script></body>"""


def parse_only(s):
    if not s:
        return sorted(NAMES)
    out = []
    for part in s.split(","):
        if "-" in part:
            a, b = part.split("-")
            out += list(range(int(a), int(b) + 1))
        else:
            out.append(int(part))
    return out


def sheet(pngs, path, cols):
    from PIL import Image
    w, h, g = 432, 540, 20
    rows = (len(pngs) + cols - 1) // cols
    s = Image.new("RGB", (cols * w + (cols + 1) * g, rows * h + (rows + 1) * g), (34, 38, 46))
    for i, p in enumerate(pngs):
        t = Image.open(p).convert("RGB").resize((w, h), Image.LANCZOS)
        s.paste(t, (g + (i % cols) * (w + g), g + (i // cols) * (h + g)))
    s.save(path, quality=90)


def measure(n, page, scale):
    """Lay the poster out in headless Chrome and assert its geometry. Returns the report lines."""
    spec = CHECKED[n]
    solo = os.path.join(HERE, "_measure.html")
    open(solo, "w", encoding="utf-8").write(page.replace("</body>", MEASURE_JS % n, 1))
    m = None
    try:
        # Under memory pressure a headless Chrome can hang; its child processes then hold stdout open, so a
        # plain timeout never returns. Kill the whole tree and retry.
        for attempt in range(3):
            prof = tempfile.mkdtemp(prefix="ut-measure-")
            p = subprocess.Popen([v1.CHROME, "--headless=new", "--disable-gpu", "--no-sandbox", "--hide-scrollbars",
                                  "--user-data-dir=" + prof, "--window-size=1080,1350", "--virtual-time-budget=5000",
                                  "--dump-dom", v1.file_url(solo)],
                                 stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, encoding="utf-8", errors="replace")
            try:
                out, _ = p.communicate(timeout=60)
            except subprocess.TimeoutExpired:
                subprocess.run(["taskkill", "/T", "/F", "/PID", str(p.pid)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                out = ""
            shutil.rmtree(prof, ignore_errors=True)
            m = re.search(r'<pre id="__measure">(.*?)</pre>', out, re.S)
            if m:
                break
            print("  poster %d: measurement attempt %d got no result, retrying" % (n, attempt + 1), flush=True)
    finally:
        os.remove(solo)
    if not m:
        raise SystemExit("poster %d: measurement did not run" % n)
    data = json.loads(htmllib.unescape(m.group(1)))
    items = [it for it in data["items"] if not DECOR.match(it["cls"])]
    bad, report = [], []
    hx0, hy0, hx1, hy1 = spec["housing"]
    for it in items:
        if it["x0"] < hx0 - .5 or it["y0"] < hy0 - .5 or it["x1"] > hx1 + .5 or it["y1"] > hy1 + .5:
            bad.append("outside housing: %s '%s' %s" % (it["cls"], it["text"], [round(it[k]) for k in ("x0", "y0", "x1", "y1")]))
    for i, a in enumerate(items):
        for b in items[i + 1:]:
            if a["x0"] < b["x1"] - .5 and b["x0"] < a["x1"] - .5 and a["y0"] < b["y1"] - .5 and b["y0"] < a["y1"] - .5:
                bad.append("overlap: %s '%s' x %s '%s'" % (a["cls"], a["text"], b["cls"], b["text"]))
    lines = data["role_lines"]
    if spec.get("role_lines") and (lines is None or round(lines) != spec["role_lines"]):
        bad.append("title runs %s lines, want %d" % (lines, spec["role_lines"]))
    report.append("title lines: %s" % (round(lines, 2) if lines else lines))
    for cls, xmax in spec.get("max_right", {}).items():
        for it in items:
            if it["cls"] == cls:
                report.append("%s spans x %.0f-%.0f (limit %d)" % (cls, it["x0"], it["x1"], xmax))
                if it["x1"] > xmax:
                    bad.append("%s ends at x=%.0f, past %d" % (cls, it["x1"], xmax))
    low = max(it["y1"] for it in items)
    report.append("lowest content bottom %.0f, housing bottom %d (slack %.0f)" % (low, hy1, hy1 - low))
    for im in data["imgs"]:
        need = (im["w"] * scale, im["h"] * scale)
        ok = im["nw"] >= need[0] - 1 and im["nh"] >= need[1] - 1
        report.append("logo %-34s placed %3.0fx%3.0f  source %4dx%4d  %s" % (
            im["src"].split("/")[-1], im["w"], im["h"], im["nw"], im["nh"],
            "1:1 or finer at %dx" % scale if ok else "UPSCALED at %dx: needs a bigger source" % scale))
    if bad:
        raise SystemExit("poster %d layout check failed:\n  " % n + "\n  ".join(bad + report))
    return report


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rsvp", default="")
    ap.add_argument("--no-ship", action="store_true")
    ap.add_argument("--only", default="", help="e.g. 11-15 or 12,17")
    ap.add_argument("--variant", default="", help="comma list of background variants, e.g. tower,floor,hall (adds class v-<name>)")
    ap.add_argument("--scale", type=int, default=2, help="device scale factor: 2 = 2160x2700, 3 = 3240x4050")
    ap.add_argument("--png", action="store_true", help="keep the lossless PNG next to the JPG")
    ap.add_argument("--measure", action="store_true", help="only run the layout check on the CHECKED posters, render nothing")
    a = ap.parse_args()
    if a.rsvp and not a.rsvp.startswith("https://"):
        raise SystemExit("refusing: --rsvp must be an https URL")

    subs = dict(v1.FACTS, FONTS=v1.fonts_css(), QR=v1.qr_block(a.rsvp),
                LOGO_NAVY=v2.logo(NAVY, NAVY), LOGO_NAVY_GOLD=v2.logo(NAVY, "#E0A400"),
                LOGO_PAPER=v2.logo("#EDEAE1", GOLD), LOGO_INK=v2.logo("#16161A", "#16161A"),
                LOGO_WHITE=v2.logo("#FFFFFF", "#FFFFFF"), LOGO_GOLD=v2.logo(GOLD, GOLD),
                LOGO_CREAM=v2.logo("#F4EFE3", "#F4EFE3"), LOGO_PAPER_NAVY=v2.logo("#F3EEE2", NAVY),
                REG=v2.reg_mark(), REG_WHITE=v2.reg_mark(col="#DCE6F5"),
                BAND_H=v2.guilloche_band(700, 22, sw=.6),
                MEDAL=v2.oval_guilloche(40, 40, waves=28, lines=6, amp=7, sw=.45),
                OVAL_GOLD=v2.oval_guilloche(150, 150, col="#8A6300", waves=60, lines=8, amp=8, sw=.5))
    html = open(os.path.join(HERE, "posters.tpl.html"), encoding="utf-8").read()
    for k, v in subs.items():
        html = html.replace("{{%s}}" % k, v)
    rest = html.replace("{{BODYCLASS}}", "")
    if "{{" in rest:
        raise SystemExit("unfilled placeholder: " + rest[rest.index("{{"):][:40])

    out = os.path.join(HERE, "out")
    os.makedirs(out, exist_ok=True)
    open(os.path.join(HERE, "posters.html"), "w", encoding="utf-8").write(rest)

    nums = parse_only(a.only)
    # Chrome renders a missing image as a broken box and still writes the screenshot, so check first.
    for n in nums:
        sec = html.split('id="p%d"' % n, 1)[1].split("<section", 1)[0]
        missing = [s for s in re.findall(r'src="([^":]+)"', sec) if not os.path.exists(os.path.join(HERE, s))]
        if missing:
            raise SystemExit("poster %d: missing image(s): %s" % (n, ", ".join(missing)))
    for n in nums:
        if n in CHECKED:
            page = html.replace("{{BODYCLASS}}", "solo").replace(
                "</head>", "<style>.poster{display:none}#p%d{display:block}</style></head>" % n, 1)
            for line in measure(n, page, a.scale):
                print("  poster %d: %s" % (n, line), flush=True)
    if a.measure:
        return
    pngs = []
    variants = [v.strip() for v in a.variant.split(",") if v.strip()] or [""]
    for n, var in [(n, v) for n in nums for v in variants]:
        solo = os.path.join(HERE, "_solo.html")
        hide = "<style>.poster{display:none}#p%d{display:block}</style></head>" % n
        page = html.replace("{{BODYCLASS}}", "solo").replace("</head>", hide, 1)
        if var:
            sec = '<section class="poster" id="p%d">' % n
            if sec not in page:
                raise SystemExit("poster %d: cannot apply variant %s" % (n, var))
            page = page.replace(sec, '<section class="poster v-%s" id="p%d">' % (var, n), 1)
        open(solo, "w", encoding="utf-8").write(page)
        tag = "%02d%s" % (n, "-" + var if var else "")
        png = os.path.join(out, "poster-%s.png" % tag)
        for old in (png, png[:-4] + ".jpg"):
            if os.path.exists(old):
                os.remove(old)
        # Under memory pressure Chrome sometimes exits leaving a 0-byte PNG; retry those.
        for attempt in range(4):
            v1.run_chrome(["--force-device-scale-factor=%d" % a.scale, "--window-size=1080,1350",
                           "--virtual-time-budget=5000", "--screenshot=" + png, v1.file_url(solo)])
            if os.path.exists(png) and os.path.getsize(png) > 0:
                break
            print("  poster %d: empty render, retry %d" % (n, attempt + 1), flush=True)
        else:
            raise SystemExit("render failed: poster %d (check free disk space on C:)" % n)
        # C: runs near full on this box, so keep a q93 JPG (~1.3 MB) instead of the 6 MB PNG.
        from PIL import Image
        jpg = png[:-4] + ".jpg"
        Image.open(png).convert("RGB").save(jpg, quality=95 if a.scale > 2 else 93, subsampling=0, optimize=True)
        if not a.png:
            os.remove(png)
        pngs.append(jpg)
        print("  poster %d -> out/poster-%s.jpg" % (n, tag), flush=True)
    os.remove(os.path.join(HERE, "_solo.html"))
    if a.only:
        sheet(pngs, os.path.join(out, "batch.jpg"), 5)
        print("  batch  -> out/batch.jpg")
        return

    for i in range(0, 20, 5):
        sheet(pngs[i:i + 5], os.path.join(out, "sheet-%02d-%02d.jpg" % (nums[i], nums[i + 4])), 5)
    sheet(pngs, os.path.join(out, "contact-sheet.jpg"), 5)
    print("  sheets -> out/contact-sheet.jpg + 4 batch sheets")

    if not a.rsvp:
        print("WARNING: no --rsvp URL; every poster shows 'RSVP link pending'. Do not post these.")
    if not a.no_ship:
        os.makedirs(SHIP, exist_ok=True)
        for p, n in zip(pngs, nums):
            shutil.copy(p, os.path.join(SHIP, "journey-%02d-%s.jpg" % (n, NAMES[n])))
        shutil.copy(os.path.join(out, "contact-sheet.jpg"), os.path.join(SHIP, "journey-v3-contact-sheet.jpg"))
        print("  shipped -> " + SHIP)


if __name__ == "__main__":
    main()
