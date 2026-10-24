"""Static predeploy checks on a site checkout (Class C, read-only):
internal links resolve (cleanUrls), no service price on any reachable page,
every Calendly link carries utm_source, noindex pages are not in the sitemap."""
import json
import re
import sys
from pathlib import Path

root = Path(sys.argv[1])
vj = json.loads((root / "vercel.json").read_text(encoding="utf-8"))
redirected = {r["source"].rstrip("/") for r in vj.get("redirects", []) if ":" not in r["source"]}
rewrites = {r["source"] for r in vj.get("rewrites", [])}
pages = [p for p in root.rglob("*.html") if ".git" not in p.parts and "node_modules" not in p.parts]


def url_of(p: Path) -> str:
    rel = p.relative_to(root).as_posix()
    if rel == "index.html":
        return "/"
    if rel.endswith("/index.html"):
        return "/" + rel[: -len("/index.html")]
    return "/" + rel[: -len(".html")]


def resolves(href: str) -> bool:
    path = href.split("#")[0].split("?")[0]
    if not path or path == "/":
        return True
    path = path.rstrip("/")
    if path in redirected or path in rewrites:
        return True
    f = root / path.lstrip("/")
    return f.is_file() or f.with_suffix(".html").is_file() or (f / "index.html").is_file()


broken, prices, cal_no_utm, reach = [], [], [], []
price_re = re.compile(r"\$\s?2,?499|\$\s?[0-9],?[0-9]{3}\s*(?:/|per)\s*(?:mo|month|project|engagement)", re.I)
for p in pages:
    u = url_of(p)
    reachable = u not in redirected
    t = p.read_text(encoding="utf-8", errors="replace")
    for href in re.findall(r'href="([^"]+)"', t):
        if href.startswith(("http", "mailto:", "tel:", "#", "javascript:", "data:")):
            if "calendly.com" in href and "utm_source" not in href:
                cal_no_utm.append((u, href[:90]))
            continue
        if href.startswith("/") and not resolves(href):
            broken.append((u, href))
    for src in re.findall(r'(?:src|href)="(/[^"]+\.(?:css|js|png|jpg|jpeg|webp|svg|ico|woff2?))"', t):
        if not (root / src.lstrip("/")).is_file():
            broken.append((u, src))
    if reachable and price_re.search(t):
        prices.append((u, price_re.findall(t)[:3]))
    # robots meta only: the word "noindex" also appears in HTML comments (false positive 2026-10-23)
    robots_noindex = re.search(r'<meta[^>]+name=["\']robots["\'][^>]*content=["\'][^"\']*noindex', t, re.I) or \
        re.search(r'<meta[^>]+content=["\'][^"\']*noindex[^>]*name=["\']robots["\']', t, re.I)
    reach.append((u, reachable, bool(robots_noindex)))

sm = (root / "sitemap.xml").read_text(encoding="utf-8")
sm_urls = {re.sub(r"https://[^/]+", "", m).rstrip("/") or "/" for m in re.findall(r"<loc>([^<]+)</loc>", sm)}
noindex_in_sitemap = [u for u, r, ni in reach if ni and u in sm_urls]
sm_missing = [u for u in sm_urls if not resolves(u)]

print(f"pages={len(pages)} reachable={sum(1 for _, r, _ in reach if r)} sitemap_urls={len(sm_urls)}")
print("BROKEN internal links/assets:", len(broken)); [print("  ", b) for b in broken[:25]]
print("PRICE on reachable pages:", len(prices)); [print("  ", x) for x in prices]
print("Calendly links without utm_source:", len(cal_no_utm)); [print("  ", x) for x in cal_no_utm[:10]]
print("noindex pages listed in sitemap:", noindex_in_sitemap)
print("sitemap URLs that do not resolve:", sm_missing)
for must in ("/course", "/tuesday-test"):
    print(f"{must}: resolves={resolves(must)} in_sitemap={must in sm_urls}")
