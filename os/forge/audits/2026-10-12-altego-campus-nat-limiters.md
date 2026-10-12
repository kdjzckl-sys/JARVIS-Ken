---
agent: ultron
mode: audit
surface: alt-ego
date: 2026-10-12
scope: Part A of os/altego/routed/2026-10-12-appstore-readiness-campus-nat.md (every rate limiter + the shared clientIp seam on live beta/friends @4bc7c12 and WEB SHIP tip integ/gtm-2026-10-08 @3225d8d), the /api/llm gate fix/llm-requireauth @649c71f (trigger 2), ANVIL's Vercel-egress lead, and the Apple 4.8 question for the native auth design
p0_count: 0
p1_count: 2
p2_count: 3
p3_count: 6
vision_topics: 2
top_finding: TRUST_PROXY_HOPS=1 very likely resolves req.ip to a Render-internal 10.x hop for every visitor, so every per-IP limiter on Alt. Ego is a site-wide limiter. Vercel is not in the path (DNS + headers), but ANVIL's conclusion survives by a different route.
---

# Alt. Ego: campus NAT, the clientIp seam, and the /api/llm gate (2026-10-12)

## What I could not resolve

1. **What `req.ip` resolves to on Alt. Ego's own service.** The evidence is strong but second-hand. A Render engineer's demo repo, last committed 2026-10-09 (github.com/johnbeynon/header-test), shows the header reaching a Render service as `X-Forwarded-For: <spoofed>,<real client>, 172.71.x.x, 10.x.x.x`. I fed that shape through the repo's own Express 4.22.2 / proxy-addr 2.0.7 offline. At `TRUST_PROXY_HOPS=1`, `req.ip` is `10.x.x.x` for every client. Render's own DDoS article (2026-04-01) also says traffic "passes through Cloudflare and Render's load balancers", plural. I have **not** seen a request on Alt. Ego's service. The read-only check that settles it is under P1-1. If that check shows real client IPs, P1-1 drops to a P3 hardening item.
2. **How many internal Render addresses sit in the chain.** If it's one LB node, every limiter is fully global. If it's a few, they are global per node. The consequence is the same either way.
3. **Whether `auth_magic_links` has any rows.** The P1-1 check depends on it. I didn't query prod Neon (a read-only brief, and the table holds emails).
4. **Device behaviour of the native build.** The 4.8 answer below is about review, not code.
5. **Whether the stale Vercel project still serves anything at a `*.vercel.app` URL.** The Vercel MCP 403 is still unfixed. It doesn't matter for limiters (see the lead below).

## Verdicts

- **ANVIL's lead (Vercel egress is everyone's `req.ip`): KILLED as stated, CONFIRMED in substance.** Vercel isn't in the request path. But the conclusion, that one shared address keys every limiter, very probably holds through Render's own proxy chain (P1-1).
- **649c71f for `ANTHROPIC_API_KEY` on: SHIP-WITH-FIXES.** The auth and per-user design is correct, and I verified it. It can't go on until P1-1, P2-2 and P2-3 land and the workspace spend cap is set. Without them, 30 anonymous requests a minute lock every signed-in user out of every LLM feature (reproduced offline, below).
- **Email sign-in on (`RESEND_API_KEY`): BLOCK until P1-2 lands.** One IPv4 address can exhaust the email quota and kill email sign-in for the day, and the client tells each victim "check your email".
- **Apple 4.8: an iOS build with Google plus email magic link is not a safe pass. Plan Sign in with Apple** (paragraph at the end).
- **Live today (both triggers off): no P0, no live P1.** The live exposure is P2-grade: anyone can black out funnel telemetry and signed-out feedback site-wide (P1-1 + P2-1).

## The lead, settled

| Question | Answer | Evidence |
|---|---|---|
| Does www.alt-ego.org reach Render through Vercel? | **No.** | DNS: `www.alt-ego.org` CNAME `altego-backend.onrender.com` CNAME `gcp-us-west1-1.origin.onrender.com.cdn.cloudflare.net` (216.24.57.16/.18). The apex resolves to the same pair. HEAD on www returns `Server: cloudflare`, `rndr-id`, `x-render-origin-server: Render`, and **no `x-vercel-id`**. |
| Where did vercel.json come from? | Option A in the 10-04 domain decision. It was **not chosen**. | `os/altego/beta-launch/2026-10-04-domain-decision.md`: "B. Render direct (CHOSEN)", reason "keeps TRUST_PROXY_HOPS=1". MEMORY 10-04: Cloudflare apex+www CNAME to Render, DNS only. The file is a staged artifact, not live routing. |
| What would Vercel send upstream? | Moot. | Vercel's request-headers doc says it overwrites `X-Forwarded-For` and "do[es] not forward external IPs". It doesn't document the upstream header on an external rewrite. |
| Is the onrender.com host a different, direct path? | **No.** Same CNAME chain, same Cloudflare host, so the same proxy appends on both names. | DNS above. So the canonical-host 301 has no bearing on proxy trust. It deliberately doesn't cover `/api/*` (server.js: only GET/HEAD page loads, plus the google/start 302), so limiters on onrender run before any redirect. That's fine, because the hop count is identical on both hosts. |
| Does raising hops to 2 open an XFF spoof? | Not under the demo shape, but **2 is still wrong**: `req.ip` becomes the Cloudflare egress address (172.71.x.x), which one Cloudflare colo shares across a whole metro. **3** is right for the demo shape, but becomes spoofable the day Render drops one internal hop, because the attacker's leftmost value then lands at index 3. | Offline simulation, table below. **Don't count hops. Trust by CIDR.** |

