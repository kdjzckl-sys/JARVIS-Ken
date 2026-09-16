#!/usr/bin/env python3
"""
Crawl celebratemayaproject.org and dump each page's real content.

Deterministic extraction on purpose. The rebuild has to carry the organisation's
own words -- mission copy, a capital-campaign chair's letter, board names, an EIN
-- and a model paraphrasing them into a summary would quietly rewrite a nonprofit's
public statements. So this pulls text nodes with lxml and writes them verbatim;
judgement about what to keep happens later, against the dump, by a human-readable
diff rather than from memory.

Output: build/crawl/<slug>.md  plus  build/crawl/_index.json
"""
import json, os, re, sys
import requests
from lxml import html as LH

HERE = os.path.dirname(os.path.abspath(__file__))
OUT  = os.path.join(HERE, "crawl")
os.makedirs(OUT, exist_ok=True)

BASE = "https://celebratemayaproject.org"
PAGES = [
    "/", "/about-us/", "/our-partners-and-sponsors/", "/capitalcampaign/",
    "/donate/", "/celebrate-maya-project/events/", "/news-page/",
    "/our-photos/", "/our-videos/", "/contact-us/", "/volunteer/",
    "/become-a-volunteer/", "/terms-of-site/",
]
POSTS = [
    "/2026/03/09/2026-awards-luncheon/",
    "/2026/01/02/2026-new-year-message/",
    "/2025/10/05/friend-raiser-2025/",
    "/2025/03/24/celebratingmaya97/",
    "/2024/03/10/were-celebrating-10-years-of-growing-dreams-in-arkansas-communities/",
    "/2024/03/05/10-year-anniversary/",
    "/2023/07/13/help-build-the-dr-maya-angelou-home/",
    "/2023/07/13/celebrate-maya-project-welcomes-its-newest-advisory-board-member-tracy-chiles-mcghee/",
    "/2022/06/25/a-message-from-our-capital-campaign-chair-carolyn-allen/",
    "/2021/12/22/presidents-2021-giving-season-message/",
]

# Chrome UA: the site is behind a host that 403s a bare python-requests UA.
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36")

# Boilerplate that repeats on every page and only adds noise to the dump.
NOISE = re.compile(
    r"^(Home|Events|News & Media|About Us|Contact Us|Donate|News Page|Our Photos|"
    r"Our Videos|Our Partners|Our Capital Campaign|Become a Partner|Terms of Use|"
    r"Media Kit|Skip to content|Menu|Close|Search|Facebook|Twitter|Instagram|"
    r"LinkedIn|Send|Email|We hate spam, and we respect your privacy!|"
    r"Help support our cause today!|Click here!)$", re.I)


def clean(s):
    return re.sub(r"[ \s]+", " ", (s or "")).strip()


def slug(path):
    s = path.strip("/").replace("/", "-") or "home"
    return re.sub(r"[^a-z0-9\-]", "-", s.lower())[:80]


def scrape(path):
    url = BASE + path
    r = requests.get(url, headers={"User-Agent": UA}, timeout=45)
    r.raise_for_status()
    doc = LH.fromstring(r.content)

    for bad in doc.xpath("//script|//style|//noscript|//nav|//header|//footer"):
        bad.getparent().remove(bad)

    title = clean("".join(doc.xpath("//title/text()")))

    blocks, seen = [], set()
    for el in doc.xpath("//h1|//h2|//h3|//h4|//p|//li|//blockquote|//td"):
        t = clean(el.text_content())
        if not t or len(t) < 3 or NOISE.match(t) or t in seen:
            continue
        seen.add(t)
        tag = el.tag.lower()
        blocks.append(("#" * int(tag[1]) + " " + t) if tag.startswith("h") and tag[1].isdigit()
                      else ("- " + t if tag == "li" else t))

    imgs = []
    for im in doc.xpath("//img"):
        src = im.get("src") or im.get("data-src") or ""
        if not src or src.startswith("data:"):
            src = im.get("data-lazy-src") or src
        if src.startswith("data:") or not src:
            continue
        imgs.append({"src": src, "alt": clean(im.get("alt")), "w": im.get("width"), "h": im.get("height")})

    links = sorted({a.get("href") for a in doc.xpath("//a[@href]")
                    if a.get("href", "").startswith(("http", "/", "mailto:"))
                    and "celebratemayaproject.org" not in a.get("href", "")})

    return {"path": path, "url": url, "title": title, "bytes": len(r.content),
            "blocks": blocks, "images": imgs, "external_links": links}


index = []
for path in PAGES + POSTS:
    try:
        d = scrape(path)
    except Exception as e:
        print(f"  FAIL {path}: {e}", file=sys.stderr)
        continue
    name = slug(path)
    with open(os.path.join(OUT, name + ".md"), "w", encoding="utf-8") as f:
        f.write(f"<!-- {d['url']} | {d['title']} -->\n\n")
        f.write("\n\n".join(d["blocks"]))
        if d["images"]:
            f.write("\n\n<!-- IMAGES -->\n")
            for i in d["images"]:
                f.write(f"\n- {i['src']}  alt={i['alt']!r}")
        if d["external_links"]:
            f.write("\n\n<!-- EXTERNAL LINKS -->\n")
            for l in d["external_links"]:
                f.write(f"\n- {l}")
    index.append({"slug": name, "path": path, "title": d["title"],
                  "blocks": len(d["blocks"]), "images": len(d["images"]),
                  "chars": sum(len(b) for b in d["blocks"])})
    print(f"  {name:44s} {len(d['blocks']):>3} blocks  {len(d['images']):>2} imgs  {d['bytes']//1024:>4} KB")

json.dump(index, open(os.path.join(OUT, "_index.json"), "w"), indent=2)
print(f"\n{len(index)} pages -> {OUT}")
