---
agent: vision
query: Safe post-auth redirect validation — why new URL(userInput, origin) is not an origin constraint, and the correct single-leading-slash allowlist (+ Supabase redirect-URL wildcard blast radius)
date: 2026-07-14
mode: concept
domain: secure-coding
top_finding: new URL(next, origin) resolves off-origin silently — absolute and protocol-relative inputs discard/override the base host; the fix is a single-leading-slash relative-path allowlist AND a wildcard-free Supabase redirect list, which are two independent layers.
applies_to: [auctus, alt-ego, jarvis, general]
connects_to: [supabase-auth-model, 2026-05-26-vision-jwt-vs-sessions-supabase-nextjs, 2026-05-25-vision-supabase-row-level-security, 2026-06-29-altego-rls-prep]
---

# Safe Post-Auth Redirect Validation (Open Redirect on `/auth/callback?next=`)

## Mode
concept — this is a defensive technique Kenneth just hit for real on wow-cockpit (Ultron P2, 2026-07-08). Shaped for retention: the failing mental model, the correct predicate, the edge cases that break naive fixes, and the two-layer split (app code vs Supabase config) he has to hold in his head every time he wires an auth callback.

## Answer
`new URL(next, origin)` is **not** an origin constraint. The base URL (`origin`) is only consulted when `next` is a *relative reference*; if `next` is an absolute URL (`https://evil.com`) the base is discarded entirely, and if it's protocol-relative (`//evil.com`) the base contributes only the scheme while `evil.com` becomes the host [1]. So constructing the URL and then redirecting to it happily sends the user off-domain — the constructor never enforced "stay on my site." The correct fix is an **allowlist**, and for a `next=` that is supposed to carry an internal destination, the tightest allowlist is: accept only a string that begins with exactly one `/` and whose second character is neither `/` nor `\`. Separately and independently, confirm the **Supabase Auth Redirect-URL list contains no wildcard** — that list governs where the auth artifact itself (magic-link/OTP/OAuth code) may be delivered, and a `*`/`**` there widens the blast radius from the Supabase side regardless of what the app code does [2].

## How it works

**The WHATWG URL resolution rule (the trap).** `new URL(input, base)` runs the URL Standard's basic parser with `base` as the base URL. Whether `base` is used at all depends on what `input` parses as [1]:
- **Absolute URL** (`https://evil.com/x`): has its own scheme → base ignored. `new URL("http://evil.com", "https://wow-cockpit.vercel.app")` → `http://evil.com/`.
- **Protocol-relative / scheme-relative** (`//evil.com`): base supplies only the *scheme*; the host is taken from the input → `new URL("//evil.com", "https://wow-cockpit.vercel.app")` → `https://evil.com/`.
- **Path-absolute relative** (`/dashboard`): base supplies scheme+host, path resets from root → `https://wow-cockpit.vercel.app/dashboard`. **This is the only shape you actually want.**

So `new URL(next, origin)` returns an off-origin URL for the first two cases without throwing. The bug is not the constructor — it's treating "it parsed against my origin" as "it stayed on my origin." It didn't.

**Why the naive regex is still wrong.** The obvious guard `/^\/(?!\/)/` (starts with `/`, not followed by another `/`) blocks `//evil.com` but **passes `/\evil.com`**. Browsers normalize backslash to forward slash in the authority position, so `/\evil.com` is parsed as `//evil.com` → off-origin. The regex only excludes the forward slash it literally names. That's why the correct predicate is the regex **plus** an explicit backslash guard [3]:
```
const ok = /^\/(?!\/)/.test(next) && !next.startsWith('/\\');
// accept only single-leading-slash, second char neither '/' nor '\'
```
Equivalent tighter form: `/^\/[^/\\]/.test(next)` (first char `/`, second char is neither slash nor backslash), with `next === '/'` allowed as the root case.

**Two subtleties that break even the good predicate:**
- **Decode before you validate.** If `next` arrives URL-encoded (`%2F%2Fevil.com`) and you decode *after* the check, `%2F%2F` becomes `//` at redirect time and escapes. Validate the exact string you will hand to the redirect, post-decode.
- **Control-char stripping.** The WHATWG parser strips ASCII tab/newline/CR and trims leading C0-control/space before parsing, so `/\t/evil.com` can collapse to `//evil.com` in the browser. Strip those yourself before the predicate, or use the resolve-and-compare form below.

