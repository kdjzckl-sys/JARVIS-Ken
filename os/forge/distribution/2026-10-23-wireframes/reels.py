"""Carousel reels: one 9:16 reel per venture (28), each in its own visual style. Class C, no model.
Run: py -I reels.py [id ...]   ->  reels/NN-<id>.mp4 (1080x1920, 30fps, <=15s, silent AAC track) + reels/covers/NN-<id>.png

Design rules come from the learning layer (os/altego/startup-reels-lab/hypotheses.md + FINDINGS.md, 222 scored reels):
  H04b holding  <=15s beats longer on brand accounts (3.34x vs 1.0x)        -> every cut <=15s
  H01/H01b/H19  identity and secret hooks beat the account's normal          -> every hook is identity or secret
  H18 holding   contrarian hooks lag (0.29x); H03 question hooks don't help   -> none used
  H06 + showcase rule 3: no product UI on the cover; UI enters after 5s      -> screens start at >=5.0s
  on_screen_text True 2.58x vs 1.07x                                         -> text on every scene
  showcase rule 4: dark grade ran 0.37x on product cuts                     -> 22 of 28 styles are light
  reel-lab R-03: grain and duotone die in compression                        -> flat colour, no grain
  reel-lab R-06 (hypothesis): first-second motion                            -> punch-in on the hook
Copy stays inside the safe zone y 330-1450, x 90-990.
"""
import re, sys, json, subprocess, shutil
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from wf import e
from build import CSS, FONTS
from eli5 import E

