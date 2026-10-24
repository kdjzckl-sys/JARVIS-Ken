"""Build gallery.html: the wireframe carousels + the current reel scripts on one page. Class C, no model.
Run after build.py: py -I gallery.py  ->  gallery.html (publish with out/<id>/NN.png as files)
"""
import re, html, sys, json
from pathlib import Path
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
sys.path.insert(0, str(HERE))
from spec import V

SCRIPTS = [
    ('founder-wk43', 'Founder lane, week of 10-22', 'Personal IG · 13 scripts, A/B/C hooks', 'os/altego/gtm-2026-10/SCRIPTS-wk43.md'),
    ('founder-five', 'Founder reels: the five-pack', 'Personal IG · MUSTER, WARRANT, Auctus, Alt. Ego, 2026', 'os/forge/content/2026-10-14-founder-reels.md'),
    ('altego-series', 'Alt. Ego series continuation', '@altdotego + personal · 3 reels', 'os/altego/reels/2026-10-19-series-continuation/SCRIPTS.md'),
    ('auctus-v2', 'Auctus v2: three ICP reels', '@auctussystemsandops · brokerage, P&C, HVAC', 'os/auctus/content/reel-format-v2/three-scripts.md'),
]

def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?!\w)', r'<em>\1</em>', s)
    s = re.sub(r'\[([^\]]+)\]\((https?://[^)\s]+)\)', r'<a href="\2" target="_blank" rel="noopener">\1</a>', s)
    return s

def md(src):
    out, lines, i = [], src.split('\n'), 0
    while i < len(lines):
        ln = lines[i]
        if ln.startswith('```'):
            j = i + 1
            while j < len(lines) and not lines[j].startswith('```'): j += 1
            out.append('<pre>' + html.escape('\n'.join(lines[i + 1:j])) + '</pre>'); i = j + 1; continue
        m = re.match(r'(#{1,4}) (.*)', ln)
        if m:
            lv = min(len(m.group(1)) + 1, 5); out.append(f'<h{lv}>{inline(m.group(2))}</h{lv}>'); i += 1; continue
        if ln.strip() == '---': out.append('<hr>'); i += 1; continue
        if ln.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].startswith('|'):
                cells = [c.strip() for c in lines[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r':?-{2,}:?', c) for c in cells): rows.append(cells)
                i += 1
            th = ''.join(f'<th>{inline(c)}</th>' for c in rows[0])
            tb = ''.join('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>' for r in rows[1:])
            out.append(f'<div class="tw"><table><thead><tr>{th}</tr></thead><tbody>{tb}</tbody></table></div>'); continue
        if re.match(r'\s*([-*]|\d+\.) ', ln):
            items = []
            while i < len(lines) and (re.match(r'\s*([-*]|\d+\.) ', lines[i]) or (lines[i].startswith('  ') and lines[i].strip())):
                if re.match(r'\s*([-*]|\d+\.) ', lines[i]):
                    sub = lines[i].startswith('  ')
                    items.append([sub, re.sub(r'\s*([-*]|\d+\.) ', '', lines[i], count=1)])
                else: items[-1][1] += ' ' + lines[i].strip()
                i += 1
            out.append('<ul>' + ''.join(f'<li class="{"sub" if s else ""}">{inline(t)}</li>' for s, t in items) + '</ul>'); continue
        if ln.startswith('>'):
            q = []
            while i < len(lines) and lines[i].startswith('>'): q.append(lines[i][1:].strip()); i += 1
            out.append('<blockquote>' + '<br>'.join(inline(x) for x in q) + '</blockquote>'); continue
        if ln.strip():
            p = [ln]; i += 1
            while i < len(lines) and lines[i].strip() and not re.match(r'(#|```|\||>|\s*([-*]|\d+\.) |---)', lines[i]): p.append(lines[i]); i += 1
            out.append(f'<p>{inline(" ".join(p))}</p>'); continue
        i += 1
    return '\n'.join(out)

def captions():
    src = (HERE / 'captions.md').read_text(encoding='utf-8')
    return {h.split(' (')[0].strip(): b.strip() for h, b in re.findall(r'## (.+?)\n```\n(.*?)```', src, re.S)}

