"""Wireframe component kit. Lo-fi blueprint style, 1080x1350 carousel slides.
Every component returns an HTML string. n= puts a numbered note marker on it.
"""
import html as _h

def e(s): return _h.escape(str(s))

def mk(n): return f'<i class="mk">{n}</i>' if n else ''

def box(inner, n=None, cls='', style=''):
    return f'<div class="bx {cls}" style="{style}">{mk(n)}{inner}</div>'

def row(*cells, w=None, gap=14, style=''):
    w = w or [1] * len(cells)
    return '<div class="row" style="gap:%dpx;%s">%s</div>' % (gap, style, ''.join(
        f'<div style="flex:{x};min-width:0">{c}</div>' for x, c in zip(w, cells)))

def col(*items, gap=14):
    return f'<div class="col" style="gap:{gap}px">{"".join(items)}</div>'

def nav(brand, items, active=0, right='', n=None):
    li = ''.join(f'<span class="{"on" if i == active else ""}">{e(t)}</span>' for i, t in enumerate(items))
    return f'<div class="nav">{mk(n)}<b>{e(brand)}</b><div class="nl">{li}</div><span class="nr">{e(right)}</span></div>'

def side(items, active=0, n=None):
    li = ''.join(f'<div class="si {"on" if i == active else ""}">{e(t)}</div>' for i, t in enumerate(items))
    return f'<div class="side">{mk(n)}{li}</div>'

def H(t, sub='', n=None, size=24):
    s = f'<div class="sub">{e(sub)}</div>' if sub else ''
    return f'<div class="H" style="font-size:{size}px">{mk(n)}{e(t)}{s}</div>'

def bars(k=3, n=None, w=(92, 78, 60, 85, 50)):
    return box(''.join(f'<div class="gb" style="width:{w[i % len(w)]}%"></div>' for i in range(k)), n, 'bare')

def kpis(items, n=None):
    c = ''.join(f'<div class="kp"><div class="kl">{e(l)}</div><div class="kv">{e(v)}</div>'
                f'{f"<div class=kd>{e(d)}</div>" if d else ""}</div>' for l, v, *r in items for d in [r[0] if r else ''])
    return box(f'<div class="row" style="gap:12px">{c}</div>', n, 'bare')

def table(cols, rows, n=None, hl=None, acc_col=None):
    th = ''.join(f'<th>{e(c)}</th>' for c in cols)
    tr = ''
    for i, r in enumerate(rows):
        td = ''.join(f'<td class="{"ac" if j == acc_col else ""}">{c if str(c).startswith("<") else e(c)}</td>' for j, c in enumerate(r))
        tr += f'<tr class="{"hl" if i == hl else ""}">{td}</tr>'
    return box(f'<table><tr>{th}</tr>{tr}</table>', n)

def lst(items, n=None, hl=None):
    out = ''
    for i, it in enumerate(items):
        t, s, b = (list(it) + ['', ''])[:3]
        out += (f'<div class="li {"hl" if i == hl else ""}"><div><div class="lt">{e(t)}</div>'
                f'<div class="ls">{e(s)}</div></div>{tag(b) if b else ""}</div>')
    return box(out, n)

def tag(t, kind=''):
    return f'<span class="tag {kind}">{e(t)}</span>'

def chips(items, n=None, on=()):
    return box(''.join(f'<span class="chip {"on" if i in on else ""}">{e(c)}</span>' for i, c in enumerate(items)), n, 'bare chips')

def btns(items, n=None):
    return box(''.join(f'<span class="btn {"p" if p else ""}">{e(t)}</span>' for t, p in items), n, 'bare btns')

