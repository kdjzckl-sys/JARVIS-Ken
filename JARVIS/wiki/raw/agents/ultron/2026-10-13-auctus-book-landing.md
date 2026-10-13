---
agent: ultron
mode: audit
surface: auctus-site
date: 2026-10-13
scope: book.html (Auctus site worktree, branch feat/book-landing, commit 84eb5a4) + vercel.json headers; static page, inline Calendly embed, UTM pass-through
p0_count: 0
p1_count: 0
p2_count: 0
p3_count: 3
vision_topics: 0
top_finding: Calendly's widget.js forwards raw utm_content/utm_term from the page URL itself, so the page's allow-list is not the only path into the booking record (attribution noise; no exploit today)
---

# Auctus site /book: security audit — 2026-10-13

## Scope

In scope: `C:\Users\lionelke\Downloads\Auctus Website New-book\book.html` at commit 84eb5a4 (read from the git blob, LF line endings) and the `headers` block of `vercel.json` in the same worktree. I also read the live `https://assets.calendly.com/assets/external/widget.js` (11,933 bytes, fetched 2026-10-13) to see what the vendor script does with the host page. I checked `os/auctus/inbound/inbound.py` to see who consumes booking attribution.

Not in scope: the rest of the site, the Calendly account configuration, the portal subdomain. Nothing deployed, nothing pushed, no files outside this brief were edited (the ledger lines are proposed below, not written).

Bottom line: **the page can ship as it is.** There is no DOM XSS sink and no open redirect. The page collects no PII and puts no secrets in the bundle. The three findings are hardening, all P3.

## Threat model

1. **A link-crafter.** Anyone can post a `auctussystemsops.com/book?utm_...=<payload>` link (a competitor, a prankster, a bot fuzzing query strings). Their goal is script execution on the Auctus origin, redirecting a prospect to a lookalike Calendly, or polluting the attribution data Kenneth uses to decide where to post.
2. **A supply-chain compromise at Calendly.** `widget.js` is an unversioned, mutable URL. If it is ever compromised, the attacker runs code on `auctussystemsops.com`. This is the first third-party script on the origin: `index.html` links to Calendly but loads no external script.
3. **An agent editing the page later.** The site is edited by overnight agents. The realistic way an XSS appears here is a future edit that adds an `innerHTML` of a URL parameter. A CSP is the backstop for that.

## Verified clean (no finding)

- **DOM XSS through URL params: none.** Values come from `URLSearchParams.get`, must match `/^[A-Za-z0-9._-]{1,64}$/`, and are written only through `URL.searchParams.set` into `data-url` (via `setAttribute`) and `a.href`. There is no `innerHTML`, `document.write`, or `eval` anywhere in the page script. Even without the allow-list, `searchParams.set` percent-encodes the value, so it could not break out of the attribute or the URL.
- **Open redirect / href injection: none.** `retag()` parses only hardcoded `https://calendly.com/kenneth-lionel73/strategy-call...` bases. A visitor controls query values only, never the scheme, host, or path, and only for the five fixed `utm_*` keys. `javascript:` cannot reach an href.
- **Calendly prefill injection: none.** A crafted link cannot pre-fill `name`, `email`, or `a1..aN` into the booking form. The page sets only the five UTM keys, and `widget.js`'s `getUtmParamsFromHost()` forwards only `utm_campaign/source/medium/content/term` and `salesforce_uuid`.
- **Referrer / PII leakage: none new.** `Referrer-Policy: strict-origin-when-cross-origin`, so the Calendly iframe request carries only `https://auctussystemsops.com/`, never the path or query. The fallback links are `rel="noopener noreferrer"`, which also rules out reverse tabnabbing. The page itself collects nothing. Name, email, and answers are typed into the cross-origin Calendly iframe, which the page cannot read. The allow-list rejects `@`, so a mail tool that merges an email address into `utm_content` cannot put it on the path the page controls. See P3-1 for the path it does not control. Google Fonts already sees visitor IP and origin on every page of the site, so nothing changes here.
- **postMessage.** `widget.js` listens for `message` without checking the origin, but it acts only on `calendly.page_height`: it sets the widget's `style.height` and may call `scrollIntoView`. That is cosmetic and is vendor code. The page adds no listener of its own.
- **Headers.** nosniff, `X-Frame-Options: SAMEORIGIN`, HSTS (2y, includeSubDomains, preload), and Permissions-Policy (camera/mic/geo off) are all correct for this page. XFO protects the page from being framed and does not affect the outbound Calendly iframe.