# id: (hook_type, hook, short line, (step1, step2, step3), end-card fine print)
COPY = {
 'warrant': ('identity', 'If you make gadgets sold in Europe, read this.', 'Find the software hole. Fix it. Prove it.', ('A hole is found', 'The timer starts', 'Fix it and prove it'), 'Concept. Not legal advice.'),
 'holdfast': ('identity', 'For every freshman who feels alone on campus.', 'Small friend groups that keep students in college.', ('Join a pod of six', 'Check in every week', 'Nobody slips away'), 'Concept. Nothing built yet.'),
 'propsignal': ('secret', 'How investors find houses before they hit the market.', 'A metal detector for houses about to sell.', ('Read public records', 'Spot trouble signs', 'Call first'), 'Prototype. Sample data.'),
 'wall-street-os': ('secret', 'How bankers find owners who are ready to sell.', 'A treasure map of companies ready to sell.', ('Describe your buyer', 'Find ready owners', 'Ten names every Monday'), 'Prototype. Sample companies.'),
 'alt-ego': ('identity', "You're not behind. You're running someone else's plan.", 'A test that shows who you really are.', ('Answer questions', 'Meet your type', 'Get your plan'), 'Free read. Friends beta.'),
 'auctus': ('identity', 'If your team still copies and pastes all day...', 'We build AI helpers for boring office jobs.', ('Find one slow job', 'Build the helper', 'Get hours back'), 'Sample business shown.'),
 'keel': ('identity', 'For founders whose inbox runs their whole day.', 'A helper that drafts it. You just say yes.', ('Keel reads ahead', 'It drafts the answer', 'You tap yes'), 'Concept. Nothing built yet.'),
 'tempo': ('secret', 'Where the lost days in a house sale hide.', 'Find the wasted days. Take them out.', ('Time every step', 'Spot the dead days', 'Close faster'), 'Prototype. Sample deal.'),
 'rate-exposure': ('identity', 'If your company has a loan, watch the Fed.', 'See what each Fed move costs you.', ('Upload your loans', 'Pick a Fed move', 'See the dollars'), 'Prototype. Sample company.'),
 'trading-floor': ('identity', 'For students who want a seat on a trading desk.', 'A trading video game with fake money.', ('Pick your role', 'Buy and sell', 'Get your score'), 'Practice only. Fake money.'),
 'fomc-engine': ('secret', 'The Fed forecast that keeps score on itself.', "Guesses the Fed's next move, then keeps score.", ('Read 36 years', 'Give the odds', 'Score every guess'), 'Sample odds. Not investment advice.'),
 'interview-desk': ('identity', 'For students with a bank interview coming up.', 'A coach that asks hard questions and grades you.', ('Get a question', 'Answer out loud', 'Get graded'), 'Prototype.'),
 'sales-trainer': ('identity', 'If "send me an email" ends every cold call you make...', 'Practice calls with a grumpy pretend customer.', ('Call the pretend buyer', 'Handle the pushback', 'Fix one thing'), 'Prototype. Pretend customers only.'),
 'students-as-stocks': ('identity', "If you're a student worth betting on, watch this.", "A baseball card for a student's growth.", ('Build your card', 'Show your growth', 'Get backed'), 'Prototype. Sample student.'),
 'autism-dating-app': ('identity', 'For autistic adults tired of guessing on dating apps.', 'Clear profiles. Calm messages. People nearby.', ('Say how you talk', 'Match nearby', 'Talk when ready'), 'Idea. Nothing built yet.'),
 'friday': ('secret', 'The meeting helper that shows you the answer.', 'It listens and puts the answer on screen.', ('It listens', 'It hears the question', 'You see the answer'), 'Prototype. Check your local recording laws.'),
 'leadgen-enterprise': ('identity', 'If you keep calling the front desk instead of the boss...', 'A phone book where every number is checked.', ('Pick who to reach', 'Check every number', 'Pay for good ones'), 'Prototype. Demo data.'),
 'listing-ai': ('identity', 'For agents who hate writing listing ads.', 'Type the house in. Get the ad out.', ('Type the details', 'Press one button', 'Post everywhere'), 'Prototype. Sample house.'),
 're-lead-ai': ('secret', 'Why agents lose buyers at midnight.', 'It answers house questions in seconds.', ('A buyer asks', 'It answers fast', 'The agent gets a buyer'), 'Prototype. Sample lead.'),
 'revive-iq': ('secret', 'The deals hiding in your old contact list.', 'Friendly notes that wake up old customers.', ('Upload your list', 'Notes get written', 'You press send'), 'Prototype. Sample contacts.'),
 'list-iq': ('secret', 'How to price a house in five minutes.', 'Prices a house by comparing nearby sales.', ('Type the address', 'Find similar sales', 'Get a price'), 'Prototype. Sample sales.'),
 'lease-reader': ('identity', "If you've never read your whole lease, this is for you.", 'Reads the lease. Pulls out what matters.', ('Upload the lease', 'It reads every page', 'Get one card'), 'Prototype. Sample lease.'),
 'lease-concession-optimizer': ('identity', 'For office owners with an empty floor to fill.', 'Shows three deal options for a new renter.', ('Describe the space', 'Compare three deals', 'Pick and pitch'), 'Prototype. Sample building.'),
 'psie-corcoran': ('secret', "How agents know who's going to sell next.", 'Guesses who might sell soon, and says why.', ('Read public info', 'Score every home', 'Call the top ones'), 'Prototype. Sample homes.'),
 'solar-lead-agent': ('secret', 'Finding the best solar roofs from space.', 'Finds roofs that are perfect for solar.', ('Scan from space', 'Measure the roof', 'Reach the owner'), 'Prototype. Sample roof.'),
 'drone-compliance': ('identity', 'If you build drones in America, read this.', 'Proves where every drone part came from.', ('List every part', 'Find the proof', 'One folder'), 'Parked idea. Sample parts.'),
 'ai-trading-firm': ('identity', 'For traders who want proof, not vibes.', "Write your rules first, so you can't cheat.", ('Lock the rule', 'Test with fake money', 'Keep the record'), 'Paper only. Not investment advice.'),
 'defense-intel': ('secret', 'Defense headlines hide who really got paid.', 'A scoreboard of who the military paid.', ('Payments get posted', 'Match each to a company', 'See the winners'), 'Public data. Not investment advice.'),
}

