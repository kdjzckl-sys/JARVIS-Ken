# Decision (PRISM, /decide-tier): alt-ego.org points straight at Render

**Date:** 2026-10-04 · **Asked by:** Kenneth ("if render is better then switch it to render, run it by the council")
**Tier:** /decide, not /board. A DNS change undoes in minutes, which is under the board's jurisdiction floor (CLAUDE.md §9). Seats' concerns are folded in below.

## The call
Point alt-ego.org + www.alt-ego.org **directly at the Render service** (Render custom domain + Cloudflare DNS). Take the domain off the Vercel project.

## Options
| | A. Vercel proxy -> Render | B. Render direct (CHOSEN) |
|---|---|---|
| Hops | browser -> Vercel -> Render -> app | browser -> Render -> app |
| Rate limiter / IP | sees Vercel's IP; needs TRUST_PROXY_HOPS=2, which widens the deferred XFF-spoof P2 | unchanged; TRUST_PROXY_HOPS=1 stays correct |
| Platforms in path | 2 (two failure points, two dashboards) | 1 |
| Auth changes | APP_BASE_URL + Google redirect + CORS | the same |
| Cost | $0 | $0 (custom domains included on Render Starter) |
| Undo | revert vercel.json | point DNS back at Vercel |

## Seat reads
- **Operator (maybach lens):** one platform, one place to look when it breaks. The friends beta is 1 day out; fewer moving parts wins.
- **Adversary (ultron lens):** A forces a proxy-hop change on the auth rate limiter, which is the one P2 already deferred. B leaves the audited config untouched. Only the auth origin changes: APP_BASE_URL, Google redirect URI, CORS allowlist. Keep the onrender.com redirect URI during cutover.
- **Capital:** $0 either way.
- **Bear:** B's risk = a DNS/cert gap during cutover (minutes). Mitigation: add the domain in Render first, flip DNS second, keep Vercel untouched until the cert is issued.

## Could not resolve
- Whether anything else lives on the Vercel project (preview links someone has). Vercel token 403s; not checkable from here.

**Kill condition:** Render custom-domain TLS fails to issue, or sign-in breaks on the domain, within 24h -> revert DNS to Vercel and ship option A.
**Kill check:** 2026-10-05