**Robust alternative (resolve-and-compare).** Instead of / in addition to the string predicate: `const u = new URL(next, origin); if (u.origin !== origin) next = '/'; else redirect(u.pathname + u.search + u.hash)`. Here the origin *comparison* — not the construction — is the constraint, and you forward only the path portion so an attacker can't smuggle a host. This matches Django's `url_has_allowed_host_and_scheme` pattern. Both approaches instantiate the OWASP/CWE-601 rule: **allowlist, never denylist; prefer mapping a token to a server-side URL when you can** [4][5].

**The Supabase layer is separate.** Two different redirect surfaces exist and get conflated:
1. **App-owned `?next=`** on `/auth/callback` — Supabase never sees or validates this; it's your code. This is where `new URL(next, origin)` lives. Fixed by the predicate above.
2. **Supabase's own `redirectTo`** — validated by Supabase against the dashboard **Redirect URLs** allowlist. This governs where the magic-link/OTP/OAuth **code** is delivered. Supabase wildcard rules: `*` matches any run of non-separator chars where separators are `.` and `/`; `**` (globstar) matches *everything including separators* [2]. So `https://*.vercel.app/**` matches any single-label subdomain of the shared `vercel.app` domain — and anyone can register a free Vercel project that lands on `attacker.vercel.app`. That turns a broad wildcard into "deliver my auth artifact to an attacker-controlled host that happens to match." Supabase's own doc says to "set the exact redirect URL path for your site URL in production" and reserve globstar for local/preview [2]. A wildcard here widens blast radius independently of your app code — you must fix **both** layers.

**Why the wow-cockpit finding was P2, not P1.** The bounce requires a valid auth artifact to reach the redirect line, and a legitimate magic link carries no attacker `next` — so it isn't a drive-by. Realistic abuse is (a) **redirect phishing**: the trusted `wow-cockpit.vercel.app` domain lends credibility to a phishing link that bounces to `evil.com` post-landing, and (b) **login-CSRF**: log the victim into an attacker's account, then bounce. Real, bounded, worth an XS fix — not a fire.

## How this applies to Kenneth's stack

**wow-cockpit (Vercel Next.js, @bb440a2) — the concrete surface.** This is the exact finding: `/auth/callback?next=` did `new URL(next, origin)` and honored absolute + `//host`. Two fixes, both required:
1. **App code:** gate `next` with `/^\/(?!\/)/.test(next) && !next.startsWith('/\\')` (or the resolve-and-compare form), decode-before-validate, default to `/` on failure. This is the XS fix in the ledger.
2. **Supabase config (the 2026-07-09 P3):** before OAuth goes live, open the wow-brand Supabase project (`chjcmezyezlwuoteaicx`) → Auth → URL Configuration and confirm the Redirect URLs list has **no `*`/`**` wildcard** on a shared apex like `vercel.app`. Pin exact paths for production; keep any globstar to a preview-only entry you delete before launch. The multi-tenant note makes this sharper — a wildcard is a cross-tenant delivery hole, not just a redirect nuisance.

**Alt. Ego (Supabase + Next.js).** Same auth topology is coming. When you wire Astra/Higher-Self login, the callback `next=` gets the identical predicate, and the Alt. Ego Supabase project (`oinualxjxvyyysxypdfj`) redirect list gets the same wildcard audit *before* beta. Fold this into the RLS-prep gate from `[[2026-06-29-altego-rls-prep]]` — auth-surface hardening and RLS are the same beta gate.

**PropSignal / any Streamlit deliverable.** Streamlit's own auth is thinner, but any Auctus client build that adds a "return to where you were" redirect inherits this class. Make the single-leading-slash predicate a house rule in the Auctus delivery checklist, next to the SSRF `safeFetch` allowlist Ultron already verifies.

**JARVIS.** The cockpit (jarvis-ui) and any Tailscale-exposed surface with a post-login bounce is in scope; low priority since it's not internet-facing, but the pattern is the same.

## How this connects to the wiki
- Strengthens: `[[supabase-auth-model]]` — adds the redirect-URL allowlist + wildcard blast-radius as a first-class Supabase Auth footgun, alongside the existing service_role/JWT items.
- Strengthens: `[[2026-05-26-vision-jwt-vs-sessions-supabase-nextjs]]` — the auth-callback is exactly where the code/OTP exchange from that brief happens; open-redirect is the exit wound on the same flow.
- Strengthens: `[[2026-06-29-altego-rls-prep]]` — same "audit Supabase config before beta" gate; redirect-list wildcard joins the RLS-migration item.
- Contradicts: none.
- New page worth writing: `[[open-redirect-cwe-601]]` — concept page: the `new URL(base)` trap, the single-leading-slash predicate, decode-before-validate, and the app-vs-provider two-layer split. This is a reusable brick Ultron will cite on every future auth-callback audit.