# id: (display family, weight or None, bg, ink, accent, pattern, layout 0-3, xfade transition, light?)
STYLE = {
 'warrant': ('Archivo Black', None, '#FFF4E8', '#1A1A1A', '#E5383B', 'stripes', 0, 'wipeleft', 1),
 'holdfast': ('Fraunces', 800, '#F3EFE6', '#1F2A24', '#2F7D6D', 'circle', 1, 'circleopen', 1),
 'propsignal': ('Bricolage Grotesque', 800, '#FFE8CC', '#2B1B0E', '#D9480F', 'dots', 2, 'slideup', 1),
 'wall-street-os': ('DM Serif Display', None, '#0E1A2B', '#F5EBDD', '#D4AF37', 'rings', 3, 'fadeblack', 0),
 'alt-ego': ('Unbounded', 800, '#EDE7FF', '#1B1340', '#6D28D9', 'mesh', 0, 'radial', 1),
 'auctus': ('Sora', 800, '#E6F4FF', '#0B2540', '#0369A1', 'grid', 1, 'smoothleft', 1),
 'keel': ('Instrument Serif', None, '#E8FAF6', '#0F2E2A', '#0F8A79', 'split', 2, 'coverup', 1),
 'tempo': ('Bebas Neue', None, '#1C1017', '#FFE4EC', '#FB7185', 'bands', 3, 'hlslice', 0),
 'rate-exposure': ('IBM Plex Serif', 700, '#F4F6FB', '#111827', '#2563EB', 'grid', 0, 'wipeup', 1),
 'trading-floor': ('Space Mono', 700, '#031418', '#CFFAFE', '#22D3EE', 'grid', 1, 'pixelize', 0),
 'fomc-engine': ('Young Serif', None, '#F7FBEA', '#1F2A0E', '#4D7C0F', 'rings', 2, 'dissolve', 1),
 'interview-desk': ('Playfair Display', 800, '#FFF0F6', '#3A0A22', '#BE185D', 'corner', 3, 'squeezeh', 1),
 'sales-trainer': ('Anton', None, '#FFD43B', '#1A1300', '#C2410C', 'stripes', 0, 'zoomin', 1),
 'students-as-stocks': ('Chivo', 800, '#ECFDF5', '#052E1C', '#047857', 'dots', 1, 'diagtl', 1),
 'autism-dating-app': ('Lexend', 700, '#FDF2F8', '#3B0A2A', '#BE185D', 'circle', 2, 'fade', 1),
 'friday': ('Syne', 800, '#12051A', '#FAE8FF', '#E879F9', 'mesh', 3, 'hblur', 0),
 'leadgen-enterprise': ('Big Shoulders Display', 900, '#F5F3FF', '#1E1B4B', '#6D28D9', 'bands', 0, 'revealright', 1),
 'listing-ai': ('Libre Baskerville', 700, '#FFF7ED', '#431407', '#C2410C', 'paper', 1, 'slideleft', 1),
 're-lead-ai': ('Outfit', 800, '#1A0B0B', '#FFE4E6', '#F87171', 'dots', 2, 'vuslice', 0),
 'revive-iq': ('Gloock', None, '#F0F4FF', '#1E1B4B', '#4F46E5', 'circle', 3, 'circleclose', 1),
 'list-iq': ('Righteous', None, '#FEFCE8', '#1C1917', '#A16207', 'grid', 0, 'wipedown', 1),
 'lease-reader': ('Epilogue', 800, '#EFF6FF', '#0C1A33', '#1D4ED8', 'paper', 1, 'revealdown', 1),
 'lease-concession-optimizer': ('Familjen Grotesk', 700, '#0B2A2A', '#E6FFFA', '#2DD4BF', 'split', 2, 'horzopen', 0),
 'psie-corcoran': ('Darker Grotesque', 900, '#FFF1F2', '#4C0519', '#E11D48', 'rings', 3, 'diagbr', 1),
 'solar-lead-agent': ('Krona One', None, '#FFFBEB', '#1C1404', '#D97706', 'circle', 0, 'fadewhite', 1),
 'drone-compliance': ('Rubik Mono One', None, '#F1F5E9', '#1A2E05', '#4D7C0F', 'stripes', 1, 'rectcrop', 1),
 'ai-trading-firm': ('JetBrains Mono', 800, '#0A1022', '#DBEAFE', '#60A5FA', 'grid', 2, 'distance', 0),
 'defense-intel': ('Bowlby One', None, '#EEF2E2', '#1F2610', '#4D6B12', 'bands', 3, 'vertclose', 1),
}

# seconds per scene: hook, short line, step 1, step 2, step 3, end. xfade lengths between them.
DUR = [2.6, 3.8, 2.0, 1.9, 2.3, 2.6]
XF = [0.3, 0.3, 0.25, 0.25, 0.3]

