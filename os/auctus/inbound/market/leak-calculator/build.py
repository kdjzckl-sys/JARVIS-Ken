#!/usr/bin/env python3
"""Build the closing-leak calculator page for auctussystemsops.com/insights/closing-leak.

The site repo lives OUTSIDE JARVIS and TORQUE doesn't write to it. This script
reads the site's own insights page as a template (head, nav, footer, so the
chrome never drifts), injects the calculator body, and writes
closing-leak.html next to this script. Kenneth copies it to
<site>/insights/closing-leak.html and deploys.

Rules the page holds (ratified 2026-10-07 + OS hard rules):
  - the result shows ON THE PAGE; nothing is emailed or collected
  - no savings % is claimed: the page prices the leak, and the Diagnostic
    finds which part of it is removable
  - one CTA: the free 20-minute call, UTM-tagged for the inbound layer
"""
from __future__ import annotations
import re, sys
from pathlib import Path

SITE = Path(r"C:\Users\lionelke\Downloads\Auctus Website New")
TEMPLATE = SITE / "insights" / "response-time.html"
OUT = Path(__file__).resolve().parent / "closing-leak.html"
sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "bin" / "auctus"))
import booking  # noqa: E402  the one place the booking link lives
BOOK = booking.book("site-closing-leak", medium="calculator")

TITLE = "The closing-leak calculator"
DESC = ("Price the staff hours your closing desk spends chasing documents, payoffs and status "
        "updates. Runs in your browser; nothing is sent anywhere.")

