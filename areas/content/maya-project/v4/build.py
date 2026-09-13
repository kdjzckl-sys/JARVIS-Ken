#!/usr/bin/env python3
"""
Build the Du Bois screening post images with the cosponsor logo band.

One card = 1080 x 1350 (Instagram 4:5). The supplied film art is never
overprinted -- it is matted on paper stock and the cosponsor lockup sits in a
band beneath it. The film's own American Masters / PBS credit stays intact.

Usage:  python build.py
Output: out/*.png
"""

import base64
import mimetypes
import os
import shutil
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.join(HERE, "assets", "art")
LOGO = os.path.join(HERE, "assets", "logos")
PHOTO = os.path.join(HERE, "assets", "photos")
OUT = os.path.join(HERE, "out")
TMP = os.path.join(HERE, ".render")
# Chrome profile dirs live in the OS temp dir, not here. A killed Chrome keeps
# a lock on its profile for a while, and on 2026-09-12 a leftover profile under
# .render made the whole staging dir undeletable and blocked the next build.
PROFILES = os.path.join(tempfile.gettempdir(), "dubois-render-profiles")

CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

W, H = 1080, 1350
POSTER_W, POSTER_H = 880, 1100
TOP = 50
RENDER_TIMEOUT = 120   # seconds; a card that misses this is a real failure


def data_uri(path):
    mime = mimetypes.guess_type(path)[0] or "application/octet-stream"
    if path.lower().endswith(".svg"):
        mime = "image/svg+xml"
    with open(path, "rb") as fh:
        return f"data:{mime};base64," + base64.b64encode(fh.read()).decode()


def logo_row():
    """The cosponsor lockup: CMP (host) - CALS - Netflix.

    Heights are optically balanced, not mathematically equal: a wordmark reads
    larger than a mark-plus-wordmark at the same pixel height.
    """
    cmp_u = data_uri(os.path.join(LOGO, "cmp.svg"))
    cals_u = data_uri(os.path.join(LOGO, "cals.png"))
    nflx_u = data_uri(os.path.join(LOGO, "netflix.svg"))
    return f"""
      <div class="logos">
        <img class="l-cmp"  src="{cmp_u}"  alt="Celebrate! Maya Project">
        <span class="dot"></span>
        <img class="l-cals" src="{cals_u}" alt="Central Arkansas Library System">
        <span class="dot"></span>
        <img class="l-nflx" src="{nflx_u}" alt="Netflix">
      </div>"""