PAT = {
 'stripes': 'repeating-linear-gradient(135deg,color-mix(in srgb,var(--acc) 10%,transparent) 0 26px,transparent 26px 52px)',
 'circle': 'radial-gradient(circle at 88% 9%,color-mix(in srgb,var(--acc) 22%,transparent) 0 300px,transparent 302px)',
 'dots': 'radial-gradient(color-mix(in srgb,var(--ink) 14%,transparent) 2.5px,transparent 3px) 0 0/36px 36px',
 'rings': 'repeating-radial-gradient(circle at 50% 108%,transparent 0 70px,color-mix(in srgb,var(--acc) 16%,transparent) 70px 73px)',
 'mesh': 'radial-gradient(at 18% 12%,color-mix(in srgb,var(--acc) 34%,transparent),transparent 52%),radial-gradient(at 86% 88%,color-mix(in srgb,var(--acc) 26%,transparent),transparent 48%)',
 'grid': 'linear-gradient(color-mix(in srgb,var(--ink) 7%,transparent) 1.5px,transparent 1.5px) 0 0/72px 72px,linear-gradient(90deg,color-mix(in srgb,var(--ink) 7%,transparent) 1.5px,transparent 1.5px) 0 0/72px 72px',
 'split': 'linear-gradient(180deg,transparent 0 60%,color-mix(in srgb,var(--acc) 18%,transparent) 60%)',
 'bands': 'repeating-linear-gradient(0deg,transparent 0 150px,color-mix(in srgb,var(--acc) 10%,transparent) 150px 220px)',
 'corner': 'linear-gradient(135deg,var(--acc) 0 230px,transparent 231px)',
 'paper': 'linear-gradient(transparent,transparent)',
}

RCSS = """
.rl{width:1080px;height:1920px;position:relative;overflow:hidden;background:var(--bgimg),var(--bg);color:var(--ink);font-family:Inter,system-ui,sans-serif}
.rl.paper{box-shadow:inset 0 0 0 36px var(--bg),inset 0 0 0 40px color-mix(in srgb,var(--ink) 35%,transparent)}
.safe{position:absolute;left:90px;right:90px;top:330px;bottom:470px;display:flex;flex-direction:column}
.lay0{justify-content:flex-start}.lay1{justify-content:center;text-align:center;align-items:center}.lay2{justify-content:flex-end}
.lay3{justify-content:center}.lay3 .card{background:var(--acc);color:var(--bg);padding:56px 52px;border-radius:28px}
.lab{font:700 30px 'JetBrains Mono',monospace;letter-spacing:.16em;color:var(--acc);text-transform:uppercase}
.lay3 .card .lab{color:var(--bg);opacity:.85}
.disp{font-family:var(--disp);font-weight:var(--dw);line-height:1.04;letter-spacing:-.01em;margin-top:26px;text-wrap:balance}
.hook .disp{font-size:var(--hs)}.short .disp{font-size:var(--ss)}
.mark{position:absolute;left:90px;top:200px;font:700 28px 'JetBrains Mono',monospace;letter-spacing:.18em;display:flex;align-items:center;gap:14px}
.mark i{width:22px;height:22px;border-radius:5px;background:var(--acc)}
.rsteps{position:absolute;left:90px;right:90px;top:300px;display:flex;flex-direction:column;gap:14px}
.rst{display:flex;align-items:center;gap:22px;font-family:var(--disp);font-weight:var(--dw);font-size:48px;line-height:1.1;opacity:.28}
.rst b{flex:none;width:66px;height:66px;border-radius:50%;border:4px solid var(--acc);color:var(--acc);display:grid;place-items:center;font:800 32px Inter}
.rst.on{opacity:1}.rst.on b{background:var(--acc);color:var(--bg)}.rst.past{opacity:.6}
.rstage{position:absolute;left:90px;right:90px;top:640px;bottom:300px;display:flex;justify-content:center;align-items:center}
.rstage .dev{margin:0;width:940px;max-height:980px}.rstage .dev .body,.rstage .dev .nav{zoom:1.22}
.rstage .phone{width:540px;height:1000px}.rstage .phone .scr{zoom:1.3}
.end .disp{font-size:112px}.end .cta{margin-top:34px;font-size:46px;font-weight:700}
.end .cta span{background:var(--acc);color:var(--bg);padding:4px 16px;border-radius:10px}
.end .nm{margin-top:60px;font:700 30px 'JetBrains Mono',monospace;letter-spacing:.14em;color:var(--acc)}
.end .fp{margin-top:14px;font-size:24px;opacity:.7}
.txt{color:var(--ink)!important}
.card .cta span{background:var(--bg);color:var(--acc)}.card .nm{color:var(--bg)}
.rstage .desk .body,.rstage .desk .nav{zoom:1.4}
"""

