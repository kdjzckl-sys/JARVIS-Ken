# Per-episode reel attribution (`?via=`)

Built 2026-10-08 by PRISM from inbox/routed/2026-10-08-reel-tracked-link.md.

## The link

`https://www.alt-ego.org/?via=kenneth-ep<N>`, e.g. `?via=kenneth-ep6` for script 06.
Shape is `<source>-ep<N>`: source = 2-16 lowercase letters/digits, N = 1-999. Anything else is ignored.
The apex `alt-ego.org/?via=...` 301s to www and keeps the query (checked live 10-08), but share www.

## How it counts

- Landing page adds `via` to its `landing_view` event. Server drops `via` on every other event and on any value outside the pattern.
- Landing and app share one `anonId`, so the server joins the landing visit to `intake_start` / `intake_complete` without touching the app.
- First touch wins: a person is credited to the earliest `via` they landed with in the window. Steps count only after that touch.
- People, not events.

## Read it

```
ALTEGO_ADMIN_TOKEN=<Render ADMIN_TOKEN> node os/altego/attribution/via-readout.mjs --days 30
```

Add `--json` to also write `os/altego/attribution/via-snapshot.json` (`--json <path>` to put it elsewhere). That file is what forge's [GT] adapter (`bin/loops/mkt/gt-adapt.py`, contract `os/forge/routed/2026-10-08-via-readout-json-contract.md`) turns into lessons for ferrari/midas/pagani. It holds counts per tag only, the tag passes through `clean()`, the write is atomic, and a failed fetch never replaces it. Run it weekly or after each post so `read_at` advances: a post can only become a scored dud 14+ days after posting, with views > 0 in views.json. Each post needs its own tag (`/posted ... --via <tag>`); two posts sharing a tag score neither. Offline check: a local fixture server, 12/12 (2026-10-08).

Views come from Instagram insights by hand: put them in `os/altego/attribution/views.json` as `{"kenneth-ep6": 4210}` and the readout prints intake starts per 1,000 views.

Live check after deploy (uses a test tag, delete-safe):
```
ALTEGO_ADMIN_TOKEN=... node os/altego/attribution/via-e2e.mjs https://www.alt-ego.org test-ep999
```

## The catch: a reel can't carry a link

Instagram reel captions aren't clickable, and every script ends on "link in bio". One bio link can only carry one `via` at a time. Options, Kenneth's call:

1. **Swap the bio link each episode** (`kenneth-ep6` while ep 6 is newest). Cheap, but older episodes keep getting views and their clicks get credited to the newest one. Good enough for week-to-week reads, not for clean per-episode numbers.
2. **Story link sticker per episode.** Post the reel, then a Story with a link sticker to that episode's `via`. Clean attribution, one extra step per post, all by hand.
3. **Comment-keyword DM** ("comment EGO for the link"). Clean, but it needs an auto-DM tool, which is an automated outbound message. Not set up and not PRISM's to switch on.

Recommendation: 1 + 2 together. The bio link carries the newest episode; the Story sticker gives the clean per-episode read. Story sticker clicks also show in IG insights as a cross-check.

## Status

- Code: Alt.-Ego- branch `feat/via-attribution` @ bd0c12a (pushed). 7582d2f build + a4cad53 ultron fixes (source allowlist `kenneth|altdotego|test`, SQL re-check, LIMIT 200 + `truncated`, `intake_complete_signed_in`) + bd0c12a comment.
- Sources are an ALLOWLIST: `VIA_SOURCES` in server/routes/events.js AND the regex in index.html. Add a new source in both or its links count 0.
- Gate: ANVIL/ultron **SHIP** on a4cad53 (os/forge/audits/2026-10-08-altego-via-attribution.md addendum).
- Verified on the smoke Neon branch by reading the stored rows (integ/gtm build): e2e 1/1/1; evil-ep1, ESC, ep1000, uppercase and via-on-intake_start dropped; `"kenneth-ep6\n"` stored trimmed; /via 403 without a token. Forge tests MUST put anonId on each event (`events[].anonId`): a top-level anonId gets the event dropped silently, which makes a forge test pass for the wrong reason.
- Superseded for deploy by `integ/gtm-2026-10-08` (via + origin card + P2, merged; ANVIL gate os/altego/routed/2026-10-08-gtm-integration-gate.md). Kenneth, once that gate clears: (1) read-only prod check `select count(*) from public.events where name='landing_view' and props ? 'via';` (expect 0); (2) fast-forward `beta/friends-2026-10-05` to `integ/gtm-2026-10-08` (clean FF, server/ auto-deploys); (3) Render **Manual Deploy** for index.html, alt-ego-app.html and privacy.html.
- 2026-10-08 18:22 (PRISM re-check): ANVIL **web SHIP** at `integ/gtm-2026-10-08` @ 3225d8d (os/forge/audits/2026-10-08-altego-gtm-integration.md, "Re-gate: 3225d8d"). Tip carries `VIA_SOURCES` + the index.html regex. Deploy branch still at 4bc7c12, a clean 13-commit FF. Live www.alt-ego.org has NO via capture yet, so the live e2e (item 3) waits on Kenneth's FF + Manual Deploy. Native builds are a separate hold (deep-link P1) and don't affect the web link.
- Merge note: `feat/origin-card` (5ce805d) puts `landing_view` props through an exact-enum filter that keeps only `ref` and `c`. When it merges, `via` must be added there (regex check, not a Set) or it gets silently stripped.
