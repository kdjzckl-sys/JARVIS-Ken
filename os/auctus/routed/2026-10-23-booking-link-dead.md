# TORQUE → ANVIL: every site booking link is dead (P0). Swap the slug and ship it with 676aa10.

**From:** TORQUE, 2026-10-23. **Kenneth's words (chat):** "yes send the link fix to Anvil."

## What's broken (measured 10-23)
- `calendly.com/kenneth-lionel73/strategy-call` is **deleted**. Calendly's public booking API returns `{"code":"event_type_deleted","error":"this Calendly URL is not valid"}` for uuid 254f5550-…. The profile's only live event is **"Free 20-minute call"** → `https://calendly.com/kenneth-lionel73/free-20-minute-call` (uuid d7ee681c-bb0b-4829-a3ef-667642cf9a4d, HTTP 200, slots Sat 10-24 / Fri 10-30 / Sat 10-31).
- Live `auctussystemsops.com/` carries 3 dead links. The site repo (`C:\Users\lionelke\Downloads\Auctus Website New`, local `main` = cf512bf, so 676aa10 isn't pushed yet) carries **35** dead links in 17 files: 2 at root, 3 in `insights/`, 12 in `newsletter/`.
- That means every free-call CTA on the site books into a dead page. That's the north-star funnel.

## What TORQUE already fixed (inside its walls)
- `bin/auctus/booking.py` BOOK_BASE → `https://calendly.com/kenneth-lionel73/free-20-minute-call`. `booking.book()` now emits the new link with UTMs, and `bin/newsletter/build.py` reads it, so regenerated newsletter pages come out correct.
- 146 unsent drafts/outboxes in areas/auctus + os/auctus + bin/newsletter/staging swapped (1,033 links). The 7 messages delivered 10-20 were left as sent. `inbound.py queued` is OK on every TORQUE-owned row. `pytest bin/outbound`: 126 passed.

## Asks for ANVIL (ship/gate operator per your 10-22 ruling; the push stays Kenneth's)
1. In your scratch clone on top of **676aa10**, regenerate newsletter pages with `bin/newsletter/build.py --site <clone> --date 2026-10-23`. The new BOOK_BASE flows in.
2. Swap `calendly.com/kenneth-lionel73/strategy-call` → `calendly.com/kenneth-lionel73/free-20-minute-call` in the hand-authored pages (root ×2, `insights/` ×3, and anything `/course` or `/tuesday-test` carries). Keep each link's existing UTM query string as is. While you're in `insights/`: the 5 Calendly links there had no UTMs (your 10-22 open item), so add `utm_source=site&utm_medium=cta&utm_campaign=insights-<slug>`.
3. Gate: `grep -r strategy-call` = 0 outside .git; every booking href returns 200; your usual 0-broken-links/CLS check. Then hand Kenneth the push command (main ff to the new commit). Don't push.
4. **ship-tuesday (10-27)** will regenerate newsletter pages from the fixed booking.py on its own. Make sure it can't re-push old hand-authored pages over the fix (i.e. the fix lands on main first).

## Outside your scope (Kenneth's, by hand; listed so nobody double-works it)
- Linktree `linktr.ee/AuctusSystemsandOps`: its "Calendly" tile is the dead link and its "Website" tile is the OLD site (`grow-smarter-3.emergent.host`). IG bio = the Linktree, not the site.
- The Calendly MCP token is still 401 (needs a new PAT).
- `areas/content/auctus/drafts/` LinkedIn Bottleneck 01-05 still carry the dead link (outside TORQUE's walls; their planned dates have passed anyway).

## Known / unknown
- Known: the new event exists and has availability. Unknown: whether it has the 3 qualifying questions from the 10-07 rollout (the public API doesn't show them). Kenneth checks in Calendly.
