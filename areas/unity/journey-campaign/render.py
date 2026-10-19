"""Render the Nov 9 Instagram post: ig-post-01.tpl.html -> ig-post-01.html -> ig-post-01-announce.png (1080x1350).

    py render.py

Reuses the charter deck's helpers (../charter-deck/build.py): embedded fonts, the route-03 lockup,
the RAM/disk gate, and headless Chrome on a throwaway profile. Fails if anything inside the post box
extends past 1080x1350 (the post clips silently).
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "charter-deck"))
import build as deck  # noqa: E402

PROBE = """<script>addEventListener('load',()=>{document.fonts.ready.then(()=>{setTimeout(()=>{
 const p=document.querySelector('.post').getBoundingClientRect();let b=0,r=0;
 document.querySelectorAll('.post *').forEach(e=>{const q=e.getBoundingClientRect();if(!q.width||!q.height)return;b=Math.max(b,q.bottom);r=Math.max(r,q.right);});
 document.body.setAttribute('data-probe',JSON.stringify({over:Math.round(b-p.bottom),overR:Math.round(r-p.right)}));},300);});});</script>"""


def main():
    if not deck.resources_ok():
        print("not enough free RAM / disk; not rendering")
        return False
    html = (open(os.path.join(HERE, "ig-post-01.tpl.html"), encoding="utf-8").read()
            .replace("{{FONTS}}", deck.font_faces())
            .replace("{{LOCKUP_REV}}", "data:image/svg+xml;base64," + deck.b64(os.path.join(deck.UNITY, "web", "logo-reversed.svg"))))
    assert not re.findall(r"\{\{[A-Z_]+\}\}", html)
    out_html = os.path.join(HERE, "ig-post-01.html")
    open(out_html, "w", encoding="utf-8", newline="\n").write(html)

    probe = os.path.join(HERE, "_probe.html")
    open(probe, "w", encoding="utf-8").write(html.replace("</body>", PROBE + "</body>"))
    try:
        dom = deck.chrome("--virtual-time-budget=8000", "--window-size=1080,1350", "--dump-dom", deck.file_url(probe), timeout=45)
    finally:
        os.remove(probe)
    m = re.search(r'data-probe="([^"]*)"', dom)
    res = json.loads(m.group(1).replace("&quot;", '"')) if m else None
    print(f"  overflow: {res}", flush=True)

    png = os.path.join(HERE, "ig-post-01-announce.png")
    if os.path.exists(png):
        os.remove(png)
    deck.chrome("--force-device-scale-factor=1", "--window-size=1080,1350", "--virtual-time-budget=8000",
                f"--screenshot={png}", deck.file_url(out_html), timeout=90)
    ok = bool(res) and res["over"] <= 0 and res["overR"] <= 0 and os.path.exists(png)
    print("  " + ("OK -> ig-post-01-announce.png" if ok else "FAILED"), flush=True)
    return ok


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
