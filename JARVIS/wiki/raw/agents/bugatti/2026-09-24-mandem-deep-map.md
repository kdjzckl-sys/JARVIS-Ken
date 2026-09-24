---
agent: bugatti
query: Map MANDEM (@mandemapp) — store listings, download/DAU estimates, pricing vs the "10,000+ men" claim, the anonymous Vault's public footprint, funding record, fresh Instagram count; neutral findings + Alt. Ego implications.
date: 2026-09-24
mode: default
scope: single company (MANDEM / "Mandem, Inc.", mandem.app) plus the listed men's-brotherhood App Store comparables used as a benchmark
top_finding: MANDEM has no public app on either store. Both store links on its own site go to placeholder URLs that return 404, no listing turns up by name or bundle ID in US/GB/CA, and the privacy policy still has the unfilled template text "[Your Physical Address] [City, State ZIP Code]". The "10,000+ men" figure is a landing-page number with no product behind it, so it can't count as evidence that App Store search works as a channel.
---

VERIFY: (1) MANDEM has no live public listing on the App Store or Google Play (not TestFlight-only, not under another name). (2) The homepage claims have been served unchanged since 2026-02-10, about 24 days after the domain was registered on 2026-01-17. (3) No Form D or other SEC filing exists for any "Mandem" entity.

# MANDEM: deep map (store, scale, pricing, Vault, funding)

## Restate

Ferrari's 08-03 decode left one question open, and maybach's 08-16 watchlist sharpened it: are MANDEM's homepage claims ("10,000+ men building daily", "500K+ check-ins") real? If they are, a men's accountability app got to 10K users with no content operation, and App Store search becomes a proven acquisition channel in this lane. If they aren't, the old read holds. In scope: the App Store and Play listings, any third-party download or DAU estimate, pricing and whether 10,000 means free or paid users, the anonymous Vault's public footprint, the funding record, and a fresh Instagram count. Mode: **default** (findings first, then Alt. Ego implications in their own section). Following lesson les-00001, I also tried to check MANDEM's claims against its own history on Wayback. That check could not be run, because Wayback has **zero** captures of the site (details below).

## Findings (sorted by bucket)

### Competitive threats

1. **MANDEM is not a live app on either public store. It is a landing page.** Both download links on mandem.app are placeholders. `https://apps.apple.com/app/mandem` has no numeric app ID and returns **HTTP 404**. `https://play.google.com/store/apps/details?id=com.mandem` returns **HTTP 404**. The iTunes Search API finds no MANDEM app for "mandem" in the **US, GB and CA** storefronts, or for "mandem brotherhood", "mandem accountability", "Mandem Inc", "digital brotherhood" or "brotherhood check in". Bundle-ID lookups for `com.mandem`, `com.mandem.app`, `app.mandem`, `com.mandemapp` and `com.mandem.ios` all return `resultCount: 0`. The Play IDs `com.mandem.app`, `app.mandem` and `com.mandemapp` all return 404. A Play keyword search for "mandem accountability" does not return MANDEM. A `site:apps.apple.com` web search does not either. **Confirmed** (two stores, three instruments, more than 10 queries). *What this cannot rule out:* a TestFlight or private beta, an ad-hoc build, or a listing in a storefront I didn't check. Nothing on the site links to TestFlight. [1][2][3][4][5]
2. **There is no operator behind the site that I can verify: no working email, no social accounts, no address.** mandem.app has **no MX records**, so the mailboxes it advertises (hello@, support@, press@, partnerships@, privacy@, dpo@) cannot receive mail. The privacy policy's mailing address is the literal unfilled template: **"Mandem, Inc. Attn: Privacy Team [Your Physical Address] [City, State ZIP Code]"**. The footer's "About" and "Press" links are just mailto: links to those dead mailboxes. On X, the fxtwitter API returns **"User not found"** for @mandemapp. I checked that the instrument works on @MandemRP (212 followers) and @orderofman (11,931). **Confirmed** for the missing MX records and the template placeholder (both read directly). The X result comes from one instrument, but that instrument was validated against two controls. [6][7][8]
3. **Threat level: none.** (inference) An unshipped landing page with no operator, email or store presence can't compress Alt. Ego's timing or take its wedge. It only matters as a reference point. It fits the proov pattern from 08-12: a men's accountability concept with polished copy and nothing shipped behind it. Two such cases in six weeks suggests "accountability app for men" is an easy idea to mock up and hard to actually ship.