Offline simulation using the repo's own `express/lib/utils.compileTrust` and `proxy-addr` (scratch script, no network). The socket is a private 10.x address:

| XFF reaching the app | hops=1 | hops=2 | hops=3 | CIDR trust (private + Cloudflare ranges) |
|---|---|---|---|---|
| `81.107.0.110, 172.71.10.20, 10.1.2.3` (Render demo shape) | 10.1.2.3 | 172.71.10.20 | **81.107.0.110** | **81.107.0.110** |
| `192.0.2.44, 81.107.0.110, 172.71.10.20, 10.1.2.3` (client spoof) | 10.1.2.3 | 172.71.10.20 | 81.107.0.110 | **81.107.0.110** |
| `192.0.2.44, 172.64.1.1, 81.107.0.110, 172.71.10.20, 10.1.2.3` (spoof with a fake CF hop) | 10.1.2.3 | 172.71.10.20 | 81.107.0.110 | **81.107.0.110** |
| `192.0.2.44, 198.51.100.66, 10.1.2.3` (one hop fewer, or a Cloudflare bypass) | 10.1.2.3 | 198.51.100.66 | **192.0.2.44 (spoofed)** | **198.51.100.66** |
| `192.0.2.44, 81.107.0.110` (the one-append model my 10-03 re-gate assumed) | 81.107.0.110 | **192.0.2.44 (spoofed)** | **192.0.2.44 (spoofed)** | **81.107.0.110** |

CIDR trust is the only setting that is right in every row and never spoofable. When Render's chain changes, it fails *shared* rather than *spoofable*, and the sentinel below makes that drift visible in the logs.

## Limiter policy

### The shared `clientIp` helper (one file; auth.js, events.js, _llm-guard.js, archetype-read.js, geocode.js all import it)

```js
// server/routes/_client-ip.js
import net from 'node:net';
// Cloudflare published ranges, fetched 2026-10-12 from cloudflare.com/ips-v4 and /ips-v6.
// Re-check quarterly. A missing range fails SHARED (one bucket + log line), never spoofable.
export const CLOUDFLARE_RANGES = [
  '173.245.48.0/20','103.21.244.0/22','103.22.200.0/22','103.31.4.0/22','141.101.64.0/18',
  '108.162.192.0/18','190.93.240.0/20','188.114.96.0/20','197.234.240.0/22','198.41.128.0/17',
  '162.158.0.0/15','104.16.0.0/13','104.24.0.0/14','172.64.0.0/13','131.0.72.0/22',
  '2400:cb00::/32','2606:4700::/32','2803:f800::/32','2405:b500::/32','2405:8100::/32',
  '2a06:98c0::/29','2c0f:f248::/32'
];
// Express walks XFF right-to-left while addresses are trusted and stops at the first
// untrusted one. Render's hops are private space; Cloudflare's are the list above.
export const TRUST_PROXY = ['loopback', 'linklocal', 'uniquelocal', ...CLOUDFLARE_RANGES];

const edge = new net.BlockList();
for (const c of [...CLOUDFLARE_RANGES, '10.0.0.0/8', '172.16.0.0/12', '192.168.0.0/16',
                 '100.64.0.0/10', '127.0.0.0/8', 'fc00::/7', '::1/128']) {
  const [a, p] = c.split('/'); edge.addSubnet(a, Number(p), a.includes(':') ? 'ipv6' : 'ipv4');
}
function prefix64(ip) {               // one IPv6 subscriber = one /64
  const [head, tail = ''] = ip.split('::');
  const h = head ? head.split(':') : [], t = tail ? tail.split(':') : [];
  const full = [...h, ...Array(Math.max(0, 8 - h.length - t.length)).fill('0'), ...t];
  return full.slice(0, 4).map(x => parseInt(x || '0', 16).toString(16)).join(':') + '::/64';
}
let lastWarn = 0;
export const EDGE = 'ip:edge';
export function clientIp(req) {
  let ip = String(req.ip || '');
  if (ip.startsWith('::ffff:')) ip = ip.slice(7);
  const fam = net.isIP(ip);
  if (!fam) return 'ip:unknown';
  if (edge.check(ip, fam === 6 ? 'ipv6' : 'ipv4')) {          // chain did not resolve to a client
    if (Date.now() - lastWarn > 3_600_000) { lastWarn = Date.now(); console.warn('[clientIp] unresolved proxy chain; IP floors degraded to shared bucket'); }
    return EDGE;
  }
  return fam === 6 ? 'ip6:' + prefix64(ip) : 'ip4:' + ip;
}
```
```js
// server/server.js: replaces app.set('trust proxy', TRUST_PROXY_HOPS)
import { TRUST_PROXY } from './routes/_client-ip.js';
app.set('trust proxy', process.env.TRUST_PROXY_MODE === 'render-cloudflare' ? TRUST_PROXY : 0);
// render.yaml: replace TRUST_PROXY_HOPS "1" with TRUST_PROXY_MODE "render-cloudflare".
```
**Rule for `EDGE`.** When `clientIp` returns `ip:edge`, skip the coarse **IP floor** and let the per-principal and global budgets bind. An attacker can't make Render's chain unresolvable, and failing open on the floor keeps a chain change from turning into a site-wide outage again. The exception is anonymous writers (events, feedback), where the global ceilings in the table are the backstop.

