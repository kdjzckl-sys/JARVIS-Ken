# Unity Trendsetters — public site (Vercel)

Built 2026-10-07. Supersedes `../site/` (the officer-recruitment programme page on the
claude.ai artifact, whose deadline passed 27 Sep) as the club's public front door.

Live: **https://unity-trendsetters.vercel.app** — Vercel project `alt-ego/unity-trendsetters`
(CLI user `kdjzckl-sys`; `.vercel/` links this folder). The `mcp__vercel` connector 403s on this
team, so deploy with the CLI:

    cd areas/unity/web && vercel deploy --prod --yes

The CLI sometimes dies with `ECONNRESET` while polling; the build still lands. Check
`vercel ls unity-trendsetters` before retrying.

## Files

| File | What |
|---|---|
| `index.html` | The whole page. Hand-edit; no build step |
| `logo-reversed.svg` | Route 03 THE SET reversed lockup, fonts embedded (from `../nasdaq/_logo.svg.html`) |
| `favicon.png` | LinkedIn ink wordmark tile, 300px (from `club-events/assets/`) |
| `og.png` | LinkedIn cover 2256x382, the share image |
| `vercel.json` | cleanUrls + basic security headers |
| `journey/index.html` | The Nov 9 event page, served at `/journey`. Added 2026-10-14. Hand-edit |

## /journey (added 2026-10-14)

The Journey, Unity x Seton Hall, Mon Nov 9 2026, 10 to noon (date moved from Wed Nov 4 on 2026-10-19;
start time pending Nasdaq, 10 a.m. if they can move it, else 9 or 9:30). Every event line is copied from
`../sponsor-decks/journey-students.tpl.html` (Unity national's student sheet), which names Jeff Thomas of
Nasdaq verbatim, so this page names him too. Same tokens, type and nav as `index.html`.

- **Preview only.** Deployed 2026-10-14 with `vercel deploy --yes` (no `--prod`):
  `unity-trendsetters-qdpy7bmei-alt-ego.vercel.app/journey`. It sits behind Vercel's team SSO, so
  open it logged in. Production `/journey` still 404s until Kenneth runs `vercel deploy --prod --yes`.
- **RSVP is a placeholder.** No registration route exists on disk. Every `[data-rsvp]` link is a mailto
  to `kenneth.lionel@student.shu.edu` with an RSVP subject, plus a visible "Registration link coming"
  line. Swap the hrefs and delete the `.rsvp-note` lines when a form exists.
- **This conflicts with the line below on purpose.** The home page still leaves Nasdaq out and says the
  next gathering is "in planning". Before promoting `/journey` to production, decide both together:
  confirm Jeff Thomas in writing (gate G1 in `../journey-campaign/CAMPAIGN.md`), then update the home
  page's Events section to link here.
- Room is the Trading Room (10-30, to match the #13 flyer and the program sheet), and Jeff's title is Nasdaq's
  own: "Chief Revenue Officer and Global Head of Listings". The page in `journey/` isn't deployed by this edit.

## Deliberately NOT on the page

- **Nasdaq.** It is unconfirmed (`../nasdaq/README.md`). The page says "the next gathering is in
  planning". Name it only once it is confirmed in writing.
- **Board names other than the President.** Who filled the five seats is not recorded anywhere in
  JARVIS. The offices are described without names. Add the names when the board is seated.
- **Attendance or seat counts.** Same rule as `../site/README.md`: no number that isn't counted.
- **A corporate relationship between Unity Management Co. and the Trendsetters Foundation.** The
  page says "presented with" both, as the old page did, and nothing stronger.

## Open

- [ ] Add the LinkedIn company page link (nav/footer/contact) once the page exists.
- [ ] The contact is Kenneth's student email `kenneth.lionel@student.shu.edu`. Swap it for a club
      address if one gets created.
- [ ] Custom domain, if wanted: `vercel domains add <domain>` against this project.