def theme(light):
    if light:
        return ('--panel:#FFFFFF;--panel2:#F7F8FA;--line:#D9DEE4;--mute:#5F6B76;--ghost:#EEF1F4;--ghost2:#D3D9DF;')
    return ('--panel:#11151A;--panel2:#161B21;--line:#2B333D;--mute:#8B95A1;--ghost:#1C232B;--ghost2:#2A333D;')

def font_link(fam, w):
    q = fam.replace(' ', '+') + (f':wght@{w}' if w else '')
    return f'<link href="https://fonts.googleapis.com/css2?family={q}&display=swap" rel="stylesheet">'

def frame(x, inner, cls=''):
    fam, w, bg, ink, acc, pat, lay, tr, light = STYLE[x['id']]
    v = (f"--bg:{bg};--ink:{ink};--acc:{acc};--bgimg:{PAT[pat]};--disp:'{fam}',Inter,sans-serif;--dw:{w or 400};"
         + theme(light))
    return f'<div class="rl {pat if pat == "paper" else ""} {cls}" style="{v}">{inner}</div>'

def size(text, big, mid, small):
    n = len(text)
    return big if n <= 34 else mid if n <= 52 else small

def scenes(x):
    hook_t, hook, short, steps, fine = COPY[x['id']]
    lay = STYLE[x['id']][6]
    mark = f'<div class="mark"><i></i>{e(x["name"])}</div>'
    def text(lab, body, kind, varname, px):
        inner = f'<div class="lab">{e(lab)}</div><div class="disp">{e(body)}</div>'
        if lay == 3: inner = f'<div class="card">{inner}</div>'
        return frame(x, f'{mark}<div class="safe lay{lay} {kind}" style="--{varname}:{px}px">{inner}</div>')
    out = [text('Wait for it' if hook_t == 'secret' else 'This is for you', hook, 'hook', 'hs', size(hook, 104, 90, 78)),
           text('In plain words', short, 'short', 'ss', size(short, 98, 86, 76))]
    ui = re.sub(r'<i class="mk">\d+</i>', '', x['ui'])
    if x['form'] == 'phone':
        dev = f'<div class="phone"><div class="notch"></div><div class="scr">{ui}</div></div>'
    else:
        dev = f'<div class="dev desk"><div class="chrome"><i></i><i></i><i></i><span>{e(x["id"])}.app</span></div>{ui}</div>'
    for k in range(3):
        st = ''.join(f'<div class="rst {"on" if i == k else "past" if i < k else ""}"><b>{i+1}</b>{e(s)}</div>' for i, s in enumerate(steps))
        out.append(frame(x, f'{mark}<div class="rsteps">{st}</div><div class="rstage">{dev}</div>'))
    end = (f'<div class="disp">Would you use this?</div><div class="cta">Comment <span>YES</span> or <span>NO</span></div>'
           f'<div class="nm">{e(x["name"])} · {e(x["stage"])}</div><div class="fp">Sample data · {e(fine)}</div>')
    if lay == 3: end = f'<div class="card">{end}</div>'
    out.append(frame(x, f'<div class="safe lay{lay} end">{end}</div>'))
    return out

def page(x, body):
    fam, w = STYLE[x['id']][:2]
    return (f'<!doctype html><html><head><meta charset="utf-8">{FONTS}{font_link(fam, w)}<style>{CSS}{RCSS}'
            f'body{{margin:0;width:1080px;height:1920px;overflow:hidden}}</style></head><body>{body}</body></html>')

