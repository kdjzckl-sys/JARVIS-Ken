"""Wrap the artifact page (index.html, which has no doctype/head of its own) into a standalone
site for Vercel, in ./site. Deploy: cd site && vercel deploy --prod --yes

    py build_site.py
"""
import os, re, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, "site")
DOMAIN = "https://unity-leadership-fund.vercel.app"
FAVICON = os.path.join(HERE, "..", "..", "..", "web", "favicon.png")
PAYPAL = "https://www.paypal.com/donate/?hosted_button_id=F6FVT34YW294A"

src = open(os.path.join(HERE, "index.html"), encoding="utf-8").read()
title = re.search(r"<title>(.*?)</title>", src, re.S).group(1)
desc = re.search(r'<meta name="description" content="(.*?)">', src, re.S).group(1)
# head-only lines move into <head>; everything from the first <header> on is body
head_part, body_part = src.split("<header", 1)
body_part = "<header" + body_part
head_part = head_part.replace(f"<title>{title}</title>", "")
head_part = head_part.replace('<meta name="claude:viewport-fit-sides" content="cover">', "")
head_part = re.sub(r'<meta name="description" content=".*?">', "", head_part, flags=re.S)

page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0F0E0D">
<link rel="icon" type="image/png" href="/favicon.png">
<meta property="og:type" content="website">
<meta property="og:url" content="{DOMAIN}/">
<meta property="og:title" content="Open the Next Door · Unity: Leadership in Action">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{DOMAIN}/assets/soho-networking.jpg">
<meta name="twitter:card" content="summary_large_image">
<style>[hidden]{{display:none!important}} img{{max-width:100%}}</style>
{head_part.strip()}
</head>
<body>
{body_part.strip()}
</body>
</html>
"""

VERCEL_JSON = """{
  "cleanUrls": true,
  "redirects": [
    { "source": "/give", "destination": "%s", "permanent": false }
  ],
  "headers": [
    { "source": "/(.*)", "headers": [
      { "key": "X-Content-Type-Options", "value": "nosniff" },
      { "key": "Referrer-Policy", "value": "strict-origin-when-cross-origin" },
      { "key": "X-Frame-Options", "value": "DENY" }
    ]}
  ]
}
""" % PAYPAL

# keep .vercel/ (the project link) across rebuilds; replace everything else
os.makedirs(SITE, exist_ok=True)
for name in os.listdir(SITE):
    if name == ".vercel":
        continue
    p = os.path.join(SITE, name)
    shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
os.makedirs(os.path.join(SITE, "assets"))

with open(os.path.join(SITE, "index.html"), "w", encoding="utf-8", newline="") as fh:
    fh.write(page)
with open(os.path.join(SITE, "vercel.json"), "w", encoding="utf-8", newline="") as fh:
    fh.write(VERCEL_JSON)
for f in ("ut-lockup-reversed.svg", "donate-qr.svg", "soho-networking.jpg",
          "bentonville-blue-hour-1920.jpg", "bentonville-blue-hour-960.jpg",
          "unity-summit-bentonville-1080.mp4"):  # gitignored; re-download from Frame.io if missing (see .gitignore)
    shutil.copy(os.path.join(HERE, "assets", f), os.path.join(SITE, "assets", f))
shutil.copy(os.path.join(HERE, "Unity-LA-Donate-QR.png"), os.path.join(SITE, "qr.png"))
shutil.copy(FAVICON, os.path.join(SITE, "favicon.png"))

print("built", SITE)
for root, dirs, files in os.walk(SITE):
    dirs[:] = [d for d in dirs if d != ".vercel"]
    for f in files:
        p = os.path.join(root, f)
        print(f"  {os.path.relpath(p, SITE)}  {os.path.getsize(p)}")
