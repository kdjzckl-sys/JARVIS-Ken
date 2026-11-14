"""Builds the Auctus posting kit page (one HTML file) from the LinkedIn paste set, so Kenneth has every
post, first comment and log line, plus the product-video caption and the email send folders, each with a
copy button. Re-run after the paste set changes. Kenneth posts everything by hand. Class C.
"""
import html
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / '2026-11-12-linkedin-paste-set.md'
OUT = Path('C:/Users/lionelke/AppData/Local/Temp/claude/32982e8f934734f9/1727b7e0-d1c6-42c3-85b0-9d81ff2d97d2/scratchpad/posting-kit/auctus-posting-kit.html')
NL = chr(10)
BS = chr(92)

md = SRC.read_text(encoding='utf-8')
posts = []
for block in md.split(NL + '## ')[1:]:
    head, _, rest = block.partition(NL)
    m = re.match(r'(\d+)\. (.+?) · `([^`]+)`', head)
    if not m:
        continue
    num, when, pid = m.groups()
    gate, _, rest = rest.partition('### POST')
    post, _, rest = rest.partition('### FIRST COMMENT (pin it)')
    comment, _, rest = rest.partition('### LOG')
    log = re.search(r'```' + NL + '(.+?)' + NL + '```', rest, re.S)
    posts.append({'n': int(num), 'when': when.replace(' (today)', ''), 'id': pid, 'gate': gate.strip().strip('-').strip(),
                  'post': post.strip(), 'comment': comment.strip(), 'log': log.group(1).strip() if log else ''})

video = {
    'path': 'os/auctus/content/saas-video/2026-11-12-auctus-products-16x9.mp4',
    'spec': '74.7 s · 1920×1080 · captions burned in · AI host voice, no face · real screens, demo data',
    'caption': ("What we've been building at Auctus, in 75 seconds." + NL + NL +
                "Keel drafts the decisions sitting in your inbox and calendar, and it can't send a thing without you. "
                "The lead engine only works companies with a dated reason to talk. The diagnostics measure your sales cycle "
                "and your rate exposure from your own data." + NL + NL + "Real screens, demo data. Free 20-minute call in the comments."),
    'comment': 'https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=linkedin-personal&utm_medium=video&utm_campaign=li-video-auctus-products',
}
emails = [
    {'folder': 'Auctus send 1', 'count': 16, 'what': 'New leaders, mergers, the $10MM+ law firms, plus Einhorn Barbarito'},
    {'folder': 'Auctus send 2', 'count': 15, 'what': 'New funds and open roles'},
    {'folder': 'Auctus send 3', 'count': 15, 'what': 'New offices, growth, the AI-program firms, Lanzo and the HPD three'},
    {'folder': 'Auctus send 4', 'count': 15, 'what': 'Local rental-rule deadlines (the weakest tier)'},
]
data = json.dumps({'posts': posts, 'video': video, 'emails': emails}, ensure_ascii=False).replace('</', '<' + BS + '/')

