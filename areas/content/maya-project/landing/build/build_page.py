#!/usr/bin/env python3
"""
Build the Du Bois event landing page.

Inlines every asset as a data URI so the output is ONE portable file: it opens
from disk, pastes into a WordPress Custom HTML block, and publishes as an
artifact, with no media-library step and no broken-path risk. For production
WordPress the images should be swapped to media-library URLs -- see the
handoff note -- but the single file is what gets reviewed and approved first.

Also renders the 1200x630 Open Graph card. The live site has no OG tags at all,
so the five social posts running for this event currently render as bare links.
"""
import base64, mimetypes, os, re

HERE   = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")
OUT    = os.path.normpath(os.path.join(HERE, "..", "dubois-landing.html"))

# ══════════════════════════════════════════════════════════════════════════
# CONFIG -- the only lines anyone should need to edit.
# ══════════════════════════════════════════════════════════════════════════
EVENTBRITE = "https://www.eventbrite.com/e/1999852412400"
PAYPAL     = "https://www.paypal.com/donate/?hosted_button_id=L29J89SCVKQ5E"
# NOT YET KNOWN. Janis has not supplied the Givebutter campaign. Left as an
# obvious sentinel rather than a guess: the amount-deeplink code checks for
# "YOUR-CAMPAIGN" and degrades to a plain link until it is replaced.
GIVEBUTTER = "https://givebutter.com/YOUR-CAMPAIGN"
# ══════════════════════════════════════════════════════════════════════════


def data_uri(name):
    p = os.path.join(ASSETS, name)
    mime = mimetypes.guess_type(p)[0] or "application/octet-stream"
    if name.endswith(".svg"):
        mime = "image/svg+xml"
    return f"data:{mime};base64," + base64.b64encode(open(p, "rb").read()).decode()


def build_og_card():
    """
    1200x630 social card. Letterboxing the 4:5 key art into a 1.91:1 frame would
    waste two thirds of the width, so the card crops the photograph wide and sets
    the type beside it -- the same composition as the page hero.
    """
    from PIL import Image, ImageDraw, ImageFont, ImageFilter

    W, H = 1200, 630
    PAPER, INK, INK2, ACCENT = (246, 241, 232), (30, 27, 24), (100, 91, 80), (106, 67, 168)

    src = Image.open(os.path.join(ASSETS, "poster.jpg")).convert("RGB")
    # Crop to Du Bois himself and stop ABOVE the art's own title lockup. Including
    # it duplicates the headline set here in type, and lands half-cut at the card
    # edge. 495x600 is the 520:630 panel aspect, so nothing is squashed.
    art = src.crop((300, 30, 795, 630)).resize((520, H), Image.LANCZOS)

    card = Image.new("RGB", (W, H), PAPER)
    card.paste(art, (W - 520, 0))
    # feather the art's left edge into the paper so it reads as one composition
    for i in range(70):
        x = W - 520 + i
        a = 1 - i / 70.0
        col = card.crop((x, 0, x + 1, H))
        card.paste(Image.blend(col, Image.new("RGB", (1, H), PAPER), a), (x, 0))

    d = ImageDraw.Draw(card)

    def font(size, bold=False):
        for name in (("serifb.ttf", "georgiab.ttf") if bold else ("serif.ttf", "georgia.ttf")):
            for root in (r"C:\Windows\Fonts", "/usr/share/fonts/truetype/dejavu"):
                p = os.path.join(root, name)
                if os.path.exists(p):
                    return ImageFont.truetype(p, size)
        try:
            return ImageFont.truetype("DejaVuSerif-Bold.ttf" if bold else "DejaVuSerif.ttf", size)
        except Exception:
            return ImageFont.load_default()

    x, y = 64, 96
    d.text((x, y), "STORIES THAT CHANGE THE WORLD", font=font(17, True), fill=INK2)
    y += 44
    d.text((x, y), "W.E.B. Du Bois", font=font(72, True), fill=INK)
    y += 86
    d.text((x, y), "Rebel with a Cause", font=font(46), fill=INK2)
    y += 92
    d.line([(x, y), (x + 74, y)], fill=ACCENT, width=3)
    y += 34
    for line in ("Friday, October 9  ·  2–5 p.m.",
                 "CALS Ron Robinson Theater, Little Rock"):
        d.text((x, y), line, font=font(27), fill=INK)
        y += 40
    y += 14
    d.rounded_rectangle([x, y, x + 106, y + 44], radius=22, fill=ACCENT)
    d.text((x + 30, y + 10), "FREE", font=font(21, True), fill=(255, 255, 255))

    p = os.path.join(ASSETS, "dubois-og.jpg")
    card.save(p, "JPEG", quality=88, optimize=True, progressive=True)
    return p


print("open graph card ->")
og = build_og_card()
print(f"  dubois-og.jpg                1200x630  {os.path.getsize(og)//1024:>4} KB")

html = open(os.path.join(HERE, "page.template.html"), encoding="utf-8").read()
subs = {
    "__POSTER__":     data_uri("poster.jpg"),
    "__QUOTE__":      data_uri("quote.jpg"),
    "__RITA__":       data_uri("rita.jpg"),
    "__WADE__":       data_uri("wade.jpg"),
    "__CMP__":        data_uri("cmp.svg"),
    "__CALS__":       data_uri("cals.png"),
    "__NETFLIX__":    data_uri("netflix.svg"),
    "__EVENTBRITE__": EVENTBRITE,
    "__PAYPAL__":     PAYPAL,
    "__GIVEBUTTER__": GIVEBUTTER,
}
for k, v in subs.items():
    html = html.replace(k, v)

missing = sorted(set(re.findall(r"__[A-Z_]+__", html)))
if missing:
    raise SystemExit(f"unreplaced tokens left in output: {missing}")

open(OUT, "w", encoding="utf-8").write(html)
kb = os.path.getsize(OUT) / 1024
print(f"\npage ->\n  {os.path.basename(OUT):28s} {kb:.0f} KB  (self-contained, 0 external image requests)")
print(f"\nlive site for comparison: homepage 4,684 KB / 137 requests / 15.5 s to load")