### Per limiter, per trigger

Key legend: **U** = verified `req.auth.sub` (requireAuth) or `softUserId` (HMAC-verified bearer). **IP** = the `clientIp` above. **G** = process-global budget. "Count" is the unit that costs money or storage, not requests.

| Limiter | Today (live @4bc7c12) | Policy: key, numbers | Live now? | Trigger it must land before |
|---|---|---|---|---|
| `auth.js` magic/request | `e:<email>` 5/15m, `i:<ip>` 20/15m. Inserts a row **even with email off**. 429 shown as success | **Off-switch first:** `if (!mailEnabled) return 503 email_signin_off` (no row, no send). Then per-email 3/15m and 10/day; IP 60/15m (campus: 60 sign-ins per NAT per 15 min); **G send budget** `MAGIC_MAIL_DAILY` (default 80, under Resend free 100/day) and `MAGIC_MAIL_HOURLY` 20, answering 503 `email_busy`. Client shows 429/503 honestly. See P1-2 | Row insert yes, email no | **Trigger 1** (off-switch: now) |
| `auth.js` magic/verify | `v:<ip>` 30/15m | IP floor **300/15m**. The token is HMAC-signed and single-use, so the floor only bounds DB writes. Campus-safe | No | Trigger 1 |
| `_llm-guard.js` ipLimiter (whole `/api/llm`) | `ip:<ip>` 30/min, runs **before** requireAuth and counts 401s | **`signedOnly` HMAC precheck first** (no DB; unsigned requests answer 401 and touch no bucket). Then IP floor **300/min** on signed requests only (sybil bound; about 150 active mentor users per NAT). Then requireAuth (DB epoch), then per-U caps. See P2-2 | No (keyless) | **Trigger 2** |
| per-user generation (649c71f `sessionLimiter`/`dailyUserLimiter`) | U 10/h + 60/day, mentor included | Generation routes (chart-truth, astra-guidance, chronicle, debrief, pathway, gym): U **10/h, 30/day**. Mentor-chat in its **own** bucket: U **40/h, 150/day**. That's product's call; at 10/h shared, a conversation dies at turn 10. Prompt-size cap (P2-3). Workspace spend cap mandatory: counters reset on every autoDeploy push | No | Trigger 2 |
| `archetype-read.js` | shares the `/api/llm` ipLimiter instance (30/min), U 3/day | Own instance: `signedOnly`, then IP **120/min**, then requireAuth, then U 3/day (unchanged) | No | `ARCHETYPE_READ_KEY` |
| `events.js` `/api/events` | `ev:<ip>` 600 **requests**/min = 30,000 **rows**/min | Count **rows** after validation. U: 300 rows/min, 5,000/day. Anonymous: IP **1,200 rows/min and 50,000/day** (about 60 people mid-intake on one NAT), anon_id 200 rows/min. **G** 20,000 rows/min and 1M/day as the storage backstop. Still answers 204 | **Yes** | Now (P2-1) |
| `events.js` `/api/feedback` | `fb:<user or ip>` 10/10m | U 10/10m (unchanged). Anonymous: anon_id 5/10m and IP **60/10m, 500/day**. Body is at most 2,000 chars, so at most 1 MB/day per IP | **Yes** | Now |
| Google `/google/start` | none | **None needed.** A stateless HMAC state plus cookie and a 302: no DB, no outbound call. A limit here protects nothing and breaks the campus case | Yes | none |
| Google `/google/callback` | none | IP **120/15m**, counted **after** state and nonce validation (only requests that reach Google's token endpoint and the DB upsert). On 429, redirect to `/app?auth_error=busy`, not raw JSON. See P3-2 | Yes | Before a campus push (P3) |
| native `/api/auth/native/exchange` (designed, not built) | n/a | Same helper. IP 120/15m after the single-use code check | n/a | Native build |
| `geocode.js` (not in PRISM's table) | none; proxies Open-Meteo | IP **60/min**, **G 5,000/day** (Open-Meteo free tier is under 10k/day, non-commercial). See P3-3 | Yes | Before a campus push (P3) |

**Order of work.** *Now:* clientIp, events rows, feedback anon keys, the magic/request off-switch. *Before trigger 1:* the rest of the magic-link rows plus the client copy. *Before trigger 2:* 649c71f rebased onto 3225d8d, plus `signedOnly`, the floors, the prompt cap and the spend cap. *Before `ARCHETYPE_READ_KEY`:* its own floor.

## 649c71f gate detail

**Verified:**
- Rebase: `git merge-tree 946f8df 3225d8d 649c71f` shows `alt-ego-app.html` changed in both with **0 conflict markers**, and no other file overlaps. The rebase is mechanical. PRISM must re-run tests on the merged tip.
- `node scripts/test-llm-auth.mjs` in the worktree (`.env` loading disabled, keys blanked, fetch stubbed): auth, hourly, daily and keyed phases all pass.
- Offline floor test (my scratch harness, stubbed fetch, worktree code): **30 signed-out POSTs return 401, then a signed-in `/mentor-chat` returns 429, with 0 model calls.** Anonymous traffic on a shared key locks out real users. With P1-1 in place, that key is every user's.
- Handlers, read end to end. This closes the 10-04 condition "audit /api/llm before the key goes on" for every end-user route:
  - All seven routes run requireAuth before handler code. `principal()` keys on `req.auth.sub` (neon mode re-reads the user row and epoch), and nothing from the body enters a key.
  - requireAuth checks the HMAC before the DB, so junk tokens cost no DB read.
  - Errors return `internal_error` and never the provider message.
  - Mentor tools are relayed, never executed on the server. The client runs a fixed whitelist: minutes clamped to 180, a time regex, the title through `escapeHtml`, and the reply through `textContent`.
  - Prompt injection is **self-only**. The mentor context is the user's own state, and `APPROVED_SOURCES` is a static committed list (alt-ego-app.html:8217), so no third-party text reaches a prompt.
- Model ids: a dated pin by default, and render.yaml pins `claude-haiku-4-5-20251001`.

**Fixes before the key (on the merged tip):** P1-1, P2-2, P2-3, a workspace monthly spend cap (still unverifiable from code), and PRISM's signed-in and signed-out browser e2e. P3-1, P3-5 and P3-6 should ride the same commit (all XS).

**Worst-case spend after the fixes**, at Haiku 4.5 list price (about $1/MTok in, $5/MTok out, the same basis as the 10-04 brief): a mentor turn is at most 56k chars in (about 14k tok) plus 512 out, about $0.017. A generation call with a 24k-char prompt is about $0.011. A pathway run is 2 calls, about $0.05. That puts one account at roughly **$3.5/day**. Throwaway Google accounts scale it linearly, which is why the spend cap is a hard condition, not a nice-to-have.

## Findings

### P0
None.

### P1

#### [P1-1] The clientIp seam very likely resolves to a Render-internal hop: every per-IP limiter is a site-wide limiter
- **Where:** `server/server.js:77-78` (`trust proxy` = `TRUST_PROXY_HOPS`), `render.yaml:56-57` ("Exactly one edge proxy (Render) in front"), and every `clientIp` (auth.js:53, events.js:174, _llm-guard.js:79).
- **What:** Render's current chain appends two proxy addresses after the client: a Cloudflare egress (172.71.x.x) and a private 10.x.x.x. At hops=1, Express returns the rightmost entry, a Render-internal address, for every visitor. The 10-03 re-gate #2 closed the XFF bypass (P2-1) on the assumption that Render appends once. That closed the *spoof* but probably left every bucket global. That assumption was mine, and it was unverified.
- **Why it matters:** *Live now:* one script at 10 req/s blanks all funnel telemetry for everyone (events are dropped silently behind a 204), which is the beta's go/no-go data. Ten POSTs per 10 minutes block every signed-out feedback note. Organically, about 40 concurrently active users trip the events cap. *Trigger 1:* 20 magic-link requests per 15 minutes **site-wide**, and the 21st user gets "check your email" with no email. *Trigger 2:* 30 LLM calls per minute site-wide, and anonymous requests spend them.
- **Severity basis:** P1 as a gate on both triggers. While both stay off, the live impact is P2-grade (telemetry and feedback availability, nothing confidential, no money).
- **Confirm (ONE read-only check, Kenneth):** in the Neon console SQL editor for the prod branch, run:
  ```sql
  select request_ip, count(*) as n, min(issued_at), max(issued_at)
    from public.auth_magic_links group by 1 order by max(issued_at) desc limit 20;
  ```
  `request_ip` is exactly `clientIp(req)` at request time, from smoke:auth runs or any bot.
  - **10.x / 172.16-31.x / 192.168.x**: confirmed internal hop. Ship the fix.
  - **104.16-31.x, 162.158-159.x, 172.64-71.x, 108.162.x**: Cloudflare egress. Hops is off by one, and the same fix applies.
  - **Your own public IP**: hops=1 is right for this service. P1-1 drops to P3 and you ship the CIDR helper as hardening.
  - Zero rows is inconclusive. The deciding test then needs a request (outside a read-only brief): within one minute, run `curl -sI https://www.alt-ego.org/api/llm/x | grep -i ratelimit-remaining` from your phone's cellular network and then from the laptop. 29 then 28 means one shared bucket. It ticks an in-memory counter only, and keyless clients never call /api/llm.
- **Fix:** the `_client-ip.js` helper and the server.js/render.yaml change in the policy section. Add a smoke assertion: replay the demo XFF shapes against `compileTrust(TRUST_PROXY)` in a unit test, using the five rows of the simulation table as fixtures.
- **Effort:** S.

#### [P1-2] Magic-link request limits sit above the mail quota and fail silently (trigger 1). The row insert is live today
- **Where:** `auth.js:110-143` (no `mailEnabled` check before the insert; `e:` 5/15m and `i:` 20/15m; no global budget). Client `alt-ego-app.html:20539-20546` (`if (!res.ok && res.status !== 429)`, so a 429 returns `{error:null}` and the user sees success).
- **What:** Even with correct per-client keys, one IPv4 address gets 80 sends an hour. Resend's free plan is "limited to 100 emails per day" (resend.com/pricing, fetched today), so one address exhausts it in about 75 minutes, and email sign-in is dead for everyone until the next day. Across random victim addresses, the same requests generate spam complaints against Kenneth's sending domain, and a suspended Resend account turns a one-day outage into an indefinite one. Every request also inserts an `auth_magic_links` row with the email and request IP **today**, with email off, for nothing.
- **Why it matters:** an unauthenticated, one-box sign-in DoS plus sender-reputation damage the day RESEND goes on. The client then tells each victim to wait for an email that won't arrive.
- **Fix:**
  ```js
  // auth.js /magic/request, before any write
  if (!mailEnabled) return res.status(503).json({ ok: false, error: 'email_signin_off' });
  const ip = clientIp(req);
  const MAIL_D = capEnv('MAGIC_MAIL_DAILY', 80), MAIL_H = capEnv('MAGIC_MAIL_HOURLY', 20);
  if (!rateLimit(`e:${email}`, 3, 15 * 60_000) || !rateLimit(`ed:${email}`, 10, 86_400_000) ||
      (ip !== EDGE && !rateLimit(`i:${ip}`, 60, 15 * 60_000)))
    return res.status(429).json({ ok: false, error: 'rate_limited' });   // same for known/unknown: no oracle
  if (!rateLimit('mail:h', MAIL_H, 3_600_000) || !rateLimit('mail:d', MAIL_D, 86_400_000))
    return res.status(503).json({ ok: false, error: 'email_busy' });
  ```
  ```js
  // alt-ego-app.html signInWithOtp
  if (res.status === 429) return { error: { message: 'Too many sign-in emails from here right now. Use Continue with Google, or try again in 15 minutes.' } };
  if (res.status === 503) return { error: { message: 'Email sign-in is busy right now. Use Continue with Google.' } };
  ```
  Raise the `MAGIC_MAIL_*` budget only together with the Resend plan. The budget must always sit below the provider quota.
- **Effort:** S.

### P2

#### [P2-1] The events limiter counts requests, not rows: 30,000 rows/min per key, and today that key is probably global
- **Where:** `events.js:272` (`rateLimit('ev:'+ip, 600, 60_000)` before parsing), `MAX_BATCH` 50.
- **What:** 600 requests × 50 events is 30k rows/min, about 43M rows/day from one script. That fills a Neon storage cap in hours, and a full database also refuses sign-in writes. This corrects my 10-03 note that "events stay per IP at 600/min, which is fine". It wasn't fine: I sized the wrong unit.
- **Fix:** count rows after validation, using the numbers in the policy table:
  ```js
  function take(key, n, max, windowMs) { const now = Date.now(); let r = hits.get(key);
    if (!r || now > r.reset) { r = { n: 0, reset: now + windowMs }; hits.set(key, r); }
    if (r.n + n > max) return false; r.n += n; return true; }
  // after rows[] is built:
  const n = rows.length, ip = clientIp(req);
  const ok = userId
    ? take('ev:u:' + userId, n, 300, 60e3) && take('evd:u:' + userId, n, 5000, 864e5)
    : (ip === EDGE || (take('ev:ip:' + ip, n, 1200, 60e3) && take('evd:ip:' + ip, n, 50000, 864e5)));
  if (!ok || !take('ev:g', n, 20000, 60e3) || !take('evd:g', n, 1e6, 864e5)) return;
  ```
  Per-anon_id 200/min is optional. anon_id is client-chosen, so it only damps one honest tab.
- **Effort:** S.

#### [P2-2] 649c71f: the `/api/llm` IP floor counts unauthenticated 401s, so anonymous traffic locks out signed-in users (trigger 2)
- **Where:** `llm.js` `router.use(ipLimiter)` ahead of the route-level `requireAuth`. `_llm-guard.js:84-89` (30/min).
- **What:** reproduced offline above: 30 anonymous requests, then a signed-in user gets 429. After P1-1 this is a per-NAT lockout (one student with curl locks out the dorm). Before P1-1 it's site-wide. The 30/min floor also caps an honest campus at 30 calls/min combined.
- **Fix:** an HMAC-only precheck (no DB) before the floor, then raise the floor:
  ```js
  // llm.js, first middleware on the router
  import { readSession } from './_tokens.js';
  function signedOnly(req, res, next) {
    if (req.path === '/native-course-draft' || (process.env.AUTH_MODE || 'dev') !== 'neon') return next();
    const m = /^Bearer\s+(.+)$/i.exec((req.get('authorization') || '').trim());
    let p = null; try { p = m && readSession(m[1].trim()); } catch { p = null; }
    return p && p.sub ? next() : res.status(401).json({ ok: false, error: 'unauthenticated' });
  }
  router.use(signedOnly);
  router.use(ipLimiter);            // max 300 / min, keyOf: r => clientIp(r) (skip when EDGE)
  router.use(boundInput);
  ```
  requireAuth still runs per route (it does the DB epoch check). Do the same for archetype-read with its own 120/min instance.
- **Effort:** XS.

#### [P2-3] 649c71f: a prompt is bounded only by the 256 kB body (about 64-100k+ input tokens a call, ×2 on pathway and gym), and per-user caps reset on every deploy
- **Where:** `renderPrompt` (any declared slot takes a whole JSON array: 200 strings × 4,000 chars passes `boundInput` until the 256 kB body cap stops it). `generatePathway` / `generateGymPlan` make 2 calls each. Counters are in-process, and `autoDeploy: true` on commit means every push resets the daily caps.
- **What:** One signed-in account can push about $0.1-0.3 per request on the template and pathway routes, up to its daily cap, again after every deploy. N throwaway Google accounts scale it linearly.
- **Fix:** cap the rendered prompt before any provider call, and keep the spend cap as the backstop:
  ```js
  const MAX_PROMPT = { default: 24000, higherSelfCoursePathway: 16000 };
  function capped(key, prompt) { if (prompt.length > (MAX_PROMPT[key] || MAX_PROMPT.default)) throw new Error('prompt_too_large'); return prompt; }
  // dispatchLlm: const prompt = capped(templateKey, renderPrompt(templateKey, data));
  // generatePathway: capped('higherSelfCoursePathway', prompt); generateGymPlan: if (ask.length > 8000) throw ...
  ```
  The pathway and gym catches already fall back to the rule-based plan with no model call.
- **Effort:** XS.

### P3

- **[P3-1] Pathway `sourceUrl` (model output) is rendered as an `href` with no scheme check.** `shapePathwayForRenderer` (llm.js) puts `course.url = m.sourceUrl`, and `renderComposedPathway` writes `href="${esc(c.url)}"`. `escapeHtml` doesn't stop `javascript:`, and the app CSP allows inline. It's self-only today, since `APPROVED_SOURCES` is static and the only steer is the user's own profile text. Fix (XS): on the server, `course: APPROVED_URLS.has(m.sourceUrl) ? {...} : null`; on the client, `safeHref = u => /^https:\/\//i.test(u) ? u : '#'`.
- **[P3-2] `/google/callback` is unlimited.** Each validly-stated callback costs an outbound token exchange plus a DB upsert, and an attacker mints states and cookies freely from `/start`. Add the 120/15m floor after state and nonce validation (policy table). Don't limit `/start`.
- **[P3-3] `geocode.js` proxies Open-Meteo with no limiter.** Quota exhaustion against Render's egress IP breaks birthplace lookup in the intake for everyone. The free tier is also non-commercial, so check the terms before revenue. Add IP 60/min plus a global 5,000/day (XS).
- **[P3-4] No IPv6 /64 normalization.** Not reachable today: `www.alt-ego.org` has **no AAAA record** (verified; `curl -6` can't connect). It becomes live the day Render enables IPv6, and the `clientIp` helper above already covers it.
- **[P3-5] `LLM_MODEL` accepts a bare alias in llm.js.** The archetype route got the dated-id guard (10-04 P3-6) and llm.js didn't. render.yaml pins a dated id, so this only bites on operator error. Fix (XS): `/-\d{8}$/.test(env) ? env : 'claude-haiku-4-5-20251001'`.
- **[P3-6] test-llm-auth has no positive control.** The `keyed` phase asserts only that signed-out requests make 0 model calls. A regression that 401s everyone would also pass. Add: a signed-in request with a key gives `modelCalls === 1`. Also add the floor case reproduced above, so P2-2 stays fixed.

## Not checked
- Prod Neon (the P1-1 query is Kenneth's), the live Render env, and whether `ARCHETYPE_READ_KEY` is set.
- Browser e2e for 649c71f, signed in and signed out (PRISM's open item).
- `native-course-draft` prompt content (admin only).
- Cross-user content in `buildMentorContext`: I believe it's self-only, consistent with PRISM's Part B item 4. Not traced line by line.
- Part B items 1-3 and 5: deferred per the dispatch until the native auth fix is built.
- No Dependabot, code-scanning or secret-scanning pull. This was a scoped design gate.

## Apple 4.8: Google plus email magic link on iOS

**Required: Sign in with Apple. Google plus magic link is not a safe pass.** Guideline 4.8 (developer.apple.com/app-store/review/guidelines, fetched 2026-10-12) says an app that uses "Google Sign-In ... to set up or authenticate the user's primary account ... must also offer as an equivalent option another login service" that (1) "limits data collection to the user's name and email address", (2) "allows users to keep their email address private as part of setting up their account", and (3) "does not collect interactions with your app for advertising purposes without consent." The only relevant exemption is "Your app **exclusively** uses your company's own account setup and sign-in systems." Adding Google forfeits it.

A magic link fails (2) on its face: it needs a real, deliverable address, and the service offers no relay. Hide My Email is something the user brings, not something the login provides. App Review has applied this to exactly our shape. A developer-forum rejection from October 2024 (developer.apple.com/forums/thread/765145) concerned an app with **manual email sign-up plus Google** (plus Facebook): "does not appear to offer an equivalent login option with Sign in with Apple ... Note that Sign in with Apple meets the requirements specified in guideline 4.8."

Two more facts make it moot for now. Prod has no `RESEND_API_KEY`, so the native build as designed is Google-only. And Android/Play has no equivalent rule, so this is iOS-only.

Adding Sign in with Apple changes the design in `os/altego/auth/2026-10-08-native-google-pkce-design.md`:
- **Native flow:** AuthenticationServices via a pinned plugin. The server verifies the Apple `id_token` against Apple's JWKS (`aud` = bundle id, plus the nonce).
- **Server secret:** a `.p8` signing key held as a Render secret. It's another key for the signing-chain rule: never in the repo.
- **Revocation on deletion:** the Apple refresh token is stored encrypted so account deletion can revoke it. Apple's account-deletion page: "Apps that support Sign in with Apple should use the Sign in with Apple REST API to revoke user tokens". It also says "Apps ... that support account creation must also let people initiate deletion of their account within the app." That ties directly to Part B item 1, deletion is absent.
- **Notifications:** a server-to-server notification endpoint for consent-revoked and email-disabled events.
- **Private relay email:** relay addresses only deliver if Kenneth's sending domain is registered with Apple's private email relay, which matters the day magic links come back.

## For Vision (knowledge-gap topics)

- Client-IP resolution behind a CDN plus platform load balancers: why counting `trust proxy` hops is a guess on a platform you don't control, how proxies append X-Forwarded-For hop by hop, and trusting by published CIDR ranges with a drift sentinel instead of a hop count  [ultron alt-ego 2026-10-12 P1]
- Rate-limit design as budget allocation: choosing the key (verified principal vs IP vs global), counting the costly unit (emails sent, rows written, tokens) instead of requests, sizing to the downstream quota, and making a limit visible to the user instead of silently "succeeding"  [ultron alt-ego 2026-10-12 P1]

## Next pass

1. Kenneth runs the P1-1 query. The result decides whether the clientIp change ships as a P1 fix or as P3 hardening. Either way, it ships before trigger 1 or 2.
2. Re-gate the merged 649c71f + P2-2 + P2-3 commit, together with the clientIp helper, as one diff. Then run Part B after the native auth fix is built, with Sign in with Apple in the design.

## Ledger lines (for Kenneth to paste; Ultron is walled out of areas/learning/security-ledger.md)

```
## Open risks
- 2026-10-12 | alt-ego (live @4bc7c12, ship @3225d8d) | TRUST_PROXY_HOPS=1 vs Render's Cloudflare + LB chain (XFF = client, CF egress, 10.x): req.ip is likely a Render-internal hop, so every per-IP limiter is site-wide | open | P1 gate on RESEND + ANTHROPIC keys; live impact P2 (telemetry/feedback DoS). Confirm via auth_magic_links.request_ip; fix = CIDR trust (private + Cloudflare ranges) + shared clientIp with edge sentinel + IPv6 /64. Corrects 2026-10-03 re-gate #2 assumption.
- 2026-10-12 | alt-ego (auth.js magic/request) | per-IP 20/15m + per-email 5/15m above Resend free quota (100/day), no global send budget, 429 shown as success; row inserted even with email off | open | P1 gate on RESEND_API_KEY. Fix: mailEnabled off-switch, global send budget < provider quota, honest 429/503 copy.
- 2026-10-12 | alt-ego (events.js) | limiter counts requests not rows: 600 req x 50 = 30k rows/min per key (key likely global) | open | P2 storage exhaustion / telemetry blackout. Fix: row-based per-user/per-IP/global minute+day caps.
- 2026-10-12 | alt-ego (fix/llm-requireauth @649c71f) | /api/llm IP floor runs before requireAuth and counts 401s: 30 anon req/min lock out signed-in users (reproduced offline) | open | P2 gate on ANTHROPIC_API_KEY. Fix: HMAC-only signedOnly precheck, floor 300/min.
- 2026-10-12 | alt-ego (@649c71f) | rendered prompt bounded only by 256kb body (~64-100k tok, x2 on pathway/gym); per-user caps reset each autoDeploy | open | P2 gate on ANTHROPIC_API_KEY. Fix: rendered-prompt char caps + workspace spend cap.

## Ruled-out false positives
- 2026-10-12 | alt-ego | Vercel external-rewrite egress as everyone's req.ip | false-positive | www.alt-ego.org CNAME -> altego-backend.onrender.com -> Render's Cloudflare; no x-vercel-id; vercel.json was the un-chosen option A of the 10-04 domain decision. (The shared-IP effect is real via Render's own chain: see open risk above.)
- 2026-10-12 | alt-ego | raising hops opens an XFF spoof only for direct onrender.com hits | false-positive | onrender.com and www share the identical CNAME/Cloudflare path, so hop count is identical; the real risk is hop-count drift on any host, which CIDR trust removes.
```

---

## ANVIL gate addendum (2026-10-12): the proposed CIDR trust list is spoofable through Cloudflare Workers. Fix it before anyone implements the helper

**Severity: P2, same class as 10-03 P2-1 (per-IP limiter bypass). It sits in the proposed fix, not in live code.** Found by ANVIL after ultron's pass. Not re-reviewed by ultron. The verification below is from docs plus an offline run.

- **Docs:** Cloudflare (developers.cloudflare.com/fundamentals/reference/http-headers/, fetched 2026-10-12) says it "will append the IP address of the HTTP proxy connecting to Cloudflare" to an existing X-Forwarded-For. For cross-zone Worker subrequests, the connecting IP is pinned to `2a06:98c0:3600::103`, which sits inside `2a06:98c0::/29`, a range the helper above puts in `TRUST_PROXY`.
- **Attack:** a free Cloudflare Worker fetches www.alt-ego.org with `X-Forwarded-For: <random>`. The chain reaching Node is `<random>, 2a06:98c0:3600::103, 172.71.x, 10.x`. Express walks right to left: 10.x is trusted, 172.71.x is trusted, and the Worker IP is trusted too, so `req.ip` = `<random>`. That's a fresh bucket on every request for every IP floor.
- **Proof:** the repo's own `proxy-addr` and `express/lib/utils.compileTrust`, offline, with socket 10.1.2.3:

| XFF | hops=3 | CIDR (as proposed) | CIDR minus `2a06:98c0::/29` |
|---|---|---|---|
| `81.107.0.110, 172.71.10.20` (normal) | 81.107.0.110 | 81.107.0.110 | 81.107.0.110 |
| `192.0.2.44, 2a06:98c0:3600::103, 172.71.10.20` (Worker, forged) | **192.0.2.44 (spoofed)** | **192.0.2.44 (spoofed)** | 2a06:98c0:3600::103 |

  Count-based hops=3 is ALSO spoofable this way, so the conclusion "don't count hops" stands. It's the trust list that needs the fix.
- **Required change:** (1) remove `2a06:98c0::/29` from `TRUST_PROXY`, but keep it in the `edge` BlockList for recognition. (2) In `clientIp`, return a dedicated `ip:cf-worker` key for that range, with the IP floors APPLIED. Don't return `EDGE`, because under the EDGE rule the floors are skipped, and every Worker on the internet would then skip every IP floor. (3) Add the Worker row above to the helper's unit test. (4) At the P1-1 Neon check, confirm that no legitimate Render/Cloudflare hop comes from `2a06:98c0::/29`. If one does, all IPv6 traffic would collapse into the cf-worker bucket, which fails shared and can't be spoofed.
- **Ledger line (for Kenneth to paste):** `2026-10-12 | alt-ego | A CIDR trust list built from Cloudflare's published ranges also trusts Cloudflare Workers egress (2a06:98c0:3600::103), and Cloudflare appends to a client-set XFF, so any Worker can forge req.ip. Exclude the Workers range from trust and give it its own floored bucket. | ANVIL addendum to audits/2026-10-12-altego-campus-nat-limiters.md`