## Where we're uncertain
- **Version scope.** WHATWG URL resolution behavior [1] is stable and spec-mandated across all modern browsers and Node's `URL`; not version-fragile. Supabase wildcard *syntax* (`.`/`/` as separators, `*` vs `**`) is per the current docs (accessed 2026-07-14) and could change — re-verify the separator definition if Supabase revises the matching engine.
- **Exact wow-cockpit callback code path** — I'm reasoning from the ledger entry, not the current source. Confirm whether the fix redirects to `next` as a raw string or to a parsed `.pathname` (the latter is safer) and whether decode happens before or after the guard. (inference) The ledger's Fix XS implies the string-predicate form.
- **OWASP nuance.** The cheat sheet [4] leads with token→URL server-side mapping and host-allowlist; it does **not** explicitly name the relative-path constraint. The single-leading-slash rule is the correct *instantiation* of its allowlist principle for an internal `next=`, backed by CWE-601's "approved URLs/relative" mitigation [5] and the Django precedent — not a verbatim OWASP recommendation. Flagging so it isn't mis-cited as "OWASP says relative-path."

## If Kenneth wants to push further
- Have Ultron diff the current wow-cockpit `/auth/callback` source against this predicate and confirm decode-order — close the one inference above with the actual code.
- One pass on "safe redirect as a shared util": a single `assertInternalPath(next)` helper dropped into both wow-cockpit and Alt. Ego, so the predicate isn't re-implemented (and re-broken) per callback. Ties to the OWASP "map token→URL" strongest form if you ever need cross-origin redirects.

## Sources

Accessed 2026-07-14.

1. **MDN — URL() constructor** (mirrors WHATWG URL Standard §"URL parsing" / basic URL parser). https://developer.mozilla.org/en-US/docs/Web/API/URL/URL — confirms base is ignored for absolute inputs and only supplies the scheme for protocol-relative `//host`; the exact behavior behind `new URL(input, base)`. Tier: primary.
2. **Supabase Docs — Redirect URLs.** https://supabase.com/docs/guides/auth/redirect-urls — wildcard matching rules (`*` = non-separator, `**` = globstar; separators `.` and `/`); "set the exact redirect URL path for your site URL in production." Tier: primary.
3. **Backslash-in-URL normalization** — WHATWG URL Standard authority-state parsing treats `\` as `/`; basis for the `!startsWith('/\\')` guard. https://url.spec.whatwg.org/ — spec-level confirmation of why the naive regex leaks. Tier: primary.
4. **OWASP — Unvalidated Redirects and Forwards Cheat Sheet.** https://cheatsheetseries.owasp.org/cheatsheets/Unvalidated_Redirects_and_Forwards_Cheat_Sheet.html — allowlist-not-denylist; prefer server-side token→URL mapping; validate value is authorized for the user. Tier: primary.
5. **CWE-601 — URL Redirection to Untrusted Site (Open Redirect).** https://cwe.mitre.org/data/definitions/601.html — definition + mitigation "use a list of approved URLs or domains" / fixed-ID mapping. Tier: primary.

### Triangulation notes
- **`new URL(next, origin)` does not constrain origin**: triangulated across MDN/WHATWG [1] (parsing behavior), OWASP [4] and CWE-601 [5] (the class this creates). All three converge — the constructor resolves, it does not restrict; the restriction must be an explicit allowlist.
- **Single-leading-slash is the correct predicate**: [1] establishes that only the path-absolute-relative shape stays on-origin; [3] establishes why `\` must be excluded separately; [4]/[5] establish "allowlist not denylist." Convergent, with the caveat in "Where we're uncertain" that the specific relative-path form is the correct instantiation of OWASP's principle, not its verbatim text.
- **Supabase wildcard widens blast radius independent of app code**: [2] is the sole primary on Supabase's matching semantics; the `vercel.app` shared-domain abuse is (inference) from combining [2]'s separator rules with how Vercel assigns `*.vercel.app` hosts. Load-bearing config claim rests on [2]; the exploit narrative is reasoned, not separately cited.