def encode(pngs, out, transitions):
    # Two passes to stay inside a low-RAM box: (1) each scene -> its own short clip, one input at a time;
    # (2) crossfade the finished 1080x1920 clips. Same frames as the old single filtergraph, a fraction of the memory.
    sig = transitions
    tr = [sig, sig, 'fade', 'fade', sig]
    lim = ['-threads', '1', '-filter_threads', '1']
    def run(cmd):
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode: raise SystemExit(r.stderr[-1500:])
    clips = []
    for i, (p, d) in enumerate(zip(pngs, DUR)):
        n = int(round(d * 30))
        z = "max(1.0,1.12-0.008*on)" if i == 0 else "min(1.0+0.0006*on,1.06)" if i < 5 else "1.0"
        vf = (f"scale=1620:2880,zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1080x1920:fps=30,"
              f"trim=end_frame={n},setpts=PTS-STARTPTS,format=yuv420p")
        c = Path(str(out) + f'.part{i}.mp4')
        run(['ffmpeg', '-v', 'error', '-y', *lim, '-i', str(p), '-vf', vf, '-frames:v', str(n),
             '-c:v', 'libx264', '-preset', 'medium', '-crf', '14', '-pix_fmt', 'yuv420p', '-r', '30', str(c)])
        clips.append(c)
    a, fc = [], []
    for c in clips: a += ['-i', str(c)]
    prev, off = '0:v', 0.0
    for i in range(1, len(clips)):
        off += DUR[i - 1] - XF[i - 1]
        fc.append(f'[{prev}][{i}:v]xfade=transition={tr[i-1]}:duration={XF[i-1]}:offset={off:.3f}[x{i}]')
        prev = f'x{i}'
    total = sum(DUR) - sum(XF)
    a += ['-f', 'lavfi', '-t', f'{total:.3f}', '-i', 'anullsrc=r=48000:cl=stereo']
    run(['ffmpeg', '-v', 'error', '-y', *lim, *a, '-filter_complex', ';'.join(fc), '-map', f'[{prev}]', '-map', f'{len(clips)}:a',
         '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', '30',
         '-c:a', 'aac', '-b:a', '64k', '-shortest', '-movflags', '+faststart', '-f', 'mp4', str(out) + '.tmp'])
    Path(str(out) + '.tmp').replace(out)  # swap in only after ffmpeg succeeded; a failed run never truncates the old reel
    for c in clips: c.unlink()
    ui_at = DUR[0] + DUR[1] - XF[0] - XF[1]
    return round(total, 2), round(ui_at, 2)

def main(ids):
    from playwright.sync_api import sync_playwright
    out = HERE / 'reels'; (out / 'covers').mkdir(parents=True, exist_ok=True)
    tmp = HERE / 'reels' / '_frames'; tmp.mkdir(exist_ok=True)
    meta = {}
    mp = out / 'reels.json'
    if mp.exists(): meta = json.loads(mp.read_text(encoding='utf-8'))
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1920})
        for i, x in enumerate(E, 1):
            if ids and x['id'] not in ids: continue
            stem = f'{i:02d}-{x["id"]}'
            pngs = []
            for k, s in enumerate(scenes(x)):
                pg.set_content(page(x, s), wait_until='networkidle'); pg.evaluate('document.fonts.ready')
                f = tmp / f'{stem}-{k}.png'; pg.screenshot(path=str(f)); pngs.append(f)
            shutil.copy(pngs[0], out / 'covers' / f'{stem}.png')
            dur, ui_at = encode(pngs, out / f'{stem}.mp4', STYLE[x['id']][7])
            c = COPY[x['id']]; st = STYLE[x['id']]
            meta[x['id']] = dict(file=f'reels/{stem}.mp4', name=x['name'], hook_type=c[0], hook=c[1], short=c[2], steps=list(c[3]),
                                 duration=dur, ui_enters_s=ui_at, font=st[0], pattern=st[5], layout=st[6], transition=st[7],
                                 grade='light' if st[8] else 'dark', on_screen_text=True, faceless=True)
            for f in pngs: f.unlink()
            print(stem, dur, 's')
        b.close()
    mp.write_text(json.dumps(meta, indent=1), encoding='utf-8')
    shutil.rmtree(tmp, ignore_errors=True)

if __name__ == '__main__':
    main(sys.argv[1:])