CSS = f"""
*{{box-sizing:border-box;margin:0;padding:0;}}
html,body{{width:{W}px;height:{H}px;overflow:hidden;}}
body{{
  background:#F7F2E8;
  font-family:"IBM Plex Mono",ui-monospace,Consolas,monospace;
  -webkit-font-smoothing:antialiased;
  display:flex;flex-direction:column;align-items:center;
  padding-top:{TOP}px;
}}
.poster{{
  width:{POSTER_W}px;height:{POSTER_H}px;
  object-fit:cover;display:block;
  box-shadow:0 2px 0 rgba(30,27,24,.10), 0 18px 44px rgba(53,42,26,.18);
  outline:1px solid rgba(30,27,24,.16);outline-offset:-1px;
}}
.duo{{
  width:{POSTER_W}px;height:{POSTER_H}px;
  display:flex;flex-direction:column;gap:26px;
  background:#1E1B18;padding:34px;
  box-shadow:0 2px 0 rgba(30,27,24,.10), 0 18px 44px rgba(53,42,26,.18);
}}
.duo .eyebrow{{
  font-size:15px;letter-spacing:.24em;text-transform:uppercase;
  color:#C9A227;font-weight:600;text-align:center;
}}
.duo .pair{{display:flex;gap:24px;flex:1;min-height:0;}}
.duo figure{{flex:1;display:flex;flex-direction:column;min-width:0;}}
.duo img{{
  width:100%;flex:1;min-height:0;object-fit:cover;object-position:50% 22%;
  filter:contrast(1.03) saturate(1.04);
  border:1px solid rgba(235,225,206,.22);
}}
.duo figcaption{{padding-top:16px;color:#EBE1CE;}}
.duo .nm{{
  font-family:"Big Shoulders Display","Arial Narrow",sans-serif;
  font-size:44px;font-weight:800;line-height:.94;letter-spacing:.01em;
  text-transform:uppercase;
}}
.duo .rl{{
  font-size:14px;line-height:1.45;color:#B7AC96;padding-top:8px;
  letter-spacing:.02em;
}}
.duo .film{{
  border-top:1px solid rgba(235,225,206,.20);padding-top:18px;text-align:center;
}}
.duo .film b{{
  font-family:"Big Shoulders Display","Arial Narrow",sans-serif;
  display:block;font-size:34px;font-weight:700;letter-spacing:.02em;
  text-transform:uppercase;color:#EBE1CE;line-height:1;
}}
.duo .film span{{
  display:block;font-size:13px;letter-spacing:.2em;text-transform:uppercase;
  color:#8A8072;padding-top:9px;
}}

.band{{
  width:{POSTER_W}px;flex:1;
  display:flex;flex-direction:column;align-items:center;justify-content:center;
  border-top:1px solid #D9CEB8;margin-top:24px;
}}
.band .lbl{{
  font-size:13px;letter-spacing:.30em;text-transform:uppercase;
  color:#8A8072;font-weight:500;padding-bottom:20px;
}}
.logos{{display:flex;align-items:center;justify-content:center;gap:30px;}}
.logos img{{display:block;}}
.l-cmp {{height:48px;}}
.l-cals{{height:76px;}}
.l-nflx{{height:31px;}}
.dot{{
  width:5px;height:5px;border-radius:50%;background:#CFC3AC;flex:none;
}}

/* Day-of card only. The Oct 9 reminder used the same art as the Sept 14
   announcement and hashed identically -- the same accounts would post the same
   picture 25 days apart. The art is still never overprinted; the poster is
   scaled down on this card alone and a dateline sits on the paper beneath it. */
body.dayof{{padding-top:34px;}}
body.dayof .poster{{width:760px;height:950px;}}
body.dayof .band{{width:760px;margin-top:18px;}}
body.bare{{justify-content:center;padding-top:0;}}
.dateline{{
  width:760px;text-align:center;padding-top:26px;
}}
.dateline .today{{
  font-family:"Big Shoulders Display","Arial Narrow",sans-serif;
  font-size:104px;font-weight:800;line-height:.86;letter-spacing:.05em;
  text-transform:uppercase;color:#1E1B18;
}}
.dateline .rule{{
  width:96px;height:3px;background:#C9A227;margin:18px auto 0;
}}
.dateline .when{{
  font-size:18px;font-weight:600;letter-spacing:.13em;text-transform:uppercase;
  color:#1E1B18;padding-top:18px;
}}
.dateline .where{{
  font-size:14px;letter-spacing:.11em;text-transform:uppercase;
  color:#8A8072;padding-top:9px;
}}
"""

HEAD = f"""<!doctype html><html><head><meta charset="utf-8">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@700;800&family=IBM+Plex+Mono:wght@400;500;600&display=swap">
<style>{CSS}</style></head>"""

TAIL = "</body></html>"


def poster_card(art_file):
    return HEAD + "<body>" + f'<img class="poster" src="{data_uri(os.path.join(ART, art_file))}" alt="">' \
        + f'<div class="band"><div class="lbl">Presented by</div>{logo_row()}</div>' + TAIL


def duo_card(left, right):
    (lf, ln, lr) = left
    (rf, rn, rr) = right
    return HEAD + f"""<body>
<div class="duo">
  <div class="eyebrow">In conversation &middot; October 9</div>
  <div class="pair">
    <figure>
      <img src="{data_uri(os.path.join(PHOTO, lf))}" alt="{ln}">
      <figcaption><div class="nm">{ln}</div><div class="rl">{lr}</div></figcaption>
    </figure>
    <figure>
      <img src="{data_uri(os.path.join(PHOTO, rf))}" alt="{rn}">
      <figcaption><div class="nm">{rn}</div><div class="rl">{rr}</div></figcaption>
    </figure>
  </div>
  <div class="film">
    <b>W.E.B. Du Bois: Rebel with a Cause</b>
    <span>Screening &amp; conversation &middot; CALS Ron Robinson Theater</span>
  </div>
</div>
<div class="band"><div class="lbl">Presented by</div>{logo_row()}</div>""" + TAIL


