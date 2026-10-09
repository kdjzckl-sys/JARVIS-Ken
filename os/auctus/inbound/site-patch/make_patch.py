"""make_patch -- build the free-call + capture patch for auctussystemsops.com.

The site repo lives OUTSIDE JARVIS and TORQUE never writes to it. This script
clones it into a scratch dir, applies every change there, and writes ONE
git patch next to this file. Kenneth applies it:

    git -C "C:\\Users\\lionelke\\Downloads\\Auctus Website New" apply --3way <patch>

If `apply` fails (e.g. ship-tuesday pushed a newsletter rebuild after the patch
was made), just re-run this script: it always starts from the site's current
HEAD, so a fresh patch applies clean.

What the patch does (ratified 2026-10-07, os/auctus/2026-10-07-free-call-and-reminders.md):
  1. Vercel Web Analytics tag on every page (cookieless; switch Web Analytics
     ON in the Vercel project, or the tag just 404s harmlessly).
  2. Every Calendly link gets UTM: utm_campaign = page id, utm_content = spot
     (nav / hero / pricing / contact / end). The booking question still asks
     "what made you book", UTM is the second witness.
  3. CTA copy: "Find your bottleneck" -> free 20-minute call. The $2,500
     Diagnostic and its price stay on the page; it's sold ON the call.
  4. The closing-leak calculator goes live at /insights/closing-leak with an
     insights card and a sitemap entry.
  5. Newsletter pages are re-rendered by bin/newsletter/build.py (which
     ship-tuesday runs every week), so they never drift from this patch.

Usage:  python os/auctus/inbound/site-patch/make_patch.py [--scratch DIR]
Class C. No model, no network beyond the local clone.
"""
from __future__ import annotations

import argparse
import json
import os
import stat
import datetime as dt
import importlib
import importlib.util
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]                      # JARVIS
SITE = Path(r"C:\Users\lionelke\Downloads\Auctus Website New")
LEAK = ROOT / "os" / "auctus" / "inbound" / "market" / "leak-calculator"
sys.path.insert(0, str(ROOT / "bin" / "auctus"))
import booking  # noqa: E402

CAL = re.compile(r'href="https://calendly\.com/[^"]*"')
OLD_CTA = "Find your bottleneck &rarr;"


def git(*a, cwd):
    return subprocess.run(["git", *a], cwd=cwd, check=True, capture_output=True, text=True).stdout


def must(s: str, old: str, new: str, n: int = 1) -> str:
    c = s.count(old)
    if c != n:
        raise SystemExit(f"patch anchor drifted (want {n}, found {c}): {old[:80]!r}")
    return s.replace(old, new)


def retarget(html: str, campaign: str, spots: list[str]) -> str:
    """Rewrite Calendly hrefs in document order; first link is the nav."""
    links = CAL.findall(html)
    if len(links) != len(spots):
        raise SystemExit(f"{campaign}: expected {len(spots)} booking links, found {len(links)}")
    it = iter(spots)
    html = CAL.sub(lambda m: f'href="{booking.book(campaign, content=next(it))}"', html)
    # nav CTA short, body CTAs long
    first = html.find(OLD_CTA)
    if first != -1:
        html = html[:first] + booking.CTA_NAV + html[first + len(OLD_CTA):]
    return html.replace(OLD_CTA, booking.CTA_BODY)


def analytics(html: str) -> str:
    if booking.ANALYTICS in html:
        return html
    return must(html, "</head>", booking.ANALYTICS + "\n</head>")


def patch_home(p: Path):
    s = p.read_text(encoding="utf-8")
    s = retarget(s, "site-home", ["nav", "hero", "contact"])
    s = must(s, "which is why the number is on the page instead of behind a call.",
             "which is why the number is on the page, not held back for the call.")
    pricing_link = booking.book("site-home", content="pricing")
    s = must(s, "Credited in full against a build started within 30 days.</p>\n",
             "Credited in full against a build started within 30 days.</p>\n"
             f'        <p class="desc"><a href="{pricing_link}" target="_blank" rel="noopener noreferrer">'
             "Start with a free call &rarr;</a> Most diagnostics start from a 20-minute call. "
             "If there's nothing worth fixing, I'll say so.</p>\n")
    s = must(s, "Most engagements begin with a <em>diagnostic.</em>",
             "Most engagements begin with a <em>free 20-minute call.</em>")
    s = must(s, '        <span class="label">Diagnostic engagement</span>',
             '        <span class="label">First call</span>\n'
             '        <span class="val">20 minutes &middot; free &middot; one workflow, in numbers</span>\n'
             "      </div>\n      <div>\n"
             '        <span class="label">Diagnostic engagement</span>')
    p.write_text(analytics(s), encoding="utf-8")


def patch_simple(p: Path, campaign: str, spots: list[str]):
    s = p.read_text(encoding="utf-8")
    p.write_text(analytics(retarget(s, campaign, spots)), encoding="utf-8")