### Fundraising data points

1. **No funding record exists.** EDGAR full-text search finds **0 hits** for "mandem" in Form D filings and **0 hits** for "Mandem, Inc" in any form type. EDGAR's company browse lists no Mandem entity. Crunchbase's "mandem" profile belongs to a different company, a cybersecurity and IT consultancy in East Brunswick, NJ. "Mandem IT" is a digital-marketing agency. Neither is this company. No press, no Product Hunt page, no LinkedIn company page came up. "Mandem, Inc." appears only in the site footer, and the privacy policy's unfilled address makes me treat even that as template text **(unverified entity)**. **Confirmed absence** on EDGAR. The absence elsewhere is from searches, not proof. [9][10][11]
2. **Domain and deploy timeline.** From the registry RDAP: registered **2026-01-17** at Namecheap, last changed 2026-01-22, expires 2028-01-17. The first TLS certificate is dated **2026-01-19** (crt.sh). After that there are only automated renewals roughly every 60 days, most recently 2026-09-07 and 09-12. Hosting is Firebase: A record 199.36.158.100 and TXT `hosting-site=mandemapp`. Every file on the site (index, privacy, terms, support, favicon) returns the same `Last-Modified: Tue, 10 Feb 2026 03:21:33 GMT`. That is one deploy about **24 days after registration**, with nothing redeployed in 7.5 months. **Confirmed** for the registration and certificate dates. The deploy date comes from response headers, which I'm treating as reliable because all five files agree exactly. [6][12][13]

### Product / positioning insights

1. **The company's own pages contradict each other on scale and on pricing.**
   - **Scale.** The homepage lists six circles with **2,847 / 4,521 / 6,293 / 1,634 / 1,892 / 987 members**, which adds up to **18,174**. The Help Center says circles are **"small accountability groups (up to 12 members)."** These can't both be true.
   - **Pricing.** The Help Center says Mandem is "free to download and use… **We may introduce optional premium features in the future**." The Terms (§9.1) say Mandem "**offers both free and premium subscription tiers**" billed through Apple and Google. Neither page gives a price. The homepage says "Free to start. No excuses."
   - **Journal privacy.** The Help Center says the journal is "stored locally on your device." The privacy policy lists journal entries under data collected and sends it to AWS, Google Cloud, Firebase and Mixpanel.
   - **Ratings.** The homepage shows "**4.9★ App Store rating**". There is no App Store listing for that rating to come from.
   - **Answer to Q3:** the 10,000 is **neither free registrations nor paid members**. No product exists where anyone could register. **Confirmed** (all read directly from the four pages). [1][14][15]
