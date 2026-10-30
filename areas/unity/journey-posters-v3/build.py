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
import importlib.util
import os
import re
import shutil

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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rsvp", default="")
    ap.add_argument("--no-ship", action="store_true")
    ap.add_argument("--only", default="", help="e.g. 11-15 or 12,17")
    ap.add_argument("--variant", default="", help="comma list of background variants, e.g. tower,floor,hall (adds class v-<name>)")
    ap.add_argument("--scale", type=int, default=2, help="device scale factor: 2 = 2160x2700, 3 = 3240x4050")
    ap.add_argument("--png", action="store_true", help="keep the lossless PNG next to the JPG")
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