def dayof_card(art_file):
    """Oct 9, 8 a.m. -- the reminder card.

    Identical art to the Sept 14 announcement, so without a dateline the two
    files hash the same and the client posts the same picture twice, 25 days
    apart. The art is still never overprinted: the poster scales down and the
    date sits on the paper below it, above the cosponsor band.
    """
    return HEAD + '<body class="dayof">'         + f'<img class="poster" src="{data_uri(os.path.join(ART, art_file))}" alt="">'         + """
<div class="dateline">
  <div class="today">Today</div>
  <div class="rule"></div>
  <div class="when">Friday, October 9 &middot; 2&ndash;5 p.m. &middot; Doors 1:30</div>
  <div class="where">CALS Ron Robinson Theater &middot; Little Rock</div>
</div>"""         + f'<div class="band"><div class="lbl">Presented by</div>{logo_row()}</div>' + TAIL


def bare_card(art_file):
    """The same card with no cosponsor band -- the contingency, not the deliverable.

    Every shipped image carries CALS and Netflix in a PRESENTED BY band, so partner
    logo use starts with Post 1, not with Post 4's copy. If sign-off has not landed
    by the morning of the 14th, this is what runs: the art, the paper, no marks. It
    is built into out/ but deliberately kept OUT of the client zip -- it is an
    answer to a question the client has not been asked yet, and shipping it beside
    the real Post 1 would only invite posting the wrong one.
    """
    return HEAD + '<body class="bare">'         + f'<img class="poster" src="{data_uri(os.path.join(ART, art_file))}" alt="">' + TAIL


# name -> builder
CARDS = [
    ("post1-announcement",      lambda: poster_card("DuBois-Now-Streaming-1080x1350.jpg")),
    ("post2-conversation",      lambda: poster_card("WEB-Du-Bois-2.jpg")),
    ("post3-slide1-sheer-rot",  lambda: poster_card("WEB-Du-Bois-4.jpg")),
    ("post3-slide2-color-line", lambda: poster_card("WEB-Du-Bois-1.jpg")),
    ("post3-slide3-prosperity", lambda: poster_card("WEB-Du-Bois-5.jpg")),
    ("post3-slide4-key-art",    lambda: poster_card("DuBois-Now-Streaming-1080x1350.jpg")),
    ("post4-free-library",      lambda: poster_card("WEB-Du-Bois-3.jpg")),
    ("dayof-reminder",          lambda: dayof_card("DuBois-Now-Streaming-1080x1350.jpg")),
    # Contingency only -- packet.py does not pick this up. See bare_card().
    ("post1-announcement-NO-PARTNER-LOGOS",
                                lambda: bare_card("DuBois-Now-Streaming-1080x1350.jpg")),
]

RITA = ("rita-coburn.jpg", "Rita Coburn",
        "Director &amp; producer &middot; Peabody and Emmy winner<br>RCW Media Productions")
WADE = ("wade-davis.jpg", "Wade Davis",
        "Vice President, Netflix &middot; former NFL player<br>Born in Jacksonville, Arkansas")


def photos_ready():
    return (os.path.isfile(os.path.join(PHOTO, RITA[0]))
            and os.path.isfile(os.path.join(PHOTO, WADE[0])))