2. **The traction numbers are frozen copy, and the timeline makes them arithmetically implausible.** The member counts, "10,000+" and "500K+" are identical in Ferrari's 08-03 capture and today's fetch, and the files haven't been redeployed since 02-10. (inference) Suppose the app went live when the domain did. Then 500K check-ins by 02-10 means at least **~20,800 check-ins a day** over 24 days from a claimed 10K users, when the product allows **one check-in per day**. A "47-day average streak" is also impossible 24 days after launch. Both numbers only work if the app existed somewhere else before the domain, and I found no trace of that. [1][12][16]
3. **Q4, the Vault: it has no public trace. That is an absence, not a design choice I can observe.** The copy says: "Post completely anonymous—no profile, no username." The privacy policy's §4 describes identity stripping, generalized timestamps, IP addresses not stored, and separate storage, with MANDEM able to "identify anonymous post authors internally for safety and moderation." I found no public Vault post, profile, username or shareable artifact. But with no shipped app, nothing *could* exist, so this tells us nothing about whether men want to stay unseen. **Correction to 08-03:** Ferrari's "MANDEM's anonymity is the deepest structural signal in the brief" read the Vault as a product decision *revealed by users*. It is a *design claim on an unshipped page*. It shows what one founder guessed the buyer wants, not what the buyer chose. Only Finch's 75%-women exposure-avoidance data still supports the "incumbents optimise for not being seen" claim. [1][14]
4. **Q1/Q2 benchmark: men's brotherhood and accountability apps that actually shipped have tiny rating counts.** US App Store, looked up today: Samson Community **48** ratings (4.77, since 2025-08); Heroic Brotherhood **30** (4.73, since 2024-06, v2.5.0); GRIT: Accountability Partners **4** (since 2025-12, v1.7.9 updated 09-21); The Forge Brotherhood **3**; **The Brotherhood: Men's Support** (Parity Ventures LLC, anonymous "Wall" plus DMs, the closest real match to MANDEM's concept) **1** rating after 33 builds since 2026-04-16; Axis Brotherhood **0**. GMHGM had **5** (Ferrari 08-03). **No shipped app in this lane has more than 48 US ratings.** A third-party download or DAU estimate for MANDEM **doesn't exist and can't**: Sensor Tower and Appfigures model from a store listing, and MANDEM has none. **Confirmed** (iTunes lookup API, read directly). [2][17]
5. **Q5, Instagram, re-checked today: 0 followers, 1 following, 0 posts, empty display name, empty bio.** I read it two ways, WebFetch and the raw `og:description` served to two user agents: "0 Followers, 1 Following, 0 Posts". That matches 08-03 exactly, so nothing has moved in 52 days. **Confirmed.** Name collisions to watch for: @mandemmeetup (a UK meetup org), the MANDEM YouTube channel UCvoEGa5… ("Independent media platform", 1.81K subscribers), @MandemRP (a GTA roleplay server), mandemworldwide.com (apparel), Mandem OS. **None of these is MANDEM the app.** [7][8][18]

## Structured data

```json
{
  "rounds": [],
  "investor_moves": [],
  "ranks": [
    {"app": "MANDEM", "store": "App Store US/GB/CA", "category": "n/a", "rank": null, "date": "2026-09-24", "note": "no listing exists; linked URL apps.apple.com/app/mandem = 404"},
    {"app": "MANDEM", "store": "Google Play", "category": "n/a", "rank": null, "date": "2026-09-24", "note": "com.mandem = 404; 3 alt package ids = 404"}
  ],
  "store_listing_audit": {
    "subject": "MANDEM",
    "ios_listing": false,
    "android_listing": false,
    "ratings_count": null,
    "ratings_velocity": null,
    "release_history": null,
    "publisher_entity": null,
    "homepage_claims": {"men": "10,000+", "check_ins": "500K+", "avg_streak_days": 47, "app_store_rating": "4.9", "circle_member_sum": 18174, "help_center_circle_cap": 12},
    "domain_registered": "2026-01-17",
    "first_tls_cert": "2026-01-19",
    "last_deploy_header": "2026-02-10T03:21:33Z",
    "wayback_captures": 0,
    "mx_records": false,
    "privacy_policy_address": "[Your Physical Address] [City, State ZIP Code]",
    "instagram": {"handle": "@mandemapp", "followers": 0, "following": 1, "posts": 0, "checked": "2026-09-24"},
    "x": {"handle": "@mandemapp", "status": "user not found (fxtwitter)", "checked": "2026-09-24"},
    "pricing": "none published; Help Center says free w/ possible future premium; Terms say free + premium tiers exist"
  },
  "lane_benchmark_us_ratings": [
    {"app": "Samson Community", "seller": "Samson House", "ratings": 48, "avg": 4.77, "released": "2025-08-08"},
    {"app": "Heroic Brotherhood", "seller": "Catholic Men's Leadership Alliance, Inc.", "ratings": 30, "avg": 4.73, "released": "2024-06-18"},
    {"app": "GRIT: Accountability Partners", "seller": "Magpie Technology Limited", "ratings": 4, "avg": 5.0, "released": "2025-12-10"},
    {"app": "The Forge Brotherhood", "seller": "Ruach Technologies", "ratings": 3, "avg": 5.0, "released": "2025-08-19"},
    {"app": "The Brotherhood: Men's Support", "seller": "Parity Ventures LLC", "ratings": 1, "avg": 5.0, "released": "2026-04-16", "version": "1.0.33"},
    {"app": "Axis Brotherhood", "seller": "Carevan, LLC", "ratings": 0, "avg": null, "released": "2025-08-28"}
  ],
  "category_size": {
    "total_active_companies": null,
    "new_entrants_in_period": null,
    "category_revenue_usd": null,
    "growth_yoy_pct": null,
    "note": "max US ratings among 7 shipped men's-brotherhood apps checked = 48"
  }
}
```

## Implications for Alt. Ego

- **Threat:** Take MANDEM off the active threat watchlist and keep it as a reference entry only. Re-check it only if a real store listing appears (the Play 404 on `com.mandem` is a cheap tripwire). The real, shipped comparable to watch instead is **The Brotherhood: Men's Support** (Parity Ventures), which has an anonymous wall, DMs and 33 builds in 5 months. Its 1 rating says it isn't a threat either.
- **Distribution (the question this run was for):** the "if 10,000 is real" branch is **closed, but not by landing on the other branch**. MANDEM isn't evidence that App Store search works, and it isn't evidence that it fails, because it never entered the store. What the store *does* show is that every shipped men's-brotherhood app has 48 or fewer US ratings (inference: roughly 5K installs or fewer at typical 1–2% rating rates, so treat that as an order of magnitude only). Organic App Store discovery is **unproven and running low** in this lane. The earlier read stands: the only entities past 10K (Iron Council, Adonis Gang) recruited through long-form, face-led channels. Short-form is still the one untested path. It shouldn't be treated as optional.
- **Fundraising:** no signal. MANDEM has no round, no entity on file and no investor. Don't cite it as a comp in any deck.
- **Product:** worth borrowing: the copy register ("Yo bro, you good?", "Champions review film", "Not for: people looking for participation trophies") and the one-tap check-in nudge on a friend's broken streak. Reject: vanity social proof. MANDEM shows how cheap an unbacked "10,000+" is to put on a page. Alt. Ego's public numbers should be ones Kenneth can back with a listing, a rating count or a Form D. **Revise the 08-03 anonymity finding in the wiki on ingest.** It rested partly on MANDEM's Vault, which is a founder's guess, not observed user behaviour.

## Where I'm uncertain

- **TestFlight or private beta.** A closed beta with real users would never show up in store search. Nothing links to one, and no MX records means no beta invites could have gone out from this domain. Some other channel (another domain, SMS, a Discord) can't be excluded.
- **A listing under a different name or storefront.** I searched US, GB and CA by name, phrase and five bundle IDs. A differently branded listing in another storefront is possible but unlikely, given the site links a bare placeholder.
- **Deploy date.** 2026-02-10 comes from Firebase's `Last-Modified` header, not from a snapshot. With zero Wayback captures, the site's history before 08-03 can't be checked (so les-00001's check was blocked, not skipped).
- **"Mandem, Inc."** Not checked against Delaware or other state registries (none reachable for free here). The template address suggests the footer entity is placeholder text too, but that is inference.
- **X.** "User not found" comes from one instrument (fxtwitter), validated against two real accounts. x.com itself returns 402.

