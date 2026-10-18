#!/usr/bin/env python3
"""Screenshot a site working tree at desktop + mobile; report console errors and
horizontal overflow. One browser, closed after. Class C.

  py -3.14 os/auctus/site/learn/shoot.py --port 4101 --tag v2
Writes os/auctus/site/desktop-<tag>.png and mobile-<tag>.png.
"""
import argparse, subprocess, sys, time, urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
SITE = Path(r"C:/Users/lionelke/Downloads/Auctus Website New")
OUT = HERE.parent

ap = argparse.ArgumentParser()
ap.add_argument("--port", type=int, default=4101)
ap.add_argument("--tag", default="v2")
a = ap.parse_args()

proc = subprocess.Popen([sys.executable, "serve.py", "--port", str(a.port)], cwd=str(SITE),
                        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
url = f"http://127.0.0.1:{a.port}/"
try:
    for _ in range(50):
        try:
            urllib.request.urlopen(url, timeout=2); break
        except Exception:
            time.sleep(0.2)
    from playwright.sync_api import sync_playwright
    pw = sync_playwright().start()
    b = pw.chromium.launch()
    try:
        for name, vp in (("desktop", {"width": 1440, "height": 900}),
                         ("mobile", {"width": 375, "height": 812})):
            ctx = b.new_context(viewport=vp, reduced_motion="reduce")
            pg = ctx.new_page()
            errs = []
            pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
            pg.on("pageerror", lambda e: errs.append(str(e)))
            pg.goto(url, wait_until="domcontentloaded", timeout=60000)
            try:
                pg.wait_for_load_state("load", timeout=15000)
            except Exception:
                pass
            pg.wait_for_timeout(1200)
            ov = pg.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
            p = OUT / f"{name}-{a.tag}.png"
            pg.screenshot(path=str(p), full_page=True)
            print(name, "overflow", ov, "errors", [e[:120] for e in errs if "calendly" not in e.lower()][:5], p)
            ctx.close()
    finally:
        try:
            b.close()
        except Exception:
            pass
        pw.stop()
finally:
    proc.kill()