BODY = r"""
<header class="art-head" id="main">
  <div class="wrap">
    <div class="meta">
      <span class="eyebrow">Calculator</span>
      <span class="label">Title &amp; settlement</span>
      <span class="label">2 min</span>
    </div>
    <h1>What is the chasing <em>costing</em> you?</h1>
    <p class="standfirst">Every closing has hours in it that aren't closing work: following up on payoff letters, lender conditions, missing signatures, the third "any update?" call. Put in your own numbers. The math runs in your browser and nothing you type leaves this page.</p>
  </div>
</header>

<div class="wrap">
<article class="body">

<form class="leak" id="leak" onsubmit="return false" aria-describedby="leak-note">
  <p class="leak-note" id="leak-note">The numbers below are an example. Replace them with yours.</p>
  <label>Closings per month
    <input type="number" id="files" min="0" step="1" value="40" inputmode="numeric"></label>
  <label>Staff hours spent chasing, per file
    <span class="hint">payoffs, lender conditions, docs, status calls</span>
    <input type="number" id="hrs" min="0" step="0.25" value="3" inputmode="decimal"></label>
  <label>Loaded cost of that staff hour ($)
    <span class="hint">wage plus taxes and benefits</span>
    <input type="number" id="rate" min="0" step="1" value="35" inputmode="decimal"></label>
  <label>Share of closings that slip their scheduled date (%)
    <input type="number" id="slip" min="0" max="100" step="1" value="10" inputmode="numeric"></label>
</form>

<div class="leak-out" aria-live="polite">
  <div><span class="k">Hours a month spent chasing</span><span class="v" id="o-hours">-</span></div>
  <div><span class="k">What those hours cost a month</span><span class="v" id="o-month">-</span></div>
  <div><span class="k">A year</span><span class="v big" id="o-year">-</span></div>
  <div><span class="k">Full-time people that equals</span><span class="v" id="o-fte">-</span></div>
  <div><span class="k">Closings slipping a month</span><span class="v" id="o-slip">-</span></div>
</div>

<h2>What this number <em>is</em> and isn't</h2>
<p>It's the cost of the chasing, not a promise about how much of it goes away. Some of it is removable: status updates nobody needs a person for, document requests that can go out the moment a file opens, conditions that can be tracked instead of remembered. Some of it isn't. Which part is which depends on how your desk actually runs, and that's what a Diagnostic measures.</p>
<p>If the yearly figure is small, you probably don't need us, and that's a fine answer to get from a calculator.</p>

</article>
</div>

<section class="art-cta">
  <div class="wrap">
    <h2>Want to know which hours are <em>removable</em>?</h2>
    <p>Book a free 20-minute call. Bring this number. If there's nothing worth fixing, I'll say so.</p>
    <div class="actions">
      <a href="__BOOK__" target="_blank" rel="noopener noreferrer" class="cta">Book a free 20-minute call &rarr;</a>
      <a href="/insights/" class="cta ghost">More writing</a>
    </div>
  </div>
</section>

<style>
.leak{display:grid;grid-template-columns:1fr 1fr;gap:18px 24px;margin:8px 0 28px}
.leak-note{grid-column:1/-1;margin:0;color:var(--cream-faint,#8a8778);font-size:.9rem}
.leak label{display:flex;flex-direction:column;gap:6px;font-size:.95rem;color:var(--cream,#ece7da)}
.leak .hint{font-size:.8rem;color:var(--cream-faint,#8a8778)}
.leak input{font:500 1.05rem 'JetBrains Mono',monospace;background:var(--ink-2,#15140f);color:var(--cream,#ece7da);
  border:1px solid var(--rule,#2a2823);border-radius:8px;padding:10px 12px;min-height:44px;width:100%;box-sizing:border-box}
.leak input:focus-visible{outline:2px solid var(--green,#16b36a);outline-offset:2px}
.leak-out{border:1px solid var(--rule,#2a2823);border-radius:12px;background:var(--ink-2,#15140f);padding:8px 20px;margin-bottom:36px}
.leak-out>div{display:flex;justify-content:space-between;align-items:baseline;gap:16px;padding:12px 0;border-bottom:1px solid var(--rule,#2a2823)}
.leak-out>div:last-child{border-bottom:0}
.leak-out .k{color:var(--cream-dim,#b4b09f)}
.leak-out .v{font:500 1.1rem 'JetBrains Mono',monospace;color:var(--cream,#ece7da);white-space:nowrap}
.leak-out .v.big{font-size:1.6rem;color:var(--green,#16b36a)}
@media (max-width:640px){.leak{grid-template-columns:1fr}.leak-out>div{flex-direction:column;gap:4px}}
</style>
<script>
(function(){
  var $=function(id){return document.getElementById(id)};
  var usd=new Intl.NumberFormat('en-US',{style:'currency',currency:'USD',maximumFractionDigits:0});
  var num=new Intl.NumberFormat('en-US',{maximumFractionDigits:1});
  function v(id){var x=parseFloat($(id).value);return isFinite(x)&&x>=0?x:0}
  function run(){
    var files=v('files'),hrs=v('hrs'),rate=v('rate'),slip=Math.min(v('slip'),100);
    var hours=files*hrs,month=hours*rate;
    $('o-hours').textContent=num.format(hours);
    $('o-month').textContent=usd.format(month);
    $('o-year').textContent=usd.format(month*12);
    $('o-fte').textContent=num.format(hours/160);
    $('o-slip').textContent=num.format(files*slip/100);
  }
  ['files','hrs','rate','slip'].forEach(function(id){$(id).addEventListener('input',run)});
  run();
})();
</script>
"""


def main() -> int:
    if not TEMPLATE.exists():
        sys.exit(f"template missing: {TEMPLATE}")
    t = TEMPLATE.read_text(encoding="utf-8")
    head, rest = t.split("<body>", 1)
    nav = rest.split('<header class="art-head"', 1)[0]
    footer = "<footer>" + rest.split("<footer>", 1)[1]
    # retarget head metadata
    head = re.sub(r"<title>.*?</title>", f"<title>{TITLE} | Auctus Systems &amp; Ops</title>", head, flags=re.S)
    head = head.replace("/insights/response-time", "/insights/closing-leak")
    head = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', "", head, flags=re.S)
    old_title = re.search(r'og:title" content="([^"]+)"', head).group(1)
    old_desc = re.search(r'name="description" content="([^"]+)"', head).group(1)
    head = head.replace(old_title, TITLE).replace(old_desc, DESC)
    head = head.replace('content="article"', 'content="website"')
    nav = re.sub(r'href="https://calendly\.com/[^"]*"', f'href="{BOOK}"', nav, count=1)
    nav = nav.replace("Find your bottleneck &rarr;", booking.CTA_NAV)
    if booking.ANALYTICS not in head:
        head = head.replace("</head>", booking.ANALYTICS + "\n</head>", 1)
    page = head + "<body>" + nav + BODY.replace("__BOOK__", BOOK) + "\n" + footer
    OUT.write_text(page, encoding="utf-8")
    print(OUT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