## Findings

### P0 — fix before next deploy

None.

### P1 — fix this week

None.

### P2 — fix this month

None.

### P3 — backlog

#### [P3-1] The page's UTM allow-list is bypassed by Calendly's own script for utm_content / utm_term
- **Where:** `book.html:416-439` (the comment's guarantee), and in `widget.js`: `getUtmParamsFromHost(){ ... new URL(window.location.href).search ... ["utm_campaign","utm_source","utm_medium","utm_content","utm_term","salesforce_uuid"] }`, merged in `getQuery()` as `{embed_domain, embed_type} <- hostUtm <- params from data-url`.
- **What:** `widget.js` reads `utm_*` straight from `window.location` and adds them to the iframe URL. Params already present in `data-url` win the merge. `data-url` always carries `utm_source`, `utm_medium`, and `utm_campaign` (the hardcoded `site` defaults), so those three are safe. `utm_content`, `utm_term`, and `salesforce_uuid` are not in `data-url` by default, and when a visitor's value fails `OK` the page drops it while Calendly forwards the raw value anyway. The comment "nothing a visitor types into the URL reaches the embed URL unescaped" is false for those keys. Calendly escapes the value correctly, so there is no injection into the iframe; the value is simply never validated.
- **Why it matters:** today it adds noise to attribution only. A crafted link can store arbitrary text (up to URL-length limits) in the booking's tracking fields. `inbound.py` takes the asset id by hand (`--asset`), so no automated reader trusts those fields yet. **Raise this to P2 the day anything reads Calendly tracking fields automatically**, for example the Calendly MCP's `event_invitees` feeding an agent. At that point it becomes prompt-injection text that the code comment told the reader was sanitized. Name and answers are already free text in the same record, so the delta is small. The danger is the false guarantee.
- **Fix:** strip the keys from the address bar after reading them and before `widget.js` loads. Then only the allow-listed copy in `data-url` reaches Calendly. Insert after line 439, inside the IIFE:
  ```js
  /* Calendly's widget.js also reads utm_* and salesforce_uuid straight from
     window.location and forwards them, bypassing OK. Remove them from the
     address bar once read so only the allow-listed copy in data-url is sent. */
  var clean = new URL(window.location.href);
  KEYS.concat(['via', 'salesforce_uuid']).forEach(function (k) { clean.searchParams.delete(k); });
  if (clean.search !== window.location.search) {
    history.replaceState(history.state, '', clean.pathname + clean.search + clean.hash);
  }
  ```
  Verify: open `/book?utm_content=<b>x</b>&utm_term=ok`. In DevTools the iframe `src` should carry `utm_term=ok` and no `utm_content`.
- **Effort:** XS

#### [P3-2] No Content-Security-Policy on the first page that loads a third-party script
- **Where:** `vercel.json` `headers`, and the inline `<script>` at `book.html:415-460`.
- **What:** there is no CSP. Today there is no injection sink for a CSP to block, so this is a backstop, not a fix. It earns its place because the page is agent-edited (threat 3), and because `connect-src 'self'` limits where a compromised `widget.js` could `fetch` data to (threat 2, partially: CSP cannot stop an allow-listed script from defacing the page or navigating).
- **Fix:** move the inline IIFE into `/book.js` (`<script src="/book.js" defer></script>`) so the policy needs no hash. Then scope the header to `/book` first and leave site-wide rollout for later. The other pages have their own inline code that has not been audited against this policy.
  ```json
  {
    "source": "/book",
    "headers": [
      { "key": "Content-Security-Policy", "value": "default-src 'self'; script-src 'self' https://assets.calendly.com; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; img-src 'self' data:; frame-src https://calendly.com https://*.calendly.com; connect-src 'self'; object-src 'none'; base-uri 'none'; form-action 'none'; frame-ancestors 'self'; upgrade-insecure-requests" }
    ]
  }
  ```
  Notes on each origin:
  - Google Fonts needs `fonts.googleapis.com` (CSS) and `fonts.gstatic.com` (font files).
  - Calendly needs `assets.calendly.com` for the script and `calendly.com` for the iframe. `*.calendly.com` covers redirects inside the frame. `widget.js` loads nothing else.
  - `data:` is for the inline SVG favicon.
  - The JSON-LD block is a data block, not executed, and CSP does not affect it.
  - `'unsafe-inline'` in style-src covers the page's `<style>` block. That is an accepted tradeoff, since there is no HTML sink to abuse it.
  - Vercel production injects nothing. Preview deployments inject the `vercel.live` toolbar, which this policy blocks on previews only. Add `https://vercel.live` to script-src, frame-src, and connect-src if you want the toolbar on previews.
  - If you keep the script inline instead, the hash for commit 84eb5a4's bytes is `'sha256-68PoepYRBwllZtSKKkuCib+mODBPzBn01h8e5gUYd6Y='`. It breaks on any edit to the script, including the P3-1 fix, which is why the external file is recommended.
  - Test on a preview: `/book` should show zero CSP violations in the console, the calendar should render, and the fallback link should open.
- **Effort:** S

#### [P3-3] Calendly widget.js loaded without SRI — accept the risk, do not add SRI
- **Where:** `book.html:446-449`
- **What:** the script is an unversioned vendor URL that Calendly changes without notice. An `integrity` hash would fail closed on their next deploy. The page's fallback design means a failure degrades to the "Open the calendar" link rather than a broken page, but nobody watches for that, so the inline embed would quietly go dark and cost bookings. Self-hosting a pinned copy (about 12 KB) is the only way to pin it, and it trades vendor-compromise risk for missing Calendly's fixes to their postMessage protocol. That trade is not worth it for a marketing page.
- **Why it matters (bounded):** the apex origin holds no session, no secrets, and no form. The one real blast-radius link is the portal. The ledger already tracks (2026-10-02, open P2) that `portal.auctussystemsops.com` session/admin cookies lack the `__Host-` prefix. Any script on the apex, including a compromised `widget.js`, can set a `Domain=auctussystemsops.com` cookie that the portal will receive (cookie tossing). This page adds the first third-party script to the apex, so that existing P2 becomes slightly more reachable.
- **Fix:** accept the risk here. Close the coupling where it belongs: ship the portal `__Host-` cookie fix already on the ledger (`lib/auth.ts`), so nothing on the apex can plant cookies the portal trusts. Keep the lazy load as it is; it also limits exposure to visitors who reach the booking section.
- **Effort:** none here (portal fix: XS)

## Not checked

- **The rendered production deploy.** I audited the commit, not a Vercel URL. I did not verify that `/book` serves these exact bytes or headers, or that `cleanUrls` routes `/book` as expected.
- **Calendly account settings:** event-type questions, data retention, and who has access to the Calendly org. `hide_gdpr_banner=1` suppresses Calendly's cookie notice inside the iframe. With an NJ/NY B2B audience this is a compliance note, not a security finding.
- **`/article.css`** and the other site pages (unchanged on this branch).
- **GitHub Dependabot / code-scanning / secret-scanning** for the site repo. The site has no dependencies or build, and the run was scoped and headless.

## For Vision (knowledge-gap topics)

None emitted. The one conceptual thread (a third-party embed reads host-page state on its own, so your input validation only governs the path you control) surfaced at P3, below the threshold.

## Proposed security-ledger lines (not written — caller scoped this run to the brief only)

- 2026-10-13 | auctus-site (/book) | third-party embed bypasses page input allow-list (Calendly widget.js forwards raw utm_content/utm_term/salesforce_uuid from window.location) | open | P3; raise to P2 if Calendly tracking fields are ever ingested automatically; fix XS: history.replaceState strip before widget load
- 2026-10-13 | auctus-site (/book) | DOM XSS / open redirect via utm_* and via params | false-positive | allow-listed + written only via URL.searchParams into fixed calendly.com bases; no HTML sink; scheme/host/path not attacker-controlled
- 2026-10-13 | auctus-site (/book) | PII/referrer leakage to Calendly | false-positive | strict-origin-when-cross-origin sends origin only; fallback links noreferrer; page collects nothing, PII entered in cross-origin iframe

## Next pass

Curl the deployed `/book` once it is live: check the headers, confirm the CSP once added, and confirm the served bytes match the commit. When CSP rolls site-wide, audit the inline scripts on `index.html` and `insights/*`. The highest-leverage adjacent fix is the portal `__Host-` cookie prefix, which closes the only path from apex to portal.
