# -*- coding: utf-8 -*-
"""Measure the banker-deck corpus: what a real pitch-book page is made of.

Per page (image + the text EDGAR files beside it):
  dark_bg       background luminance < 0.35
  accent_hues   chromatic colors covering >=1.5% of the page (greys/black/white excluded)
  ink           share of pixels that differ from the background
  photo_share   share of the page covered by photo-like texture blocks
  words         words of filed text on the page
  has_source    'Source:' / 'Sources:' line present
  has_note      'Note:' / 'Notes:' / footnote marker present
  units_line    '($ in millions' style unit statement present
  em_dashes     count of '—'
Writes stats.json (per page) and summary.json (per deck + corpus medians). No model calls.
"""
import glob, json, os, re, statistics as st, urllib.request, time
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
CORPUS = os.path.join(HERE, "corpus")
UA = {"User-Agent": "Kenneth Lionel astanwa@gmail.com"}


def page_texts(url):
    p = os.path.join(CORPUS, "_html_" + re.sub(r"\W", "_", url)[-60:] + ".htm")
    if not os.path.exists(p):
        time.sleep(0.15)
        html = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read().decode("latin-1")
        open(p, "w", encoding="utf-8").write(html)
    html = open(p, encoding="utf-8").read()
    parts = re.split(r"<img[^>]*>", html, flags=re.I)[1:]  # text AFTER each image belongs to that page
    out = []
    for part in parts:
        t = re.sub(r"<[^>]+>", " ", part)
        t = re.sub(r"&#(\d+);", lambda m: chr(int(m.group(1))), t)
        t = re.sub(r"&nbsp;|&amp;", " ", t)
        out.append(re.sub(r"\s+", " ", t).strip())
    return out


def lum(c):
    r, g, b = c[:3]
    return (0.2126 * r + 0.7152 * g + 0.0722 * b) / 255


def image_stats(path):
    im = Image.open(path).convert("RGB")
    im.thumbnail((400, 400))
    w, h = im.size
    q = im.quantize(colors=24, method=Image.Quantize.MEDIANCUT)
    pal = q.getpalette()
    counts = sorted(q.getcolors(), reverse=True)
    total = w * h
    bg = tuple(pal[counts[0][1] * 3: counts[0][1] * 3 + 3])
    accents = []
    for n, idx in counts:
        c = tuple(pal[idx * 3: idx * 3 + 3])
        mx, mn = max(c), min(c)
        sat = (mx - mn) / mx if mx else 0
        if n / total >= 0.015 and sat > 0.25 and mx > 40:
            accents.append("%02X%02X%02X" % c)
    px = im.load()
    diff = sum(1 for y in range(0, h, 2) for x in range(0, w, 2) if sum(abs(px[x, y][i] - bg[i]) for i in range(3)) > 40)
    ink = diff / ((w // 2 + 1) * (h // 2 + 1))
    # photo texture: 16px blocks with many distinct colors AND non-flat variance
    B, photo, blocks = 16, 0, 0
    for by in range(0, h - B, B):
        for bx in range(0, w - B, B):
            blocks += 1
            cs = set()
            vals = []
            for y in range(by, by + B, 2):
                for x in range(bx, bx + B, 2):
                    p = px[x, y]
                    cs.add((p[0] >> 3, p[1] >> 3, p[2] >> 3))
                    vals.append(sum(p) / 3)
            if len(cs) > 40 and st.pstdev(vals) > 18:
                photo += 1
    return {"dark_bg": lum(bg) < 0.35, "bg": "%02X%02X%02X" % bg, "accent_hues": accents,
            "ink": round(ink, 3), "photo_share": round(photo / max(blocks, 1), 3)}


def text_stats(t):
    return {"words": len(t.split()),
            "has_source": bool(re.search(r"\bSources?:", t)),
            "has_note": bool(re.search(r"\bNotes?:|\(\d\)|†", t)),
            "units_line": bool(re.search(r"\(\$ ?in (millions|billions|thousands)|\$MM|\$mm|\(\$[MB]", t)),
            "em_dashes": t.count("—"),
            "head": " ".join(t.split()[:14])}


def main():
    man = json.load(open(os.path.join(CORPUS, "manifest.json")))
    rows = []
    for tag, meta in man.items():
        if "url" not in meta:
            continue
        texts = page_texts(meta["url"])
        pages = sorted(glob.glob(os.path.join(CORPUS, tag, "page-*")))
        for i, p in enumerate(pages):
            r = {"deck": tag, "page": i + 1}
            r.update(image_stats(p))
            r.update(text_stats(texts[i] if i < len(texts) else ""))
            rows.append(r)
        print(tag, len(pages))
    json.dump(rows, open(os.path.join(HERE, "stats.json"), "w"), indent=1)

    def summ(rs):
        body = [r for r in rs if r["words"] > 25]  # skip cover/blank/divider pages
        return {
            "pages": len(rs),
            "dark_bg_share": round(sum(r["dark_bg"] for r in rs) / len(rs), 2),
            "median_accent_hues": st.median(len(r["accent_hues"]) for r in rs),
            "pages_with_photo(>10%)": round(sum(r["photo_share"] > 0.10 for r in rs) / len(rs), 2),
            "median_ink": round(st.median(r["ink"] for r in rs), 3),
            "median_words_body": st.median(r["words"] for r in body) if body else 0,
            "source_line_share_body": round(sum(r["has_source"] for r in body) / max(len(body), 1), 2),
            "note_share_body": round(sum(r["has_note"] for r in body) / max(len(body), 1), 2),
            "units_line_share_body": round(sum(r["units_line"] for r in body) / max(len(body), 1), 2),
            "em_dashes_per_body_page": round(sum(r["em_dashes"] for r in body) / max(len(body), 1), 2),
        }
    by = {}
    for r in rows:
        by.setdefault(r["deck"], []).append(r)
    out = {"corpus": summ(rows), "decks": {k: summ(v) for k, v in by.items()}}
    from collections import Counter
    out["corpus"]["top_accent_colors"] = Counter(c for r in rows for c in r["accent_hues"]).most_common(12)
    json.dump(out, open(os.path.join(HERE, "summary.json"), "w"), indent=1)
    print(json.dumps(out["corpus"], indent=1))


if __name__ == "__main__":
    main()
