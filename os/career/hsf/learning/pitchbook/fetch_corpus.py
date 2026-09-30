# -*- coding: utf-8 -*-
"""Pull real banker board decks ("discussion materials") from EDGAR SC 13E-3 exhibits.

These are the only bank pitch-book pages that are public by law: going-private deals must
file the financial advisor's board materials as EX-99.(c) exhibits. EDGAR stores most of
them as HTML wrapping one JPG per page, so each page arrives as an image we can measure.

Usage:  py fetch_corpus.py            -> corpus/<tag>/page-NNN.jpg + corpus/manifest.json
SEC fair-access: declared User-Agent, <=10 req/s (we sleep 0.15s).
"""
import json, os, re, time, urllib.request

UA = {"User-Agent": "Kenneth Lionel astanwa@gmail.com"}
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "corpus")

# tag -> (accession:file) chosen from EDGAR full-text search for each bank + "discussion materials"
EXHIBITS = {
    "goldman_covetrus_2022": "0001193125-22-213042:d377047dex99c10.htm",
    "lazard_covetrus_2022": "0001193125-22-213042:d377047dex99c3.htm",
    "morganstanley_manitex_2024": "0001193125-24-250624:d852618dex99c3.htm",
    "jpmorgan_inovalon_2021": "0001193125-21-295666:d218327dex99civ.htm",
    "evercore_continental_2022": "0001193125-22-278482:d273943dex99c2b.htm",
    "centerview_wba_2025": "0001193125-25-135574:d946494dex99c3.htm",
    "centerview_endeavor_2024": "0001193125-24-223785:d847171dex99c2.htm",
    "moelis_astra_2024": "0001193125-24-133385:d681503dex99c4.htm",
    "bofa_sisecam_2023": "0001140361-23-008785:ny20007737x1_exc11.htm",
    "goldman_janus_2026": "0001104659-26-026215:tm2534023d18_ex99-cx.htm",
}


def get(url):
    time.sleep(0.15)
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return r.read()


def ciks_for(adsh):
    q = f"https://efts.sec.gov/LATEST/search-index?q=%22{adsh}%22"
    try:
        hits = json.loads(get(q))["hits"]["hits"]
        for h in hits:
            if h["_id"].startswith(adsh):
                return [c.lstrip("0") for c in h["_source"]["ciks"]]
    except Exception:
        pass
    return []



def main():
    os.makedirs(OUT, exist_ok=True)
    manifest = {}
    for tag, ref in EXHIBITS.items():
        adsh, fname = ref.split(":")
        nodash = adsh.replace("-", "")
        d = os.path.join(OUT, tag)
        if os.path.isdir(d) and any(n.endswith(".jpg") for n in os.listdir(d)):
            manifest[tag] = {"ref": ref, "pages": len([n for n in os.listdir(d) if n.endswith(".jpg")]), "cached": True}
            continue
        html, base = None, None
        for cik in ciks_for(adsh):
            base = f"https://www.sec.gov/Archives/edgar/data/{cik}/{nodash}/"
            try:
                html = get(base + fname).decode("latin-1")
                break
            except Exception:
                html = None
        if html is None:
            print("MISS", tag); manifest[tag] = {"ref": ref, "error": "not fetched"}; continue
        imgs = re.findall(r'<img[^>]+src="([^"]+)"', html, re.I)
        os.makedirs(d, exist_ok=True)
        n = 0
        for src in imgs:
            try:
                data = get(base + src)
            except Exception as e:
                continue
            n += 1
            ext = os.path.splitext(src)[1].lower() or ".jpg"
            with open(os.path.join(d, f"page-{n:03d}{ext}"), "wb") as f:
                f.write(data)
        text_words = len(re.sub(r"<[^>]+>", " ", html).split())
        manifest[tag] = {"ref": ref, "url": base + fname, "pages": n, "html_words": text_words}
        print(tag, n, "images", text_words, "html words")
    with open(os.path.join(OUT, "manifest.json"), "w") as f:
        json.dump(manifest, f, indent=2)


if __name__ == "__main__":
    main()