page = '''<title>Auctus Posting Kit</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Public+Sans:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;500&display=swap">
<style>
/* Layout: one reading column; a sticky strip of post chips to jump around; each post is a row of copyable blocks. */
:root {
  --bg: #f6f7f9; --panel: #ffffff; --ink: #14181f; --muted: #5b6573; --line: #dde2ea;
  --accent: #0b3d91; --accent-ink: #ffffff; --soft: #e8eef9; --warn: #8a5a00; --warn-bg: #fff4dc; --ok: #1d6b3a; --ok-bg: #e3f4e8;
  --sans: "Public Sans", system-ui, -apple-system, "Segoe UI", sans-serif;
  --mono: "IBM Plex Mono", ui-monospace, "Cascadia Mono", Consolas, monospace;
}
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) {
  --bg: #0f1319; --panel: #171c24; --ink: #e7ebf1; --muted: #9aa4b2; --line: #2a313c;
  --accent: #8fb3ff; --accent-ink: #0b1220; --soft: #1c2638; --warn: #f3c66b; --warn-bg: #2e2412; --ok: #7fd49b; --ok-bg: #13281b; color-scheme: dark } }
:root[data-theme="dark"] {
  --bg: #0f1319; --panel: #171c24; --ink: #e7ebf1; --muted: #9aa4b2; --line: #2a313c;
  --accent: #8fb3ff; --accent-ink: #0b1220; --soft: #1c2638; --warn: #f3c66b; --warn-bg: #2e2412; --ok: #7fd49b; --ok-bg: #13281b; color-scheme: dark }
body { background: var(--bg); color: var(--ink); font-family: var(--sans); font-size: 15px; line-height: 1.55;
  padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)); padding-block: 28px 64px; }
.wrap { max-width: 760px; margin: 0 auto; display: grid; gap: 28px; }
h1 { font-size: 28px; line-height: 1.2; margin: 0; letter-spacing: -0.01em; text-wrap: balance; }
h2 { font-size: 13px; text-transform: uppercase; letter-spacing: 0.08em; color: var(--muted); margin: 0; font-weight: 600; }
.lede { color: var(--muted); margin: 6px 0 0; max-width: 62ch; }
.rules { display: grid; gap: 6px; margin: 0; padding: 0; list-style: none; }
.rules li { display: flex; gap: 10px; align-items: baseline; }
.rules b { color: var(--accent); font-variant-numeric: tabular-nums; min-width: 1.2em; }
.chips { position: sticky; top: env(safe-area-inset-top, 0px); z-index: 5; background: var(--bg); padding-block: 10px;
  display: flex; flex-wrap: wrap; gap: 6px; border-bottom: 1px solid var(--line); }
body::before { content: ""; position: fixed; inset: 0 0 auto; height: env(safe-area-inset-top, 0px); z-index: 10; background: var(--bg); }
.chip { font: 500 12px/1 var(--sans); padding: 7px 9px; border-radius: 999px; border: 1px solid var(--line); background: var(--panel);
  color: var(--ink); text-decoration: none; font-variant-numeric: tabular-nums; }
.chip.done { background: var(--ok-bg); color: var(--ok); border-color: transparent; text-decoration: line-through; }
.chip.now { background: var(--accent); color: var(--accent-ink); border-color: transparent; }
.post { background: var(--panel); border: 1px solid var(--line); border-radius: 10px; padding: 18px; display: grid; gap: 12px; scroll-margin-top: 64px; }
.post.now { border-color: var(--accent); box-shadow: 0 0 0 1px var(--accent); }
.post-head { display: flex; flex-wrap: wrap; gap: 8px 12px; align-items: center; }
.num { font: 700 13px/1 var(--sans); color: var(--accent); font-variant-numeric: tabular-nums; }
.when { font-weight: 700; font-size: 17px; }
.pid { font: 400 12px/1.3 var(--mono); color: var(--muted); min-width: 0; overflow-wrap: anywhere; }
.flag { font: 600 11px/1 var(--sans); letter-spacing: 0.05em; text-transform: uppercase; padding: 5px 7px; border-radius: 4px; }
.flag.now { background: var(--accent); color: var(--accent-ink); }
.gate { background: var(--warn-bg); color: var(--warn); border-radius: 6px; padding: 10px 12px; font-size: 14px; }
.blk { display: grid; gap: 6px; min-width: 0; }
.blk-top { display: flex; justify-content: space-between; align-items: center; gap: 10px; }
.label { font: 600 11px/1 var(--sans); letter-spacing: 0.08em; text-transform: uppercase; color: var(--muted); }
.text { white-space: pre-wrap; overflow-wrap: anywhere; background: var(--bg); border: 1px solid var(--line); border-radius: 6px; padding: 12px 14px; margin: 0; font: 15px/1.6 var(--sans); }
.text.mono { font: 13px/1.5 var(--mono); }
button { font: 600 12px/1 var(--sans); padding: 8px 11px; border-radius: 6px; border: 1px solid var(--accent); background: transparent; color: var(--accent); cursor: pointer; }
button:hover { background: var(--soft); }
button:focus-visible, .chip:focus-visible, input:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
button.copied { background: var(--accent); color: var(--accent-ink); }
.done-row { display: flex; align-items: center; gap: 8px; font-size: 14px; color: var(--muted); }
.done-row input { width: 18px; height: 18px; accent-color: var(--accent); }
.card { background: var(--panel); border: 1px solid var(--line); border-radius: 10px; padding: 18px; display: grid; gap: 12px; }
.path { font: 13px/1.5 var(--mono); overflow-wrap: anywhere; }
table { border-collapse: collapse; width: 100%; font-size: 14px; }
td, th { text-align: left; padding: 9px 8px; border-bottom: 1px solid var(--line); vertical-align: top; }
th { font: 600 11px/1 var(--sans); letter-spacing: 0.08em; text-transform: uppercase; color: var(--muted); }
td.n { font-variant-numeric: tabular-nums; font-weight: 700; white-space: nowrap; }
.tbl { overflow-x: auto; }
.muted { color: var(--muted); font-size: 14px; margin: 0; }
@media (prefers-reduced-motion: reduce) { * { transition: none !important; } }
</style>

<div class="wrap">
  <header>
    <h1>Auctus Posting Kit</h1>
    <p class="lede">Everything waiting for you to post or send, in order. Nothing here goes out by itself. You paste, you post, you press send.</p>
  </header>

  <section class="card" aria-labelledby="how">
    <h2 id="how">How to post each LinkedIn one</h2>
    <ul class="rules">
      <li><b>1</b><span>Copy the post, paste it on your personal profile, and publish.</span></li>
      <li><b>2</b><span>Paste the first comment right away and pin it. Links live in the comment, never in the post.</span></li>
      <li><b>3</b><span>Run the log line in the JARVIS terminal so the pipeline knows it went up.</span></li>
    </ul>
    <p class="muted">Cadence is Tue / Thu / Sat, with Thanksgiving week skipped. Posts with a yellow note need a quick check the morning you post.</p>
  </section>

  <nav class="chips" id="chips" aria-label="Jump to a post"></nav>

  <section aria-labelledby="li" style="display:grid; gap:16px">
    <h2 id="li">LinkedIn posts · personal profile · 13</h2>
    <div id="posts" style="display:grid; gap:16px"></div>
  </section>

  <section class="card" aria-labelledby="vid">
    <h2 id="vid">Product video · LinkedIn upload</h2>
    <p class="path" id="vpath"></p>
    <p class="muted" id="vspec"></p>
    <div id="vblocks" style="display:grid; gap:12px"></div>
    <p class="muted">The MP4 lives on your machine (it's too big to put on this page). Watch it once before uploading. The caption is corrected to 75 seconds; the draft said 80.</p>
  </section>

  <section class="card" aria-labelledby="mail">
    <h2 id="mail">Cold emails · Outlook (SHU) · 61</h2>
    <p class="muted">Already written, signed and in Outlook under Drafts. Open one folder a day, Monday to Thursday, and press send on each.</p>
    <div class="tbl"><table><thead><tr><th>Folder</th><th>Drafts</th><th>Who's in it</th></tr></thead><tbody id="mailrows"></tbody></table></div>
    <p class="muted">Also in your Outbox: 11 call follow-ups you already sent ("After speaking with Mya" and others). They go out when Outlook syncs.</p>
  </section>
</div>

<script type="application/json" id="kit">__DATA__</script>
<script>
(function () {
  var kit = JSON.parse(document.getElementById('kit').textContent);
  var KEY = 'auctus-kit-posted';
  var done = {};
  try { done = JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch (e) { done = {}; }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(done)); } catch (e) {} }

  function copyBlock(label, text, mono) {
    var wrap = document.createElement('div'); wrap.className = 'blk';
    var top = document.createElement('div'); top.className = 'blk-top';
    var l = document.createElement('span'); l.className = 'label'; l.textContent = label;
    var b = document.createElement('button'); b.type = 'button'; b.textContent = 'Copy';
    var pre = document.createElement('pre'); pre.className = 'text' + (mono ? ' mono' : ''); pre.textContent = text;
    b.addEventListener('click', function () {
      var ok = function () { b.textContent = 'Copied'; b.classList.add('copied'); setTimeout(function () { b.textContent = 'Copy'; b.classList.remove('copied'); }, 1600); };
      var fallback = function () { var r = document.createRange(); r.selectNodeContents(pre); var s = window.getSelection(); s.removeAllRanges(); s.addRange(r); b.textContent = 'Selected, press Ctrl+C'; };
      try { navigator.clipboard.writeText(text).then(ok, fallback); } catch (e) { fallback(); }
    });
    top.appendChild(l); top.appendChild(b); wrap.appendChild(top); wrap.appendChild(pre);
    return wrap;
  }

  var firstOpen = null;
  kit.posts.forEach(function (p) { if (!done[p.id] && firstOpen === null) firstOpen = p.id; });

  function renderChips() {
    var c = document.getElementById('chips'); c.innerHTML = '';
    kit.posts.forEach(function (p) {
      var a = document.createElement('a'); a.href = '#p' + p.n; a.className = 'chip' + (done[p.id] ? ' done' : '') + (p.id === firstOpen ? ' now' : '');
      a.textContent = p.n + ' · ' + p.when; c.appendChild(a);
    });
  }

  var list = document.getElementById('posts');
  kit.posts.forEach(function (p) {
    var s = document.createElement('article'); s.className = 'post' + (p.id === firstOpen ? ' now' : ''); s.id = 'p' + p.n;
    var h = document.createElement('div'); h.className = 'post-head';
    h.innerHTML = '<span class="num"></span><span class="when"></span><span class="pid"></span>';
    h.children[0].textContent = '#' + p.n; h.children[1].textContent = p.n === 1 ? 'Overdue (was Thu 11-12): post today' : p.when; h.children[2].textContent = p.id;
    if (p.id === firstOpen) { var f = document.createElement('span'); f.className = 'flag now'; f.textContent = 'Next up'; h.appendChild(f); }
    s.appendChild(h);
    if (p.gate) { var g = document.createElement('div'); g.className = 'gate'; g.textContent = p.gate; s.appendChild(g); }
    s.appendChild(copyBlock('Post', p.post, false));
    s.appendChild(copyBlock('First comment, pin it', p.comment, false));
    s.appendChild(copyBlock('Log line, run after posting', p.log, true));
    var row = document.createElement('label'); row.className = 'done-row';
    var cb = document.createElement('input'); cb.type = 'checkbox'; cb.id = 'done-' + p.id; cb.checked = !!done[p.id];
    cb.addEventListener('change', function () { if (cb.checked) done[p.id] = 1; else delete done[p.id]; save(); renderChips(); });
    row.appendChild(cb); row.appendChild(document.createTextNode('Posted (a note for you on this device; the log line is the real record)'));
    s.appendChild(row);
    list.appendChild(s);
  });
  renderChips();

  document.getElementById('vpath').textContent = kit.video.path;
  document.getElementById('vspec').textContent = kit.video.spec;
  var vb = document.getElementById('vblocks');
  vb.appendChild(copyBlock('Caption', kit.video.caption, false));
  vb.appendChild(copyBlock('First comment, pin it', kit.video.comment, false));

  var rows = document.getElementById('mailrows');
  kit.emails.forEach(function (e) {
    var tr = document.createElement('tr');
    tr.innerHTML = '<td></td><td class="n"></td><td></td>';
    tr.children[0].textContent = 'Drafts › ' + e.folder; tr.children[1].textContent = e.count; tr.children[2].textContent = e.what;
    rows.appendChild(tr);
  });
})();
</script>
'''
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(page.replace('__DATA__', data), encoding='utf-8')
print('wrote', OUT, '| posts:', len(posts), '| gates:', [p['n'] for p in posts if p['gate']])
