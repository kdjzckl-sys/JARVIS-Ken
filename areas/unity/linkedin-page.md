# Unity Trendsetters: LinkedIn company page kit

Status 2026-10-19: NOT created. The Chrome extension shows zero connected browsers, and the CDP
profile route was denied by the permission classifier. Kenneth's call (10-19): **this is the page for
every chapter, so Seton Hall stays off it.** The Seton Hall chapter gets mentioned in posts, not in
the page identity.

Create at linkedin.com/company/setup/new, then choose **Company**.

| Field | Value |
|---|---|
| Name | Unity Trendsetters |
| URL | linkedin.com/company/unity-trendsetters (fallback: unitytrendsetters) |
| Website | https://unity-trendsetters.vercel.app (currently the Seton Hall chapter site; swap when a network site exists) |
| Industry | Civic and Social Organizations |
| Size | 2-10 |
| Organization type | Nonprofit |
| Logo | `web/linkedin-logo-400.png` (route 03 lockup; see note) |
| Cover | `web/og.png` (2256x382) |
| Location | leave blank, since there is no network HQ. Unity national is Fayetteville, AR |
| Founded | 2026 |

**Tagline** (111 chars)

Students across the table from the people who built the careers they want. Access | Conversation | Opportunity.

**About**

Unity Trendsetters is the university chapter network of Unity. We pair students one-to-one with executives, founders and creatives across entertainment, culture and business. Not a panel. Not an audience. A real conversation about how a career actually gets built.

Every Unity Trendsetters programme runs the same way. Students apply and tell us what they are building toward. Each student is paired with a specific guest before the day. They sit down for forty-five minutes, one-to-one, in a private room. Every student leaves having named one tangible next step: a mentor, an introduction, a lead, a skill.

Our inaugural programme, The Journey, took students into Manhattan in September 2026 for a morning with executives from media, finance and venture.

Presented with Unity Management Co. and the Trendsetters Foundation.

**Logo note:** use route 03, not `club-events/assets/unity-linkedin-logo-ink-300.png`. That file is the
`unity.` wordmark, i.e. Unity national's mark and the near-copy of Unity Technologies' (BRAND.md
trademark exposure).

**Attestation:** the create form requires "I verify that I am an authorized representative of this
organization." For a network-level page that representation is arguably Unity national's (John
Gaiters) to make, not a chapter president's. Get John's OK before ticking it.

After it exists: add the link to `web/index.html` nav + footer and redeploy (open item in `web/README.md`).
