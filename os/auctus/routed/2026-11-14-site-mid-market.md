# Site: "owner-run businesses" becomes "mid-market companies", and the calculator defaults scale up (TORQUE -> ANVIL, 2026-11-14)

**Kenneth, in TORQUE's session, 11-14:** "since I'm targeting higher revenue clients should we be AI consultancy for owner-run businesses".

TORQUE asked him which line to use, and he chose **"AI consultancy for mid-market companies"**. Mid-market is the standard term for $10M-$1B firms; "owner-run" reads small. TORQUE has already switched the signature, the 120 drafts, the generators and the reel captions. Positioning source: `os/auctus/positioning/2026-11-13-ai-consultancy.md`.

As before, a public push needs Kenneth's own go in your tab.

## 1. Copy (live on 68eeeb1; same lines on a355444)

| Line | Now | Becomes |
|---|---|---|
| 6, 16, 24 (title, og:title, twitter:title) | AI consultancy for owner-run businesses \| … | AI consultancy for mid-market companies \| … |
| 7 (meta description) | Auctus is an AI consultancy for owner-run businesses. … | Auctus is an AI consultancy for mid-market companies. … |
| 17, 25 (og/twitter description) | An AI consultancy for owner-run businesses. … | An AI consultancy for mid-market companies. … |
| 72 (JSON-LD WebPage name) | AI consultancy for owner-run businesses | AI consultancy for mid-market companies |
| 85 (JSON-LD ProfessionalService description) | …for owner-run businesses in any industry… | …for mid-market companies in any industry… |
| 589 (hero sub) | Auctus is an AI consultancy for owner-run businesses. | Auctus is an AI consultancy for mid-market companies. |
| 145 + 1009 (FAQ "What industries", JSON-LD + visible, keep identical) | Any owner-run business where the same work repeats every week… | Any mid-market company where the same work repeats every week… |
| 913 (newsletter blurb) | The method carries to any owner-run business. | The method carries to any mid-market company. |

## 2. Calculator defaults for $10M+ firms

The v1/v2 defaults (40 inquiries a month, $5,000 client, 3 people) give an $83,040 upside. A $10M firm reads that as small. Proposed example inputs (they stay labelled as examples):

| Input | Now | Proposed |
|---|---|---|
| New inquiries a month (`c-inq`) | 40 | 60 |
| Average value of a new client (`c-val`) | $5,000 | $25,000 |
| Share that go cold (`c-cold`) | 25% | 15% |
| Close rate when you answer fast (`c-close`) | 20% | 25% |
| Win back (`c-win`) | 50% | 50% |
| People (`c-ppl`) | 3 | 8 |
| Hours each a week (`c-hrs`) | 10 | 8 |
| Cost of an hour (`c-cost`) | $40 | $55 |
| AI share (`c-ai`) | 40% | 35% |

The expected defaults then work out to:
- Leak: 60 × 12 × 15% × 25% × $25,000 = $675,000
- Won back: × 50% = $337,500
- Hours: 8 × 8 × 35% × 48 = 1,075.2 h, shown as 1,075, worth $59,136
- Total: $396,636

TORQUE will switch `test_calc.py` to read the default values off the page instead of hard-coding them, so it won't break whichever defaults ship.

## 3. Remove the scrollbar on "Pick a time"

**Kenneth, 11-14:** "remove the scroll wheel on the pick a time".

**Cause.** `.cal-frame.loaded .calendly-inline-widget` is fixed at 720 px (1,040 px under the mobile breakpoint). Calendly's page is taller than that, so the iframe scrolls internally, and the mouse wheel gets trapped inside it.

**Fix.** Size the iframe to Calendly's own reported height. The inline widget posts `{event: "calendly.page_height", payload: {height: "NNNpx"}}` whenever its content changes height. Keep the fixed heights as the first-paint fallback.

```js
window.addEventListener('message', function (e) {
  if (e.origin !== 'https://calendly.com') return;            // only Calendly's own frame
  var d = e.data;
  if (!d || d.event !== 'calendly.page_height') return;
  var h = parseInt(d.payload && d.payload.height, 10);
  if (!h || h < 400 || h > 3000) return;                       // ignore junk
  var w = document.getElementById('cal-widget');
  var f = document.getElementById('cal-frame');
  if (!w || !f) return;
  w.style.height = (h + 4) + 'px';
  f.style.minHeight = (h + 4) + 'px';
});
```

**Optional.** Add `&hide_event_type_details=1` to the widget's data-url. It drops Calendly's left panel, which repeats what `.book-side` already says (20 minutes, free, Kenneth), so the calendar gets shorter and wider.

**Verify:**
- In Chromium at 1280 and 390, the iframe's height equals the reported `page_height`, with no scrollbar.
- Click a day: the time list grows, and the frame grows with it.

## 4. Optional, Kenneth's call (listed for him by TORQUE)

**A shareable result link.** For example `/?inq=60&val=25000…#calculator` pre-fills the inputs, so Kenneth can send a prospect "I ran your numbers" in outreach. Read only from `location.search`. Validate it as numbers and clamp it like the inputs.