def render(name, html):
    os.makedirs(TMP, exist_ok=True)
    os.makedirs(PROFILES, exist_ok=True)
    src = os.path.join(TMP, name + ".html")
    with open(src, "w", encoding="utf-8") as fh:
        fh.write(html)
    dest = os.path.join(OUT, name + ".png")
    # No pipes and a hard timeout, deliberately.
    #
    # capture_output=True hung this build for 25 minutes on 2026-09-12: Chrome
    # writes the screenshot and the process it was launched as exits, but a
    # lingering child inherits the stdout handle, so the pipe never reaches EOF
    # and subprocess.run blocks forever on a render that already succeeded. It
    # only shows up when other Chrome instances are already running, which is
    # why the 09-11 build was clean and this one was not. DEVNULL means there is
    # no pipe to hold open; the timeout means a genuine hang costs one card, not
    # the run. A dedicated profile dir keeps each render off any live session.
    # A fresh profile per render. Reusing one per card name meant a profile a
    # killed Chrome still held could make the next run of that card fail outright
    # -- which is exactly how post3-slide4 died on 2026-09-12.
    profile = tempfile.mkdtemp(prefix="r-", dir=PROFILES)
    # Clear the old PNG first, so a slow render cannot pass the check below on a
    # stale file from a previous build.
    if os.path.isfile(dest):
        os.remove(dest)

    # Launched, watched, and killed -- deliberately, rather than run() + wait.
    #
    # Two failures on 2026-09-12, both invisible on 09-11 because no other Chrome
    # was running then. capture_output=True hung forever: Chrome writes the
    # screenshot, the launched process goes away, a lingering child keeps the
    # stdout handle, and the pipe never reaches EOF. Switching to DEVNULL plus a
    # timeout fixed the hang but cost the full timeout on every card, because
    # headless Chrome does not reliably exit after --screenshot here either.
    #
    # So: no pipes, and stop waiting on the process at all. Poll for the file,
    # confirm it has stopped growing, then kill the tree. The screenshot is the
    # completion signal; Chrome's exit is not.
    proc = subprocess.Popen(
        [CHROME, "--headless=new", "--disable-gpu", "--no-sandbox",
         "--hide-scrollbars", "--force-device-scale-factor=1",
         "--virtual-time-budget=8000",
         f"--user-data-dir={profile}",
         f"--screenshot={dest}", f"--window-size={W},{H}",
         "file:///" + src.replace("\\", "/")],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    try:
        deadline = time.monotonic() + RENDER_TIMEOUT
        stable, last = 0, -1
        while time.monotonic() < deadline:
            if proc.poll() is not None and os.path.isfile(dest):
                break
            size = os.path.getsize(dest) if os.path.isfile(dest) else -1
            # Two consecutive equal, non-zero sizes means the write has landed.
            stable = stable + 1 if (size > 0 and size == last) else 0
            last = size
            if stable >= 2:
                break
            time.sleep(0.5)
    finally:
        if proc.poll() is None:
            proc.kill()
            try:
                proc.wait(timeout=10)
            except subprocess.TimeoutExpired:
                pass

    if not os.path.isfile(dest) or os.path.getsize(dest) == 0:
        raise RuntimeError(f"{name}: chrome produced no screenshot")
    return dest


def main():
    os.makedirs(OUT, exist_ok=True)
    cards = list(CARDS)
    if photos_ready():
        # The headshot card leads Post 2; the quote card becomes slide 2.
        cards = [c for c in cards if c[0] != "post2-conversation"]
        cards.insert(1, ("post2-slide2-quote",
                         lambda: poster_card("WEB-Du-Bois-2.jpg")))
        cards.insert(1, ("post2-slide1-headshots",
                         lambda: duo_card(RITA, WADE)))
    else:
        print("!! assets/photos/rita-coburn.jpg and wade-davis.jpg not found -- "
              "Post 2 falls back to the quote card.", file=sys.stderr)

    for name, fn in cards:
        html = fn()
        try:
            path = render(name, html)
        except RuntimeError:
            # Chrome failing to start is transient and common when the box is busy;
            # bad HTML is not. One retry separates the two without hiding a real break.
            print(f"  {name}: retrying", file=sys.stderr)
            path = render(name, html)
        size = os.path.getsize(path)
        print(f"  {name}.png  {size//1024} KB")

    shutil.rmtree(TMP, ignore_errors=True)
    shutil.rmtree(PROFILES, ignore_errors=True)
    print(f"\n{len(cards)} cards -> {OUT}")


if __name__ == "__main__":
    main()
