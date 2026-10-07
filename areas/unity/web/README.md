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
