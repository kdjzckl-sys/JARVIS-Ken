# Switch plan: Framer homepage onto auctussystemsops.com (DRAFT, nothing done)

Every step marked **(Kenneth)** is his verb. TORQUE has published nothing, connected no domain and changed nothing on Vercel.

## What moves, what stays

| Moves to Framer | Stays on Vercel (repo `Auctus Website New`) |
|---|---|
| `/` (the homepage), now | `/newsletter/*`. ship-tuesday builds and pushes it every Tuesday, and headless runs are denied Framer, so it cannot move until a migration plan exists |
| Later and one at a time, each its own go: `/diagnostic`, `/course`, `/tuesday-test`, `/jarvis` | `/insights/*` |
| `/contact` and `/subscribe`, only after Ultron's Resend gate passes (ANVIL holds it, verdict to `os/forge/audits/2026-11-22-auctus-resend-forms.md`). The four form surfaces stay frozen until then | `/api/contact`, `/api/subscribe` (Resend), `/portal` redirects, `og-image.png`, `logo.*`, `principal.jpg` (the draft loads them from the live domain today) |

## Two ways to put Framer at `/`. Pick one before any DNS change.

- **A. Framer on the root domain, with rewrites for the rest.**
  - Framer serves `/`, and Framer rewrites (`RewriteNode`, external) send `/newsletter/*`, `/insights/*`, `/api/*`, `/portal*` and the other kept paths to the Vercel deployment URL.
  - Needs a paid Framer site plan (custom domain), and rewrites may be plan-gated. **Not verified: check framer.com/pricing first.**
  - Assets the draft loads from auctussystemsops.com (logo, photo, OG) would have to be uploaded into Framer first.
- **B. Vercel stays on the root domain, with one rewrite of `/` to the Framer site.**
  - Nothing else moves, and the newsletter pipeline is untouched.
  - Risks to check first: Framer's canonical tag and the "Made in Framer" badge on a free plan.
  - It's a one-line `vercel.json` change in the site repo (auctus owns it, forge ships it, per the 10-22 ruling).

TORQUE's lean is **B for the first switch**: rollback is one line, and it leaves the Tuesday pipeline alone. Move to A only once more pages have moved.

## Before the switch (checklist)

1. **(Kenneth)** Review the draft in Framer Preview against the 5 checks in `2026-11-22-framer-rating.md`.
2. **(Kenneth)** Decide whether JSON-LD carries the street address (923 Garden St, live today). TORQUE then adds it as page-specific custom code, on his go.
3. Ultron's one-time review of the Framer connector's tool list (`inbox/routed/2026-11-21-framer-ultron-review.md`) has landed.
4. Remove `noIndex` from the Framer home page. **(Kenneth's go; it's a publish-adjacent change.)**
5. Upload the logo, photo and OG image into Framer, so the page doesn't depend on Vercel assets after option A.
6. Analytics: the live site uses Vercel analytics. Decide whether Framer's own analytics or a GA4 id replaces it, so the 10-16 learning layer keeps counting visits.
7. Bottleneck CMS: each Tuesday's issue needs a row in Framer by hand, because headless runs cannot touch Framer. Or drop the band to "latest issue" and link the hub.
8. **(Kenneth)** Lower the DNS TTL to 300 s a day ahead (Cloudflare).

## Switch (Kenneth)

- **A:** publish the Framer site and connect the domain in Framer, then point the DNS records Framer lists in Cloudflare.
- **B:** publish the Framer site to its framer.website URL, then merge the `vercel.json` rewrite of `/`.

## Rollback (under 5 minutes)

- **A:** point Cloudflare DNS back to Vercel. The Vercel deployment is never removed.
- **B:** revert the one `vercel.json` commit, and Vercel serves the old `/` on the next deploy.
- Keep the last good Vercel deployment pinned (Vercel "Promote") for the first week.

## After

- Check the live `/` with curl: title, OG tags, the Calendly link, 0 references to `strategy-call`.
- Re-grade against the rubric with the published page: console errors, real overflow at 390, CLS.
