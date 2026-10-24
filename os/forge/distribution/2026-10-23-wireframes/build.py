"""Render venture wireframe carousels. Class C, no model.
Run: py -I build.py [venture-id ...]   ->  out/<id>/NN.png (1080x1350) + out/<id>/<id>-carousel.pdf
Slide 1 = cover, 2-6 = variants, 7 = vote. Source of every slide: spec.py.
"""
import sys, os
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from wf import e
from spec import V

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
:root{--bg:#0A0C0F;--panel:#11151A;--panel2:#161B21;--line:#28303A;--ink:#E8ECEF;--mute:#8B95A1;--ghost:#1C232B;--ghost2:#2A333D}
body{background:var(--bg);color:var(--ink);font-family:Inter,system-ui,sans-serif}
.slide{width:1080px;height:1350px;position:relative;overflow:hidden;padding:56px 60px;display:flex;flex-direction:column;
 background:radial-gradient(circle at 1px 1px,#1A2027 1.2px,transparent 0) 0 0/28px 28px,var(--bg);page-break-after:always}
.top{display:flex;justify-content:space-between;align-items:center;font:600 20px 'JetBrains Mono',monospace;letter-spacing:.14em;color:var(--mute)}
.top b{color:var(--ink);display:flex;align-items:center;gap:12px}.top b:before{content:'';width:14px;height:14px;background:var(--acc);border-radius:3px}
.dev{margin-top:34px;background:var(--panel);border:2px solid var(--line);border-radius:18px;overflow:hidden}
.desk{flex:none;max-height:880px}.desk .body,.desk .nav{zoom:1.3}.chrome{height:44px;border-bottom:2px solid var(--line);display:flex;align-items:center;gap:9px;padding:0 18px}
.chrome i{width:12px;height:12px;border-radius:50%;background:var(--ghost2)}
.chrome span{margin-left:16px;flex:1;max-width:420px;height:24px;border-radius:12px;background:var(--ghost);font:13px 'JetBrains Mono';color:var(--mute);padding:4px 14px}
.nav{display:flex;align-items:center;gap:26px;padding:16px 24px;border-bottom:2px solid var(--line);position:relative}
.nav b{font:700 17px 'JetBrains Mono';letter-spacing:.12em;color:var(--acc)}.nl{display:flex;gap:22px;flex:1}
.nl span{font-size:17px;color:var(--mute);padding-bottom:4px}.nl span.on{color:var(--ink);border-bottom:3px solid var(--acc)}
.nr{font:14px 'JetBrains Mono';color:var(--mute)}
.body{padding:22px 24px}
.row{display:flex;align-items:stretch}.col{display:flex;flex-direction:column}
.bx{position:relative;border:2px solid var(--line);border-radius:12px;padding:14px 16px;background:var(--panel2)}
.bx.bare{border:0;background:none;padding:0}.bx.flush{padding:0}.bx.flush>div:not(.mk){border-radius:10px}
.mid{flex:1;display:flex;flex-direction:column;justify-content:center;min-height:0}
.mk{position:absolute;top:-13px;right:-11px;width:30px;height:30px;border-radius:50%;background:var(--acc);color:#0A0C0F;
 font:800 16px/30px Inter;text-align:center;font-style:normal;z-index:5;box-shadow:0 0 0 4px var(--bg)}
.H{position:relative;font-weight:700;letter-spacing:-.01em}.H .sub{font-size:15px;font-weight:400;color:var(--mute);margin-top:4px}
.gb{height:12px;border-radius:6px;background:var(--ghost2);margin:9px 0}
.kp{flex:1;border:2px solid var(--line);border-radius:12px;padding:12px 14px;background:var(--panel2)}
.kl,.fl,.cl{font:600 12px 'JetBrains Mono';letter-spacing:.1em;color:var(--mute);text-transform:uppercase}
.kv{font-size:32px;font-weight:800;margin-top:6px;color:var(--ink)}.kd{font-size:13px;color:var(--mute);margin-top:4px}
table{width:100%;border-collapse:collapse;font-size:15px}th{font:600 12px 'JetBrains Mono';letter-spacing:.08em;color:var(--mute);text-align:left;padding:8px 8px;border-bottom:2px solid var(--line);text-transform:uppercase}
td{padding:11px 8px;border-bottom:1px solid var(--line);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:260px}
tr.hl td{background:color-mix(in srgb,var(--acc) 12%,transparent)}td.ac{color:var(--acc);font-family:'JetBrains Mono'}
.acc{color:var(--acc)}
.li{display:flex;justify-content:space-between;align-items:center;gap:10px;padding:11px 4px;border-bottom:1px solid var(--line)}
.li:last-child{border-bottom:0}.li.hl{background:color-mix(in srgb,var(--acc) 12%,transparent);border-radius:8px;padding-left:10px}
.lt{font-size:16px;font-weight:600}.ls{font-size:13px;color:var(--mute);margin-top:2px}
.tag{display:inline-block;font:700 11px 'JetBrains Mono';letter-spacing:.06em;padding:4px 8px;border-radius:6px;border:1.5px solid var(--ghost2);color:var(--mute);margin:0 4px 0 0;white-space:nowrap}
.tag.ok{border-color:var(--acc);color:var(--acc)}.tag.warn{border-color:#5A4A2A;color:#D9B26A}
.chips .chip{display:inline-block;padding:8px 14px;border-radius:20px;border:2px solid var(--line);font-size:14px;color:var(--mute);margin:0 8px 8px 0}
.chip.on{border-color:var(--acc);color:var(--ink)}
.btns{display:flex;gap:10px;flex-wrap:wrap}.btn{padding:10px 18px;border-radius:10px;border:2px solid var(--line);font-size:15px;font-weight:600;color:var(--mute)}
.btn.p{background:var(--acc);border-color:var(--acc);color:#0A0C0F}
.push .btns{margin-top:12px}.ph{display:flex;justify-content:space-between;font:600 12px 'JetBrains Mono';letter-spacing:.1em;color:var(--acc)}
.pt{font-size:17px;font-weight:700;margin-top:8px}.pb{font-size:14px;color:var(--mute);margin-top:4px;line-height:1.4}
.bub{position:relative;max-width:85%;padding:13px 16px;border-radius:18px 18px 18px 4px;background:var(--panel2);border:2px solid var(--line);font-size:15px;line-height:1.4}
.bub.me{align-self:flex-end;border-radius:18px 18px 4px 18px;background:var(--acc);color:#0A0C0F;border-color:var(--acc);font-weight:600}
.fv{font-size:16px;margin-top:6px;display:flex;justify-content:space-between;align-items:center;gap:8px}
.txt{font-size:15px;line-height:1.5;margin-top:6px;color:#CBD2D9}
.timer .tv{font:700 34px 'JetBrains Mono';margin-top:6px}.timer.live{border-color:var(--acc)}.timer.live .tv{color:var(--acc)}
.steps{display:flex;gap:10px}.st{flex:1;display:flex;align-items:center;gap:10px;padding:12px;border:2px solid var(--line);border-radius:12px;font-weight:600;color:var(--mute)}
.st i{width:26px;height:26px;border-radius:50%;border:2px solid var(--ghost2);font:700 13px/22px Inter;text-align:center;font-style:normal}
.st.done{color:var(--ink)}.st.done i{background:var(--ghost2)}.st.on{border-color:var(--acc);color:var(--ink)}.st.on i{border-color:var(--acc);color:var(--acc)}
.tr{padding:9px 0;font-size:15px;display:flex;gap:10px;align-items:center;color:var(--mute)}.tr span{color:var(--ink)}
.kc{flex:1;border:2px solid var(--line);border-radius:12px;padding:10px;background:var(--panel2);min-height:200px}
.kh{font:600 12px 'JetBrains Mono';letter-spacing:.08em;color:var(--mute);text-transform:uppercase;margin-bottom:8px}.kh span{color:var(--acc)}
.kk{padding:10px;border-radius:8px;background:var(--ghost);font-size:14px;margin-bottom:8px}.kk.hl{outline:2px solid var(--acc)}
.gg{height:14px;border-radius:7px;background:var(--ghost);margin-top:12px;overflow:hidden}.gg div{height:100%;background:var(--acc)}
.em{display:grid;grid-template-columns:80px 1fr;gap:6px 10px;font-size:15px}
.banner{border-color:color-mix(in srgb,var(--acc) 50%,var(--line));background:color-mix(in srgb,var(--acc) 8%,var(--panel2));font-size:15px;line-height:1.45}
.search{font-size:16px;color:var(--mute);border-radius:24px}.q{color:var(--acc)}
.map{position:relative;background:linear-gradient(90deg,var(--line) 1px,transparent 1px) 0 0/60px 60px,linear-gradient(var(--line) 1px,transparent 1px) 0 0/60px 60px,var(--ghost)}
.map:before{content:'';position:absolute;left:0;right:0;top:44%;height:16px;background:var(--ghost2)}.map:after{content:'';position:absolute;top:0;bottom:0;left:38%;width:14px;background:var(--ghost2)}
.pin{position:absolute;width:22px;height:22px;border-radius:50%;background:var(--ghost2);border:3px solid var(--bg);z-index:2}
.pin.warm{background:color-mix(in srgb,var(--acc) 55%,var(--ghost2))}.pin.hot{background:var(--acc);box-shadow:0 0 0 8px color-mix(in srgb,var(--acc) 25%,transparent)}
.ph1{height:190px;display:flex;align-items:center;justify-content:center;font:600 13px 'JetBrains Mono';color:var(--mute);letter-spacing:.1em;
 background:linear-gradient(to top right,transparent calc(50% - 1px),var(--line),transparent calc(50% + 1px)),linear-gradient(to top left,transparent calc(50% - 1px),var(--line),transparent calc(50% + 1px)),var(--ghost)}
.hb{display:grid;grid-template-columns:150px 1fr 50px;align-items:center;gap:12px;padding:8px 0;font-size:14px}.hb div{height:16px;background:var(--ghost);border-radius:4px;overflow:hidden}
.hb i{display:block;height:100%;background:var(--acc)}.hb b{font-family:'JetBrains Mono';color:var(--acc);text-align:right}
.sl{display:flex;justify-content:space-between;align-items:center;font-size:14px;padding:8px 0}.sl i{width:110px;height:6px;border-radius:3px;background:linear-gradient(90deg,var(--acc) 60%,var(--ghost2) 0)}
.blk{display:flex;justify-content:space-between;padding:11px 14px;margin-bottom:8px;border-radius:8px;background:var(--ghost);font-size:15px;border-left:4px solid var(--ghost2)}
.blk b{font-weight:600;font-size:13px;color:var(--mute)}.blk.acc{border-left-color:var(--acc)}.blk.acc b{color:var(--acc)}.blk.warn{border-left-color:#D9B26A}.blk.warn b{color:#D9B26A}
.phwrap{display:flex;gap:40px;margin-top:30px;flex:1;min-height:0}
.phone{width:440px;border:2px solid var(--line);border-radius:54px;background:var(--panel);padding:22px 22px;position:relative;flex:none}
.phone .notch{width:130px;height:30px;border-radius:16px;background:var(--bg);margin:0 auto 18px}
.phone{overflow:hidden}.phone .scr{zoom:1.2;padding:14px 14px 0 0}
.side-notes{flex:1;display:flex;flex-direction:column;justify-content:center;gap:34px}
.note{display:flex;gap:16px;align-items:flex-start;font-size:25px;line-height:1.3;color:#D5DBE0}
.note i{flex:none;width:40px;height:40px;border-radius:50%;background:var(--acc);color:#0A0C0F;font:800 20px/40px Inter;text-align:center;font-style:normal}
.notes{display:flex;gap:26px;margin-top:30px}.notes .note{flex:1;font-size:21px}.notes .note i{width:34px;height:34px;font-size:17px;line-height:34px}
.foot{margin-top:auto;padding-top:30px}
.bx.bare>.mk{position:static;display:inline-block;margin:0 10px 0 0;box-shadow:none;vertical-align:middle}
.vt{font-size:50px;font-weight:800;letter-spacing:-.02em;line-height:1.05}.vt span{color:var(--acc)}
.vl{font-size:25px;color:#C3CBD3;margin-top:12px;line-height:1.35}
.fine{margin-top:18px;font:500 15px 'JetBrains Mono';color:var(--mute);letter-spacing:.04em;display:flex;justify-content:space-between}
.kick{font:600 22px 'JetBrains Mono';letter-spacing:.16em;color:var(--acc);margin-top:auto}
.big{font-size:132px;font-weight:900;letter-spacing:-.04em;line-height:.95;margin-top:22px}
.tl{font-size:52px;font-weight:700;letter-spacing:-.02em;margin-top:26px;line-height:1.1;color:var(--acc)}
.pr{font-size:29px;line-height:1.45;color:#C3CBD3;margin-top:40px;max-width:900px}
.stage{display:inline-block;margin-top:44px;font:600 18px 'JetBrains Mono';letter-spacing:.08em;border:2px solid var(--line);padding:12px 18px;border-radius:10px;color:var(--mute)}
.swipe{align-self:flex-end;margin-top:auto;font:600 22px 'JetBrains Mono';color:var(--acc);letter-spacing:.1em}
.vote{margin-top:40px;display:flex;flex-direction:column;gap:18px}
.vi{display:flex;align-items:center;gap:26px;padding:24px 28px;border:2px solid var(--line);border-radius:16px;background:var(--panel)}
.vi i{flex:none;width:58px;height:58px;border-radius:50%;border:3px solid var(--acc);color:var(--acc);font:800 28px/52px Inter;text-align:center;font-style:normal}
.vi b{font-size:30px}.vi span{display:block;font-size:19px;color:var(--mute);margin-top:4px;font-weight:400}
"""

FONTS = '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800;900&family=JetBrains+Mono:wght@500;600;700&display=swap" rel="stylesheet">'

def top(v, label):
    return f'<div class="top"><b>{e(v["name"])}</b><span>{e(label)}</span></div>'

def fine(v):
    return f'<div class="fine"><span>Concept wireframe · sample data</span><span>{e(v["fine"])}</span></div>'

def cover(v):
    return (f'<section class="slide">{top(v, "5 WIREFRAMES")}<div class="kick">{e(v["kicker"])}</div><div class="big">{e(v["name"])}</div>'
            f'<div class="tl">{e(v["tagline"])}</div><div class="pr">{e(v["problem"])}</div><div class="stage">{e(v["stage"])}</div>'
            f'<div class="swipe">5 VERSIONS →</div></section>')

def variant(v, i, x):
    notes = ''.join(f'<div class="note"><i>{k+1}</i><div>{e(t)}</div></div>' for k, t in enumerate(x['notes']))
    head = top(v, f'WIREFRAME {i:02d} / 05')
    foot = (f'<div class="foot"><div class="vt"><span>{i:02d}</span> {e(x["title"])}</div><div class="vl">{e(x["line"])}</div>{fine(v)}</div>')
    if x['form'] == 'phone':
        dev = (f'<div class="phwrap"><div class="phone"><div class="notch"></div><div class="scr">{x["ui"]}</div></div>'
               f'<div class="side-notes">{notes}</div></div>')
    else:
        slug = v['id'] + '.app / ' + x['title'].lower().replace('the ', '')
        dev = (f'<div class="mid"><div class="dev desk"><div class="chrome"><i></i><i></i><i></i><span>{e(slug)}</span></div>{x["ui"]}</div>'
               f'<div class="notes">{notes}</div></div>')
    return f'<section class="slide">{head}{dev}{foot}</section>'

def vote(v):
    items = ''.join(f'<div class="vi"><i>{k+1}</i><div><b>{e(x["title"])}</b><span>{e(x["line"])}</span></div></div>' for k, x in enumerate(v['variants']))
    return (f'<section class="slide">{top(v, "YOUR CALL")}<div class="vt" style="margin-top:70px">Which one would <span>you</span> use?</div>'
            f'<div class="vote">{items}</div><div class="foot"><div class="vl" style="font-size:28px;color:var(--ink)">{e(v["ask"])}</div>'
            f'<div class="vl">I build what gets pulled. I kill what doesn\'t.</div>{fine(v)}</div></section>')

def page(v, slides):
    return (f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>{CSS} :root{{--acc:{v["acc"]}}}'
            f'@page{{size:1080px 1350px;margin:0}}</style></head><body>{"".join(slides)}</body></html>')

def main(ids):
    from playwright.sync_api import sync_playwright
    out = HERE / 'out'
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={'width': 1080, 'height': 1350})
        for v in V:
            if ids and v['id'] not in ids: continue
            slides = [cover(v)] + [variant(v, i + 1, x) for i, x in enumerate(v['variants'])] + [vote(v)]
            d = out / v['id']; d.mkdir(parents=True, exist_ok=True)
            (d / 'carousel.html').write_text(page(v, slides), encoding='utf-8')
            for k, s in enumerate(slides):
                pg.set_content(page(v, [s]), wait_until='networkidle')
                pg.screenshot(path=str(d / f'{k+1:02d}.png'), clip={'x': 0, 'y': 0, 'width': 1080, 'height': 1350})
            pg.set_content(page(v, slides), wait_until='networkidle')
            pg.pdf(path=str(d / f'{v["id"]}-carousel.pdf'), width='1080px', height='1350px', print_background=True)
            print(v['id'], len(slides), 'slides')
        b.close()

if __name__ == '__main__':
    main(sys.argv[1:])