def add_calculator(work: Path):
    # rebuild the calculator from the (unpatched) live template, then drop it in
    leak = importlib.import_module("build_leak")
    leak.main()
    shutil.copyfile(LEAK / "closing-leak.html", work / "insights" / "closing-leak.html")

    idx = work / "insights" / "index.html"
    s = idx.read_text(encoding="utf-8")
    card = ('    <a class="idx-item" href="/insights/closing-leak">\n'
            f'      <span class="when">{dt.date.today():%d %b %Y}<br>Calculator</span>\n'
            "      <span>\n"
            "        <h2>The closing-leak calculator.</h2>\n"
            "        <p>Put in your files a month and the hours each one spends on chasing: payoffs, "
            "documents, status calls. It prices the year at your own staff cost. Runs in your browser; "
            "nothing is sent anywhere.</p>\n"
            "      </span>\n    </a>\n\n")
    s = must(s, '  <div class="idx-list">\n', '  <div class="idx-list">\n' + card)
    idx.write_text(s, encoding="utf-8")

    sm = work / "sitemap.xml"
    s = sm.read_text(encoding="utf-8")
    entry = ("  <url>\n    <loc>https://auctussystemsops.com/insights/closing-leak</loc>\n"
             f"    <lastmod>{dt.date.today().isoformat()}</lastmod>\n"
             "    <changefreq>yearly</changefreq>\n    <priority>0.7</priority>\n  </url>\n")
    s = must(s, "  <!-- newsletter:start -->", entry + "  <!-- newsletter:start -->")
    sm.write_text(s, encoding="utf-8")


def rebuild_newsletter(work: Path):
    # load by PATH: `import build` resolves to pip's `build` package, not ours
    nl_dir = ROOT / "bin" / "newsletter"
    sys.path.insert(0, str(nl_dir))            # build.py imports its sibling figures.py
    spec = importlib.util.spec_from_file_location("nl_build", nl_dir / "build.py")
    nl = importlib.util.module_from_spec(spec)
    sys.modules["nl_build"] = nl
    spec.loader.exec_module(nl)
    nl.SITE, nl.OUT = work, work / "newsletter"
    # hero photos for any issue the site doesn't have yet -> fetched into the CLONE
    img = work / "newsletter" / "img"
    have = set()
    if (img / "manifest.json").exists():
        have = {e["slug"] for e in json.loads((img / "manifest.json").read_text(encoding="utf-8"))}
    missing = [i["slug"] for i in nl.ISSUES if i["slug"] not in have]
    if missing:
        subprocess.run([sys.executable, str(nl_dir / "images.py"), "--only", ",".join(missing),
                        "--out", str(img)], check=True)
    argv, sys.argv = sys.argv, ["build.py", "--date", dt.date.today().isoformat()]
    try:
        nl.main()
    finally:
        sys.argv = argv


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--scratch", help="work dir (default: a temp dir)")
    a = ap.parse_args()
    if git("status", "--porcelain", cwd=SITE).strip():
        print("warning: the site repo has uncommitted changes; the patch is made against HEAD")

    base = Path(a.scratch or tempfile.mkdtemp(prefix="auctus-site-"))
    base.mkdir(parents=True, exist_ok=True)
    work = base / "site"
    if work.exists():
        # git marks pack objects read-only on Windows; clear the bit and retry
        shutil.rmtree(work, onerror=lambda fn, path, _: (os.chmod(path, stat.S_IWRITE), fn(path)))
    git("clone", "--quiet", str(SITE), str(work), cwd=base)
    head = git("rev-parse", "--short", "HEAD", cwd=work).strip()

    # calculator builder templates off SITE; load it once under a distinct name
    spec = importlib.util.spec_from_file_location("build_leak", LEAK / "build.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["build_leak"] = mod
    spec.loader.exec_module(mod)

    rebuild_newsletter(work)
    patch_home(work / "index.html")
    patch_simple(work / "insights" / "index.html", "site-insights", ["nav"])
    for slug in ("response-time", "public-records-deal-flow"):
        patch_simple(work / "insights" / f"{slug}.html", f"site-{slug}", ["nav", "end"])
    add_calculator(work)

    # every html page must now carry analytics and zero un-tagged booking links
    bad = []
    for f in work.rglob("*.html"):
        if ".git" in f.parts:
            continue
        s = f.read_text(encoding="utf-8")
        if booking.ANALYTICS not in s:
            bad.append(f"{f.relative_to(work)}: no analytics")
        for href in CAL.findall(s):
            if "utm_campaign=" not in href:
                bad.append(f"{f.relative_to(work)}: untagged {href}")
        if OLD_CTA in s:
            bad.append(f"{f.relative_to(work)}: old CTA copy")
    if bad:
        print("\n".join(bad))
        raise SystemExit("verification failed; no patch written")

    git("add", "-A", cwd=work)
    summary = git("diff", "--cached", "--stat", cwd=work)
    diff = git("diff", "--cached", "--binary", cwd=work)
    out = HERE / f"{dt.date.today().isoformat()}-free-call-site.patch"
    out.write_text(diff, encoding="utf-8", newline="\n")
    print(summary)
    print(f"patch against site HEAD {head}: {out}")
    return 0


if __name__ == "__main__":
    import importlib.util  # noqa: F401
    sys.exit(main())