def chart(kind='line', n=None, h=150, label='', seed=3, k=24, mark=None):
    import math
    vals = [0.5 + 0.35 * math.sin(i * 0.55 + seed) + 0.12 * math.sin(i * 1.7 + seed * 2) for i in range(k)]
    W, Hh = 600, h - 30
    if kind == 'bar':
        bw = W / k
        g = ''.join(f'<rect x="{i*bw+3:.1f}" y="{Hh-v*Hh:.1f}" width="{bw-6:.1f}" height="{v*Hh:.1f}" '
                    f'fill="{"var(--acc)" if i == mark else "var(--ghost2)"}"/>' for i, v in enumerate(vals))
    else:
        pts = ' '.join(f'{i*W/(k-1):.1f},{Hh-v*Hh:.1f}' for i, v in enumerate(vals))
        g = f'<polyline points="{pts}" fill="none" stroke="var(--acc)" stroke-width="3"/>'
        if mark is not None:
            g += f'<line x1="{mark*W/(k-1):.1f}" y1="0" x2="{mark*W/(k-1):.1f}" y2="{Hh}" stroke="var(--mute)" stroke-dasharray="4 4"/>'
    lab = f'<div class="cl">{e(label)}</div>' if label else ''
    return box(f'{lab}<svg viewBox="0 0 {W} {Hh}" preserveAspectRatio="none" style="width:100%;height:{Hh}px">'
               f'<g stroke="var(--line)">' + ''.join(f'<line x1="0" x2="{W}" y1="{Hh*q/4}" y2="{Hh*q/4}"/>' for q in range(1, 4)) +
               f'</g>{g}</svg>', n)

def mapbox(pins, n=None, h=360):
    p = ''.join(f'<i class="pin {c}" style="left:{x}%;top:{y}%"></i>' for x, y, c in pins)
    return box(f'<div class="map" style="height:{h}px">{p}</div>', n, 'flush')

def push(app, title, body, actions=(), n=None, time='7:02'):
    a = ''.join(f'<span class="btn {"p" if p else ""}">{e(t)}</span>' for t, p in actions)
    return box(f'<div class="ph"><span>{e(app)}</span><span>{e(time)}</span></div><div class="pt">{e(title)}</div>'
               f'<div class="pb">{e(body)}</div>{f"<div class=btns>{a}</div>" if a else ""}', n, 'push')

def bubble(t, me=False, n=None):
    return f'<div class="bub {"me" if me else ""}">{mk(n)}{e(t)}</div>'

def field(label, value, n=None, ok=None):
    st = '' if ok is None else tag('OK', 'ok') if ok else tag('CHECK', 'warn')
    return box(f'<div class="fl">{e(label)}</div><div class="fv">{e(value)}{st}</div>', n)

def timer(label, value, state='', n=None):
    return box(f'<div class="kl">{e(label)}</div><div class="tv">{e(value)}</div><div class="kd">{e(state)}</div>', n, 'timer' + (' live' if state.lower().startswith('running') else ''))

def steps(items, active=0, n=None):
    s = ''.join(f'<div class="st {"done" if i < active else "on" if i == active else ""}"><i>{i+1}</i>{e(t)}</div>' for i, t in enumerate(items))
    return box(f'<div class="steps">{s}</div>', n, 'bare')

def tree(items, n=None):
    s = ''.join(f'<div class="tr" style="padding-left:{lv*34}px">{"└ " if lv else ""}<span>{e(t)}</span>{tag(b) if b else ""}</div>' for lv, t, b in items)
    return box(s, n)

def kanban(cols, n=None):
    c = ''.join(f'<div class="kc"><div class="kh">{e(t)} <span>{len(cards)}</span></div>' +
                ''.join(f'<div class="kk {"hl" if str(k).startswith("*") else ""}">{e(str(k).lstrip("*"))}</div>' for k in cards) + '</div>'
                for t, cards in cols)
    return box(f'<div class="row" style="gap:10px">{c}</div>', n, 'bare')

def gauge(label, v, n=None, note=''):
    return box(f'<div class="kl">{e(label)}</div><div class="gg"><div style="width:{v*100:.0f}%"></div></div><div class="kd">{e(note)}</div>', n)

def email(frm, subj, n=None):
    return box(f'<div class="em"><div class="fl">From</div><div>{e(frm)}</div><div class="fl">Subject</div><div><b>{e(subj)}</b></div></div>', n)

def banner(t, n=None):
    return box(e(t), n, 'banner')

def search(t, n=None):
    return box(f'<span class="q">⌕</span> {e(t)}', n, 'search')
