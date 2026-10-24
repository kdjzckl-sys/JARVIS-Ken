"""Render one "explained simply" slide per venture (eli5.py). Class C, no model.
Run: py -I build_eli5.py [id ...]  ->  out-simple/NN-<id>.png (1080x1350) + out-simple/all-ventures.pdf
"""
import re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from wf import e
from build import CSS, FONTS
from eli5 import E

CSS5 = """
.e5 .meta{display:flex;gap:10px;align-items:center}
.e5 .stg{font:600 15px 'JetBrains Mono';letter-spacing:.06em;color:var(--mute);border:2px solid var(--line);padding:6px 12px;border-radius:8px}
.k5{margin-top:30px;font:600 17px 'JetBrains Mono';letter-spacing:.16em;color:var(--acc)}
.kid{font-size:38px;font-weight:800;line-height:1.18;letter-spacing:-.015em;margin-top:10px;text-wrap:balance}
.e5 .desk{max-height:800px}.col5 .s5{flex:none}.e5 .desk .body,.e5 .desk .nav{zoom:1.3}
.e5 .mid{padding-top:20px}
.e5 .phwrap{margin-top:26px}.e5 .phone{width:420px}
.steps5{display:flex;gap:16px;margin-top:24px}
.s5{flex:1;display:flex;gap:14px;align-items:flex-start;font-size:23px;line-height:1.25;font-weight:600}
.s5 i{flex:none;width:46px;height:46px;border-radius:50%;background:var(--acc);color:#0A0C0F;font:900 23px/46px Inter;text-align:center;font-style:normal}
.col5{flex:1;display:flex;flex-direction:column;justify-content:center;gap:30px}
.col5 .s5{font-size:27px}
.who{margin-top:auto;padding-top:22px;font-size:22px;color:#C3CBD3}.who b{color:var(--ink)}
"""

def strip(ui): return re.sub(r'<i class="mk">\d+</i>', '', ui)

def slide(x, n, total):
    steps = ''.join(f'<div class="s5"><i>{k+1}</i><div>{e(s)}</div></div>' for k, s in enumerate(x['steps']))
    head = (f'<div class="top"><b>{e(x["name"])}</b><span class="meta"><span class="stg">{e(x["stage"])}</span>'
            f'<span>{n:02d} / {total}</span></span></div><div class="k5">EXPLAINED SIMPLY</div><div class="kid">{e(x["kid"])}</div>')
    if x['form'] == 'phone':
        body = (f'<div class="phwrap"><div class="phone"><div class="notch"></div><div class="scr">{strip(x["ui"])}</div></div>'
                f'<div class="col5">{steps}</div></div>')
    else:
        slug = x['id'] + '.app'
        body = (f'<div class="mid"><div class="dev desk"><div class="chrome"><i></i><i></i><i></i><span>{e(slug)}</span></div>{strip(x["ui"])}</div>'
                f'<div class="steps5">{steps}</div></div>')
    foot = (f'<div class="who"><b>Who it helps:</b> {e(x["who"])}</div>'
            f'<div class="fine"><span>Concept wireframe · sample data</span><span>Would you use it? Comment yes or no.</span></div>')
    return f'<section class="slide e5" style="--acc:{x["acc"]}">{head}{body}{foot}</section>'

def page(slides):
    return (f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>{CSS}{CSS5}'
            f'@page{{size:1080px 1350px;margin:0}}</style></head><body>{"".join(slides)}</body></html>')

def main(ids):
    from playwright.sync_api import sync_playwright
    out = HERE / 'out-simple'; out.mkdir(exist_ok=True)
    slides = [(x, slide(x, i + 1, len(E))) for i, x in enumerate(E)]
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1350})
        for i, (x, s) in enumerate(slides):
            if ids and x['id'] not in ids: continue
            pg.set_content(page([s]), wait_until='networkidle')
            pg.screenshot(path=str(out / f'{i+1:02d}-{x["id"]}.png'), clip={'x': 0, 'y': 0, 'width': 1080, 'height': 1350})
        if not ids:
            pg.set_content(page([s for _, s in slides]), wait_until='networkidle')
            pg.pdf(path=str(out / 'all-ventures.pdf'), width='1080px', height='1350px', print_background=True)
        b.close()
    print(len(slides), 'ventures')

if __name__ == '__main__':
    main(sys.argv[1:])