def main():
    caps = captions()
    vt = ''.join(f'<button class="vb" data-v="{v["id"]}" style="--a:{v["acc"]}"><i></i>{html.escape(v["name"])}</button>' for v in V)
    panes = ''
    for v in V:
        slides = ''.join(f'<button class="sl" data-src="out/{v["id"]}/{k:02d}.png" aria-label="Open slide {k}"><img src="out/{v["id"]}/{k:02d}.png" alt="{html.escape(v["name"])} slide {k}" loading="lazy"><span>{lab}</span></button>'
                         for k, lab in enumerate(['Cover'] + [f'{n+1:02d} · {x["title"]}' for n, x in enumerate(v['variants'])] + ['Vote'], 1))
        cap = html.escape(caps.get(v['name'], ''))
        panes += (f'<section class="pane" id="p-{v["id"]}" hidden style="--a:{v["acc"]}">'
                  f'<div class="vh"><div><div class="kick">{html.escape(v["kicker"])}</div><h2>{html.escape(v["name"])}</h2>'
                  f'<p class="tg">{html.escape(v["tagline"])}</p></div><div class="stage">{html.escape(v["stage"])}</div></div>'
                  f'<div class="strip">{slides}</div>'
                  f'<div class="cap"><div class="caph"><span>Caption</span><button class="cp" data-for="c-{v["id"]}">Copy</button></div>'
                  f'<pre id="c-{v["id"]}">{cap}</pre>'
                  f'<p class="files">Files: <code>os/forge/distribution/2026-10-23-wireframes/out/{v["id"]}/</code> · 7 PNGs (1080×1350) for Instagram, <code>{v["id"]}-carousel.pdf</code> for a LinkedIn document post.</p></div></section>')
    st = ''.join(f'<button class="sb" data-s="{k}"><b>{html.escape(t)}</b><span>{html.escape(s)}</span></button>' for k, t, s, _ in SCRIPTS)
    sp = ''.join(f'<article class="doc" id="s-{k}" hidden><div class="src">Source: <code>{p}</code></div>{md((REPO / p).read_text(encoding="utf-8"))}</article>' for k, _, _, p in SCRIPTS)
    from eli5 import E
    grid = ''.join(f'<div class="ec" style="--a:{x["acc"]}"><button class="sl" data-src="out-simple/{i:02d}-{x["id"]}.png" aria-label="Open {html.escape(x["name"])}">'
                   f'<img src="out-simple/{i:02d}-{x["id"]}.png" alt="{html.escape(x["name"])} explained simply" loading="lazy"></button>'
                   f'<div class="et"><b>{html.escape(x["name"])}</b><span class="stage">{html.escape(x["stage"])}</span></div>'
                   f'<p>{html.escape(x["kid"])}</p><p class="ew">For: {html.escape(x["who"])}</p></div>' for i, x in enumerate(E, 1))
    rgrid, rmeta = '', {}
    ms = sorted((HERE / 'reels/measure').glob('*.json')) if (HERE / 'reels/measure').exists() else []
    if ms: rmeta = {r['id']: r for r in json.loads(ms[-1].read_text(encoding='utf-8'))}
    for i, x in enumerate(E, 1):
        r = rmeta.get(x['id'])
        if not r: continue
        stem = f'{i:02d}-{x["id"]}'
        chk = ' · '.join(f'{k} {"✓" if v else "✗"}' for k, v in r['checks'].items())
        rgrid += (f'<div class="ec rc" style="--a:{x["acc"]}"><video src="reels/{stem}.mp4" poster="reels/covers/{stem}.png" controls muted playsinline preload="none"></video>'
                  f'<div class="et"><b>{html.escape(x["name"])}</b><span class="stage">{r["passed"]}/{len(r["checks"])} checks</span></div>'
                  f'<p>“{html.escape(r["hook"])}”</p><p class="ew">{r["hook_type"]} hook · {r["grade"]} · {html.escape(r["font"])} · {r["transition"]} · {r["duration"]}s</p>'
                  f'<p class="ew">{chk}</p></div>')
    page = (HERE / 'gallery.tpl.html').read_text(encoding='utf-8')
    page = page.replace('{{RGRID}}', rgrid).replace('{{EGRID}}', grid).replace('{{VTABS}}', vt).replace('{{PANES}}', panes).replace('{{STABS}}', st).replace('{{SDOCS}}', sp)
    (HERE / 'gallery.html').write_text(page, encoding='utf-8')
    print('gallery.html', len(page) // 1024, 'KB')

if __name__ == '__main__':
    main()
