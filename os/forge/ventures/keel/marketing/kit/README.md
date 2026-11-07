# Keel marketing kit (built 2026-11-06, for a start on 2026-11-07)

Open `index.html` first: it puts every page (at 390 and 1280), every social template, all 14 days of drafts, the held launch drafts, the outreach and the render-check numbers on one review page. It is self-contained and makes no requests.

Built from `../STRATEGY.md` and `../../brand/` (tokens.css, the drawn logo files, BRAND.md). `brand/`, `v1/`, `founder-test/` and the registry were read and not edited. Nothing was posted, sent, DM'd, scheduled or submitted. No account was signed into and no connector was used.

## What's here

| Path | What it is |
|---|---|
| `landing.html` | Beta page, phone-first. Positioning line, the three pillars, the Google check, a nudge example, where Keel is today, the "Ask about the beta" form (no beta to join yet, no dates). **Don't share it until `/api/waitlist` exists and is hosted with it** (REVIEW M7). The founding-seats section is in the file with `hidden` (see Hosting). |
| `manifesto.html` | STRATEGY §2.2, word for word, set as a page to share. Sources at the foot. |
| `principles.html` | "What Keel will not do" (STRATEGY D8): claims-table rows only, each with where it's true, then what Keel doesn't do yet and what it won't say about itself. |
| `one-pager.html` / `one-pager.pdf` | The leave-behind for founder calls, US Letter, prints to 1 page. **Hand it over after the call's log row is written, never before**: it names the read-only angle, which would tilt the test (STRATEGY §8, instrument contamination). The contact line is a `[[fill]]`. |
| `social/` | SVG templates in the dark theme: `og-1200x630`, `x-header-1500x500`, `linkedin-banner-1584x396`, `post-1080x1080`, `carousel-1..5` (cover, 3 inner, end), `weekly-receipt-1080x1350` (Keel's own Friday log card, counts only; each count is a fill box to replace with the real number). |
| `content/calendar.md` | 14 days, 11-07 to 11-20: date, channel, goal, gate, draft, slop score, sources. Raw text in `content/drafts/`. |
| `content/show-hn.md`, `content/product-hunt.md` | **Not before the beta is live.** The strategy also keeps launch sites off until Google verification + CASA lift the 100-tester cap. |
| `outreach/` | The founder-test ask, warm rungs first: the first-degree message and the intro ask. Then strangers in two steps: the connection-request note (3 a month, under 200 characters, best-fit pool rows only) and the message after acceptance (version A, and version B, which is never a note). Plus the short email, the community post, the no-EA screen reply, the one follow-up, the after-call thank-you and the in-person line. All under 80 words. Kenneth sends every one. |
| `src/`, `tools/build.py`, `tools/check.py` | Sources and the build and check scripts. Standard library plus the Python Playwright already on the box. No install. |
| `checks/results.json`, `checks/drafts.json` | Raw numbers from the last check and the last scoring run. |

## Rules the kit holds to

- **Claims.** Product claims come only from BRAND.md's "What the brand claims" table: rows 1, 2, 4, 5. Row 3 (the fill-in gate) is out until the hand-off path has its own test (STRATEGY §2.4). The Permissions panel, weekly receipt and open loops by role are not named anywhere. Costs are stated as costs: nothing shows up in Gmail on its own, and a long draft becomes a Copy button (ANGLE §0, §2).
- **Words.** Public copy says "an inbox tool for founders with no assistant", never "chief of staff" (STRATEGY §9.1). No "the only", "the first", "safer than", rival named in Keel's voice, urgency, or hype word.
- **Two voices.** Keel's words are in the sans. Kenneth's drafts and the example draft are in the serif, because they go out under a person's name (BRAND §3 rule 9).
- **Logo.** The drawn files are inlined with their geometry and fills unchanged (only the XML comment and `<title>` are dropped). The wordmark is never typed. In the social templates the mark sits on a waterline that runs edge to edge, as on the app icon.
- **Tokens only, no web font, no external request.** `tokens.css` is inlined into every page, the favicon is a data URI, and the SVGs use the dark-theme hex values read from tokens.css.

## Slop scores

Every draft was scored with `py -3 -I bin/slop/score.py <file> --json --no-limits`. **All 26 drafts score 0.0 clean** (13 calendar posts, 2 launch bodies, 11 outreach texts), re-scored 2026-11-07 after the REVIEW fixes. Eleven first passes scored heavy (74.6 to 100) on sentence- or paragraph-length variance alone. They were rewritten and re-scored. Page copy, extracted and scored the same way: landing 0.0 (32.8 watch on first pass for "For example" and "lands", both rewritten), manifesto 0.0, principles 0.0, one-pager 0.0. Short drafts have their rate floored at 150 words. A clean score is not a human pass: read each one aloud.

## Render checks (2026-11-07 00:33, Chromium 151.0.7922.34 via Python Playwright, headless; re-run after the REVIEW fixes)

Run under the shared lock: `mkdir "$LOCALAPPDATA/jarvis/heavy.lock"` (retry every 30 s), then `py -3 -I os/forge/bench/preflight.py --json` (GO, 2,323 MB free on the 00:33 run), then `tools/check.py`, then `rmdir` straight after. The render-queue PAUSE file was not touched.

The 5 pages (landing, manifesto, principles, one-pager, index) were each rendered at 390x844 and 1280x900, in dark and light: 20 renders.

| Check | Result |
|---|---|
| Horizontal overflow | 0 px on all 20 |
| Clipped or off-screen text | 0 |
| Text touching the mark | 0 |
| Targets under 48 px | 0 (smallest target 48 px) |
| Lowest text contrast, measured as rendered | 4.98:1 (AA is 4.5). Contrast fails: 0 |
| Console errors | 0 |
| Network requests | 0 |
| One-pager printed to US Letter | 1 page |
| SVG text outside the canvas | 0 of 10 files. Smallest edge margin: 54 px |
| SVG text touching the mark or waterline | 0 |
| SVG lowest text contrast | 7.09:1 |

Two defects the first render found and the build fixed: the waterline spacing unit was scoped to one row, so text under the line ran into the bulb at 390 px on the landing page and the manifesto. The checker didn't catch this at first. It now tests text against the mark, and that test is the "text touching the mark" row. The other defect was two index links at 41 px wide.

## Hosting (stark's job, at hosting time)

- **`/api/waitlist` does not exist yet.** The landing form posts `name`, `email`, `role`, `handled_by` (`no_one` / `ea_or_va` / `team`) and `build_log` (`yes` or absent). The endpoint stores the request for Kenneth to read, shares it with no one, and sends nothing. The page promises both. `handled_by` is the no-EA screen.
- Keep `#seats` hidden (`hidden data-gate=...`) until the founder test passes and the hosted build is live (STRATEGY §5.2).
- Rasterize `social/og-1200x630.svg` to `og-1200x630.png`, which the pages' `og:image` already names.
- Also noted in STRATEGY.md's 2026-11-07 addendum.

## Rebuild

```
py -3 -I os/forge/ventures/keel/marketing/kit/tools/build.py           # pages, SVGs, drafts, scores, index
py -3 -I os/forge/ventures/keel/marketing/kit/tools/build.py --index   # index only, after a check run
```

Edit copy in `src/`, never in the built files.