## Next pass

- Add a quarterly tripwire: iTunes lookup plus Play HEAD for `com.mandem`. Close MANDEM on the watchlist unless it fires.
- Replace MANDEM on the watchlist with a short decode of **The Brotherhood: Men's Support** (Parity Ventures LLC): release notes across its 33 builds, how the anonymous Wall actually works, and whether Parity Ventures has other apps. New schema keys this run: `store_listing_audit` and `lane_benchmark_us_ratings`. Keep both, since lane benchmarks will come up again.

## Sources

Accessed 2026-09-24. Tiers: **primary** (the company's own surfaces, registries, store APIs), **trade**, **scraped**.

1. **mandem.app homepage** (WebFetch plus raw HTML). https://www.mandem.app/ — claims, circle counts, 4.9★, Vault copy, placeholder store links, footer entity. Tier: primary.
2. **iTunes Search and Lookup API** (US/GB/CA, name and bundle-ID queries, comparable lookups). https://itunes.apple.com/search · https://itunes.apple.com/lookup — no MANDEM listing; lane benchmark. Tier: primary.
3. **apps.apple.com/app/mandem**. https://apps.apple.com/app/mandem — HTTP 404. Tier: primary.
4. **Google Play, com.mandem plus 3 alternate IDs and keyword search**. https://play.google.com/store/apps/details?id=com.mandem — HTTP 404; the search didn't return MANDEM. Tier: primary.
5. **WebSearch `site:apps.apple.com` and brand queries.** — no MANDEM listing; surfaced The Brotherhood: Men's Support. Tier: scraped.
6. **Google Public DNS (MX/A/TXT) for mandem.app.** https://dns.google/resolve?name=mandem.app — no MX; Firebase hosting-site=mandemapp. Tier: primary.
7. **Instagram @mandemapp** (WebFetch plus raw og: meta, 2 UAs). https://www.instagram.com/mandemapp/ — 0 / 1 / 0. Tier: primary.
8. **fxtwitter API** for @mandemapp, @MandemRP, @orderofman. https://api.fxtwitter.com/mandemapp — user not found; controls resolve. Tier: scraped.
9. **SEC EDGAR full-text search** ("mandem", forms=D; "Mandem, Inc", all forms). https://efts.sec.gov/LATEST/search-index — 0 hits. Tier: primary.
10. **SEC EDGAR company browse** "mandem". https://www.sec.gov/cgi-bin/browse-edgar?company=mandem — no entity. Tier: primary.
11. **Crunchbase search results** (mandem = NJ cybersecurity; Mandem IT = agency). https://www.crunchbase.com/organization/mandem — name collisions, not this company. Tier: scraped.
12. **Google Registry RDAP.** https://pubapi.registry.google/rdap/domain/mandem.app — registered 2026-01-17, Namecheap. Tier: primary.
13. **crt.sh certificate transparency.** https://crt.sh/?q=mandem.app — first cert 2026-01-19. Tier: primary.
14. **mandem.app/privacy.html** (Last Updated 2026-01-04). https://www.mandem.app/privacy.html — template address, Vault §4, processors, journal collected. Tier: primary.
15. **mandem.app/terms.html and /support.html.** https://www.mandem.app/terms.html · https://www.mandem.app/support.html — premium-tier contradiction, 12-member circle cap, "journal stored locally". Tier: primary.
16. **Ferrari 08-03 men's-brotherhood decode** (internal). JARVIS/wiki/raw/agents/ferrari/2026-08-03-mens-brotherhood-lane-decode.md — prior capture of the same claims and IG 0/1. Tier: primary (fleet capture).
17. **The Brotherhood: Men's Support listing.** https://apps.apple.com/us/app/the-brotherhood-mens-support/id6760933439 — closest shipped comparable. Tier: primary.
18. **Wayback CDX** for mandem.app and www.mandem.app. http://web.archive.org/cdx/search/cdx?url=mandem.app* — 0 captures. Tier: primary.

### Triangulation notes

- **"No public store listing"**: triangulated across [2][3][4][5]. The Apple API (name plus bundle ID, 3 storefronts), direct URL 404s on both stores, a Play keyword search and a web `site:` search all agree. There were no disagreeing sources.
- **"Claims are unbacked copy"**: triangulated across [1][14][15][6]. The homepage's 18,174 conflicts with the Help Center's 12-member cap. "4.9★" has no listing to come from. The privacy address is a template. There is no MX. Four independent internal contradictions or absences, no counter-evidence.
- **"Instagram 0/1/0"**: [7] with two read methods, plus [16] from 52 days earlier. They converge exactly.
- **"No funding"**: [9][10] confirm the EDGAR absence; [11] is name collisions only. Absence is confirmed on EDGAR and inferred everywhere else.
- **Rejected:** Crunchbase "Mandem" (NJ cybersecurity), Mandem IT, the MANDEM YouTube channel (1.81K, "independent media"), @MandemRP, @mandemmeetup (4,797, UK). All are name collisions, and none is attributed to MANDEM the app.
