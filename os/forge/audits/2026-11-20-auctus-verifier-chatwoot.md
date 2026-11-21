---
agent: ultron
mode: audit
surface: other
date: 2026-11-20
scope: Vendor gate for mailbox-verifier egress (ZeroBounce, NeverBounce, MillionVerifier, Hunter) plus the wrapper spec, and a Chatwoot supply-chain/licence audit for client deployment. Research-only, web + local read; nothing installed, cloned, signed up or sent.
verifier-verdicts: zerobounce=SHIP(conditional) millionverifier=NO hunter=NO neverbounce=NO
chatwoot-verdicts: this-box=NO client-box-ce-pinned=SHIP(conditional) auctus-multi-client=NO ee-without-licence=NO
p0_count: 0
p1_count: 4
p2_count: 6
p3_count: 4
vision_topics: 2
top_finding: The send gate still treats provenance as deliverability: 144 of 153 sidecar emails read confidence "verified", meaning "read on a page", and nothing proves the mailbox exists. The KILLSWITCH file is the only deliverability control between that and the next 71% bounce run.
---

# Auctus: mailbox-verifier vendors + Chatwoot -- security audit -- 2026-11-20

Routed by TORQUE (os/auctus/routed/2026-11-20-ultron-verifier-chatwoot.md) via ANVIL, on Kenneth's "move forward with these". That yes covers verifier egress **subject to this SHIP**. Nothing in this audit touched a vendor account, sent an address anywhere, installed or cloned anything. All vendor pages were read anonymously on **2026-11-20 ET** (04:40 to 04:57 UTC on 11-21); "fetched" below means that window.

## Scope

**In:**
- The four verifier vendors' own privacy policy, terms, DPA, sub-processor list, security/certification pages and API docs.
- The local seams the verifier would plug into: `bin/outbound/send_gate.py` (provenance read, `check_message`), `areas/auctus/enrich/channels.json` (shape and counts only, no values printed), `bin/enrich/record_email.py`, `bin/outbound/KILLSWITCH`, `areas/auctus/cruise/suppression.txt` (parse check only), and the DPAPI key pattern in `os/forge/apify/apify_run.py`.
- For Chatwoot, at tag `v4.20.1` (released 2026-11-20):
  - files read over HTTPS from raw.githubusercontent.com: `LICENSE`, `enterprise/LICENSE`, `lib/chatwoot_app.rb`, `lib/chatwoot_hub.rb`, `.env.example`, `docker-compose.production.yaml`, `docker/Dockerfile`, `config/initializers/rack_attack.rb`, the Docker publish workflows, `Gemfile`, `package.json`, `db/schema.rb` and the notification/onboarding code;
  - GitHub's published security advisories;
  - Docker Hub tag metadata;
  - the vendor's self-host requirements page.

**Out:** Chatwoot Cloud (the hosted SaaS) and its DPA; a dependency CVE scan of Chatwoot (no install); any live API call to a verifier (the brief forbids test lookups); pricing (not verified, see Not checked).

## Threat model

1. **A vendor turning our prospect list into its product.** A verifier that pools, caches or "contributes" submitted addresses makes Kenneth's hand-built Tri-State list part of a data broker's index. It can then be resold to competitors or re-enriched back to the prospect's inbox as somebody else's lead. This is the main threat for this decision, and it is a business-model risk, not a breach.
2. **A long sub-processor chain.** Every hop that sees the address (proxy networks, hosting resellers, LLM vendors) adds a breach surface and puts it where Kenneth can't see. For Class A, an LLM hop outside Anthropic is the line the council already drew.
3. **Our own pipeline fabricating "verified".** The 10-20 sends bounced at 71% because a label that meant "found on a page" was read as "mailbox exists". The verifier only helps if the gate requires evidence that a hand-typed label can't satisfy. On a three-week-old Workspace domain, the next bad run risks suspension of kenneth@auctussystemsops.com.
4. **For Chatwoot, the client's end customers.** A help desk Auctus deploys holds the client's customers' messages, names, phones and emails. The risks are the defaults that phone home, a public widget, and a fast-moving Rails app with a SQL-injection history that Auctus would be on the hook to patch.

---

## Part 1 -- Mailbox verifiers

### Ranking

| Rank | Vendor | Verdict | One-line reason |
|---|---|---|---|
| 1 | **ZeroBounce** | **SHIP, conditional** | Narrowest validation data path (own colocation, no proxy networks, no LLM on validation data outside support tickets). SOC 2, ISO 27001:2022, DPF. A signed US DPA lets Kenneth's written instruction override the ToS cache grant. Two defaults must be switched off: Verify+ and the result cache. |
| 2 | MillionVerifier | **NO** | The best contract text of the four (no own-purpose use, no reputation database, 7-day cache, no training), undercut by its documented data path: 16 named recipients of customer personal data, including 4 commercial proxy networks and OpenAI and Gemini. |
| 3 | Hunter | **NO** | It is a reseller hop. Its own sub-processor list sends verification data to **both** ZeroBounce and MillionVerifier, plus three hosts. It keeps 3 months of verification history at a company whose product is an email database. |
| 4 | NeverBounce | **NO** | ZoomInfo-owned. Its first-party pages refuse anonymous reads (403), and its terms, as indexed, grant a data-contribution licence to "supplement NeverBounce's or its affiliates' databases". That licence is on by default, and opting out is not retroactive. |

MillionVerifier ranks above Hunter because Hunter's documented path includes MillionVerifier, so Hunter carries at least MillionVerifier's risk plus its own.

### Comparison on the six criteria

| Criterion | ZeroBounce | MillionVerifier | Hunter | NeverBounce |
|---|---|---|---|---|
| Retention / deletion | Uploaded files encrypted, 30 days, manual delete anytime (privacy policy 2026-06-30; ToU §4). API-call retention not stated: **UNVERIFIED**. | Files 30 days (DPA §8.1); operational cache up to 7 days (DPA §2.6); backups until cycled. | "Email search and verification history: 3 months" (privacy policy 2026-04-13). DPA: delete or return on termination, no fixed period. | 90 days per its help page (search excerpt only; page 403): **UNVERIFIED first-hand**. |
| Sub-processors on validation data | Cloudflare (logs addresses only on abuse), AWS (files, region chosen by customer), Google and Anthropic (support tickets only); own colo at DigitalRealty/Equinix NYC and M247 Frankfurt. | 16 receive customer personal data: Anthropic, OpenAI, Gemini; proxies Webshare, ProxyScrape, Byteful, GloryCloud (a Hong Kong entity); 8 hosts across India, Canada, the US, Germany and Sweden; RackForest; Cloudflare. | ZeroBounce, MillionVerifier, DigitalOcean, Gandi, OVH (sub-processor page, 2026-11-10). | **UNVERIFIED** (page 403). |
| Resold / pooled / trained / enriched | ToU §4 "Provider may cache and store results"; opt-out via "Help Make ZeroBounce Better". Its FAQ says "ZeroBounce never stores your email data", which contradicts that. `global_suppression` sub-status and the Activity Data product imply a cross-customer per-address dataset. No training statement on validation data. | DPA §2.6: "will not use or disclose Customer Personal Data for its own purposes"; will not "contribute it to, or use it to build or enrich a persistent reputation database"; cache "not used for model training". | DPA §2.5: "shall not retain, use or disclose any personal information provided by Customer" beyond the Services. The privacy policy is silent on whether verifier inputs feed its database. | Terms (search-index excerpt): "may use this information for its own purposes, including supplementing NeverBounce's or its affiliates' databases"; opt-out in settings, not retroactive. |
| DPA | US DPA PDF, last revised 2025-08-15. §4.2 "never process ... inconsistent with the Data Controller's documented instructions"; §15.1 the DPA prevails over the ToS; §14.1 effective when signed; §10.1 10-day sub-processor notice. EU/UK DPAs also published. | Yes, published 2026-10-19 (3 prior versions in 2026); NZ adequacy. | Yes, 2026-11-10; SCCs; 14-day notice, 7-day objection window. | **UNVERIFIED**. |
| API key handling | Multiple named keys plus a non-deletable Master key; per-key IP/range allowlist; regenerate/rotate (keys-management doc). Validate accepts POST since 2026-09-03; batch is a JSON POST body. So the key and address can stay out of URLs. | GET only, documented with `?api=KEY&email=...`, so the key and address sit in a URL at every hop, including its proxy chain. Multiple keys, allowlist and rotation: not documented. | Not evaluated (NO on the data path). | Not evaluated. |
| Probe method | SMTP handshake from ZeroBounce's own IPs, never our domain. **But Verify+ "send[s] an email to check for bounces"**, a real message to the prospect, and per-call `verify_plus=true` "overrides the account settings". | SMTP via its listed proxy providers; never our domain. | Via ZeroBounce or MillionVerifier. | **UNVERIFIED**. |
| Attestations | SOC 2 (effective 2021-07-09); SOC 2 + HIPAA Type 2 exam (2023-08); ISO/IEC 27001:2022, A-LIGN cert ISMS-ZE-072825, valid to 2028-07-28; DPF since 2017; pentest by Bit Sentinel. | None found: **UNVERIFIED**. | Not checked. | Not checked. |

### ZeroBounce: SHIP, conditional

**Evidence (all fetched 2026-11-20):**

- **Privacy policy** (https://www.zerobounce.net/privacy-policy/, "Last updated: June 30, 2026").
  - Uploads "may be stored encrypted with a password for a period of thirty (30) days".
  - "ZeroBounce may cache and store results generated through the Services; customers may elect to opt-out by disabling the cache ... 'Help Make ZeroBounce Better'".
  - It processes in the EU by default, or in the US when the customer uses the US API server.
  - The "share ... with its third party partners to market" sentence covers **account-holder** data, not list subjects.
- **Terms of Use** (https://www.zerobounce.net/terms-of-use, contracting entity Hertza L.L.C.).
  - §4 says "Customer Validation Data is Customer's proprietary and confidential information ... will not be accessed, used or disclosed by Provider except for the limited purposes expressly noted herein", but also "Customer agrees that Provider may cache and store results".
  - §2 bars customers from "knowingly us[ing] the ZeroBounce Hosted Service ... to send unsolicited email, including ... promotions" (see P3-1).
  - Credits are prepaid and "final and non-refundable".
- **US DPA** (`/docs/assets_next/docs/assets/zb_data_processing_agreement-18-08-25_US.pdf`, "Last revised: August 15, 2025").
  - The processing purposes (§3.1.1) include "removal of known email complainers, abusers and spam traps". That confirms a vendor-side cross-customer list exists.
  - §4.2 and §15.1 are quoted in the comparison table above.
- **Sub-processor page** (https://www.zerobounce.net/docs/about-zerobounce/subprocessors-and-service-providers, undated).
  - The validation-process table lists only Cloudflare, AWS, Google (support) and Anthropic ("support tickets and related API logs ... abuse investigations").
  - Infrastructure providers are listed as exchanging "none".
- **API**
  - Endpoints: `api-us.zerobounce.net` ("validations and other interactions only occur within the United States"), `api-eu.zerobounce.net`, and `api.zerobounce.net` (currently EU).
  - `/v2/validatebatch` is a JSON POST with `verify_plus` and `activity_data` flags.
  - The API "will never consume a credit for any unknown result".
  - The rate limit is 80,000 requests per 10 seconds.
  - The batch endpoint is sized for 200 addresses ("greater than 200 at a time ... use our Bulk File Management Endpoints").
- **Verify+** (`/docs/email-list-validation/verify-plus`): "During validation, we send an email to check for bounces". It is set in Account Help; the per-call flag overrides the account setting.
- **Certifications page**: see the table.

**Why SHIP:**
- It has the smallest set of hands on the addresses.
- It has the strongest independent attestations.
- It has US-only processing on request.
- It has a POST API that keeps PII and the key out of URLs.
- It has a DPA that, once signed, ranks Kenneth's written instructions above the ToS cache grant.

**Conditions.** The SHIP holds only with all six; any one missing means NO.
1. Calls go only to `https://api-us.zerobounce.net/v2/validatebatch` (and `/v2/getcredits`), as POST bodies. File upload, the web uploader and the integrations are never used. That removes the 30-day file store from scope.
2. Every request carries `"verify_plus": false` **and** Kenneth sets Account Help -> Verify+ -> **Disable** (P1-2).
3. Every request carries `"activity_data": false`, and `/v2/activity` is never called.
4. Kenneth turns **off** "Help Make ZeroBounce Better" and signs the US DPA, keeping a dated written instruction that Validation Data is not to be cached or stored beyond processing (P2-1).
5. A dedicated, named, non-Master API key, stored DPAPI-wrapped and never printed or placed in a URL. Auto-recharge is OFF, so prepaid credits are the hard spend ceiling.
6. The wrapper below ships with its evidence gate, and Ultron gates the wrapper's bytes before its first live call. A SHIP on the vendor is not a SHIP on code that doesn't exist yet.

### MillionVerifier: NO

Evidence:
- **DPA** (https://www.millionverifier.com/policies/data-processing-agreement/, "Published: 19 October 2026"): §2.6, §6.1-6.3, §7.1-7.3 and §8.1 as quoted in the table.
- **Privacy policy** (https://www.millionverifier.com/privacy-policy, published 2026-10-19). The controller is Southern Vector Limited, Christchurch, NZ.
- **Sub-processor page** (https://www.millionverifier.com/service-providers-recipients-and-subprocessors/, "Last updated: 19 October 2026").
  - It names Anthropic, OpenAI and Gemini as sub-processors "when Southern Vector processes Customer Personal Data on behalf of a Customer", for "investigating and resolving complaints, service issues and customer enquiries, troubleshooting, and internal analysis/business workflows". The data includes "email addresses and other Personal Data contained in customer-provided datasets".
  - It names four proxy providers whose role covers "Customer Personal Data transmitted through the proxy service".
- **API** (https://developer.millionverifier.com/, v3.1.0): single checks are `GET /api/v3?api=KEY&email=...`.

The contract says the right things. The data path says the address set crosses four commercial proxy networks, one contracted through a Hong Kong entity, and may reach OpenAI and Gemini for "internal analysis/business workflows". For Class A prospect PII, a non-Anthropic LLM hop the DPA expressly permits is the same line §8 draws for model routing. A GET-only API with the key in the query string makes every proxy hop a key-and-address log. No attestation was found.

### Hunter: NO

Evidence:
- **Sub-processors** (https://hunter.io/subprocessors, "Last updated: November 10, 2026"):
  - "Hertza L.L.C (Zerobounce) ... Hunter Users' email verification data ... Email verification provider ... USA";
  - "GBD Consulting and Services Private limited company (MillionVerifier) ... Hungary";
  - Digital Ocean, Gandi and OVH SAS, each for "Hunter Users' email verification data".
- **Privacy policy** (https://hunter.io/privacy-policy, "Last updated: April 13, 2026"):
  - "Email search and verification history: 3 months";
  - "When a Hunter User searches for a domain that we don't have in our database, we add it to our database";
  - whether verifier inputs feed that database: not addressed.
- **DPA** (https://hunter.io/data-processing-agreement, 2026-11-10): §2.5, §4.1-4.3, §6.1, §12.4.

Hunter adds a company in front of both other candidates. It routes the address to ZeroBounce and MillionVerifier, plus three hosts, and keeps three months of history at a business built on an email index. Everything it offers here, the direct ZeroBounce path offers with fewer hands.

### NeverBounce: NO

Evidence:
- Every first-party URL returned HTTP 403 to both WebFetch and a plain curl on 2026-11-20: `/terms`, `/privacy-policy`, `/help/getting-started/does-neverbounce-store-or-share-my-data` and `/neverbounce-and-zoominfo`. I did not try to get around the block.
- The secondary evidence is a search-index excerpt of neverbounce.com/terms (WebSearch, 2026-11-20). It carries the data-contribution licence quoted in the table. It also says use "without opting out of the data contribution" grants the licence, and that previously contributed data stays in use after opt-out.
- Ownership: DiscoverOrg (now ZoomInfo) acquired NeverBounce in March 2019, per mergr.com and press coverage; it trades as "NeverBounce, Powered by ZoomInfo".

Either fact alone is disqualifying. I can't verify the vendor's own terms, and the terms as indexed give an affiliate data broker the address list by default.

### Minimal wrapper spec

It is built by forge (the same lane shape as `os/forge/apify/`) and installed only on a pinned Ultron SHIP of its bytes. The send-gate change is TORQUE's.

**Files**
- `os/forge/verifier/zb_run.py`: the stdlib-only runner (urllib, json, hashlib, ctypes for DPAPI), plus `test_zb_run.py`.
- `install.py` copies the runner read-only to `%LOCALAPPDATA%\jarvis\verifier\app\` only when an Ultron audit's `verifier-verdict: SHIP` pins its sha256, exactly as `os/forge/apify/install.py` does.

**Key handling (the apify pattern, verbatim in spirit)**
- `set-key` is TTY only. Kenneth pastes the key; it is stored with `CryptProtectData`, entropy `b"jarvis-zerobounce-key-v1"`, at `%LOCALAPPDATA%\jarvis\verifier\key.dpapi` via tmp + `os.replace`.
- There is no env-var key, no `.env`, and no key in argv, logs, URLs or exceptions.
- `check` refuses if the key is the account Master key. If the dashboard naming can't be read through the API, this is a documented manual attestation, logged as UNVERIFIED.

**Queue (what may leave the box)**
- The runner builds its own queue and never takes a typed address.
- It imports `send_gate.load_verified_recipients("auctus")` and `load_suppression()`, so it only ever sends an address the gate could otherwise send.
- It drops the following before egress:
  - suppressed addresses;
  - role local parts (`ROLE_LOCALPARTS`);
  - placeholder tokens;
  - addresses that already have fresh evidence;
  - addresses checked in the last 14 days with a terminal result.
- Only the bare address goes out: no name, company, notes or `ip_address`.

**Network**
- Host allowlist `{api-us.zerobounce.net}`, path allowlist `{/v2/validatebatch, /v2/getcredits}`, HTTPS with the default verified context.
- `ProxyHandler({})` so env proxies are ignored; redirects raise; timeout 90 s (the batch can take 70 s).
- At most 200 addresses per call (one batch).
- Request body:
  `{"api_key": K, "email_batch": [{"email_address": a}...], "verify_plus": false, "activity_data": false, "timeout": 60}`.
- `getcredits` goes by POST if accepted; if only GET works, it is acceptable for this one call, because it carries the key but no PII (UNVERIFIED which).
- Each returned record must echo an `address` we sent (case-insensitive). Anything else is dropped and logged.

**Spend caps (exit 3 on a hit, before any network call that spends)**
- Per run: at most 200 addresses (1 batch).
- Per month: at most 1,000 credits, counted from the runner's own ledger. `unknown` results are counted even though ZeroBounce doesn't charge them.
- Dollars: `config.json` carries `usd_per_credit` copied from Kenneth's purchase receipt. The runner refuses if the month-to-date total plus the run would exceed `usd_monthly_cap` (default $10) or the run exceeds `usd_per_run_cap` (default $3).
- Vendor-side ceiling: prepaid credits with auto-recharge off. The runner also refuses if `getcredits` shows a balance below the run size.

**Evidence written to the bosch sidecar**

The runner owns exactly one subkey, `leads[<id>].channels.email.deliverability`, and never touches `value`, `confidence` or `method`. A sketch of the record:

```json
"deliverability": {
  "verifier": "zerobounce",
  "endpoint": "api-us.zerobounce.net/v2/validatebatch",
  "address": "<exact lowercased address that was checked>",
  "status": "valid",
  "sub_status": "",
  "mx_found": "true",
  "free_email": false,
  "verify_plus": false,
  "checked_at": "2026-11-21T14:03:12Z",
  "run_id": "zb-20261121T140300Z-7f3a",
  "raw_sha256": "<sha256 of this address's raw response record>"
}
```

Write discipline:
- It refuses to write if the sidecar's current `channels.email.value` differs from `address`.
- It writes UTF-8 without BOM (per the sidecar's own `_note`), via tmp + `os.replace`.
- It holds an O_EXCL lock file `areas/auctus/enrich/.channels.lock`. `record_email.py` must take the same lock, or a concurrent bosch write loses one of the two updates.
- The raw response and an append-only, hash-chained ledger line go to `%LOCALAPPDATA%\jarvis\verifier\runs\<run_id>.json` and `ledger.jsonl`, **outside the repo**, so the auto-commit hook never puts vendor responses into git history.

**Verbs:** `set-key`, `check` (no spend), `plan --limit N` (no network; prints lead ids and counts, not addresses), `run --limit N`, `ledger`. Exit codes: 0 ok, 2 refused by policy, 3 cap hit, 4 not configured (the apify convention).

**Send gate (`bin/outbound/send_gate.py`, TORQUE)**
- Add a `load_deliverability()` that reads the sidecar's `deliverability` blocks and the runner's `ledger.jsonl`.
- `check_message` appends a DENY reason unless the evidence for `to` is fresh (the definition follows).
- This applies to **both** provenance paths: dyno-routed `deals.json` addresses and sidecar addresses. Evidence is keyed by address, wherever the address came from.
- An unreadable ledger or sidecar is a DENY (the gate's existing fail-closed rule).
- `status` prints the count of fresh-evidence addresses.
- Tests, each failing on today's code:
  - missing evidence;
  - stale evidence;
  - evidence for a different address;
  - a `catch-all` result;
  - an `unknown` result;
  - a non-empty `sub_status`;
  - future-dated evidence;
  - a hand-written block absent from the ledger;
  - and the one pass: valid, fresh and ledgered.
- Recommended, TORQUE's call: promote the role-mailbox warning to a deny for cold email. That matches dyno's own spec. 4 of the 5 bounces of 10-20 were role boxes.

**Honest limit:** the ledger cross-check is a fabrication tripwire, not a security boundary. Any process running as Kenneth can write both files, and DPAPI doesn't separate same-user processes. It stops an agent from "helpfully" typing `status: valid` into the sidecar. It does not stop a deliberate same-user forger. Word it that way in the README.

### What "fresh" means

Evidence for recipient `to` is fresh only if **all** of these hold at authorize time:
1. `verifier == "zerobounce"` and `endpoint` is the allowlisted US batch endpoint.
2. `address` equals `to` exactly (lowercased).
3. `status == "valid"` and `sub_status == ""`. `catch-all`, `unknown`, `invalid`, `spamtrap`, `abuse` and `do_not_mail`, and every non-empty sub-status, fail.
   - ZeroBounce's own doc says catch-all is "Impossible to validate without sending a real email and waiting for a bounce"; those leads route to phone or LinkedIn.
   - `unknown` gets one batch retry after 24 h, then fails.
4. `checked_at` is no more than **14 days** before the authorize time and no more than 5 minutes in the future.
5. `checked_at` is not earlier than the email entry's `harvested_on`. The address must not have been re-harvested after the check.
6. `run_id` and `raw_sha256` are present in `ledger.jsonl`.
7. The address is not on `suppression.txt`. Suppression wins over any evidence.

Fourteen days is a judgment call, not a measured decay rate. It is short enough that a mailbox deletion or job change between check and send is unlikely, and long enough to verify a weekly batch once. Tune it after the first 100 sends with bounce data.

---

## Part 2 -- Chatwoot (chatwoot/chatwoot @ v4.20.1)

### Licence line (MIT core vs `enterprise/`)

- **`LICENSE`:** "Copyright (c) 2017-2026 Chatwoot Inc." Content under `enterprise/` is licensed under `enterprise/LICENSE`; content outside it is "MIT Expat"; third-party components keep their own licences.
- **`enterprise/LICENSE`:**
  - production use is allowed only under the Enterprise Terms with "a valid Enterprise License" covering the seat count;
  - "you may copy and modify the Software for development and testing purposes, without requiring a subscription";
  - modifications can only be used with a valid subscription;
  - copying, distributing, sublicensing or selling is forbidden.
- **The load mechanics are what matter.** `ChatwootApp.enterprise?` returns `root.join('enterprise').exist?` unless `DISABLE_ENTERPRISE` is set. Enterprise modules are then `prepend_mod_with`-ed into core classes (`config/initializers/01_inject_enterprise_edition_module.rb`, GitLab's pattern).
  - So a plain clone, or the default `chatwoot/chatwoot:vX` image (`publish_ee_docker.yml` sets `CW_EDITION="ee"`, and the Dockerfile never removes `enterprise/`), **runs enterprise code in production**, even on the "community" plan where features are gated.
  - That is the licence exposure (P1-4).
- **The clean path is the official FOSS image.** `publish_foss_docker.yml` runs `rm -rf enterprise` and `rm -rf spec/enterprise`, sets `CW_EDITION="ce"` and tags `-ce`.
  - Pin: `chatwoot/chatwoot:v4.20.1-ce@sha256:5c88eb71134268cb702ae902bb399a239175c4dc24b3f0c6d6b3a2533a377e43` (manifest list; amd64 `sha256:a195245e...cf321`, arm64 `sha256:5d2a0b02...31ef9`, pushed 2026-11-20 08:42 UTC).
- **What a client deployment may use:** everything in the `-ce` image, under MIT. Not Captain (the AI agent), SAML, or the other `enterprise/` features, unless the client or Auctus buys an Enterprise licence for the seats.
- **Gotcha:** `ENV.fetch('DISABLE_ENTERPRISE', false)` is truthy for any set value, including the string `"false"`. Use the `-ce` image rather than the env var (P3-4).

### Self-host footprint: this box vs a client box

- **Vendor floor** (developers.chatwoot.com self-hosted requirements, fetched 2026-11-20):
  - "4GB RAM is the required minimum";
  - "4 cores is the recommended minimum" (up to 10,000 conversations a day);
  - PostgreSQL "at least 5-10 GB";
  - Redis from 100 MB;
  - Sidekiq "can use 1GB+ of memory on a very active server".
  - The page still names Ubuntu 20.04, which is past standard support; use a current LTS.
- **This box, measured 2026-11-20 ~23:55 ET:** 5.32 GB physical free of 15.45 GB, but commit is 21.40 / 24.60 GB (87%), which leaves 3.2 GB against a 4 GB floor before Docker/WSL overhead. JARVIS memory records WSL Docker on this box SIGBUSing when C: fills, and my own note has C: at 0.756 GB free on 11-15. It would also put a client's customer conversations on Kenneth's personal machine. **NO.**
- **Client box:** a client-owned VPS or server with at least 4 vCPU, 8 GB RAM and 40 GB disk. That gives headroom over the 4 GB floor for Postgres, Redis, Rails and Sidekiq in one compose, plus backups.

### Data residency for client conversations

Conversations, contacts and attachments live in the client's Postgres (`pgvector/pgvector:pg16`), Redis and the `storage_data` volume (`ACTIVE_STORAGE_SERVICE=local` by default). These are the paths by which data leaves the box:

| Path | Default | What leaves | Evidence | Fix |
|---|---|---|---|---|
| **Mobile push relay** | **ON** (`ENABLE_PUSH_RELAY_SERVER` defaults true) | Notification title **and body = message text** (`push_message_body` -> `message_body(conversation.messages...)`), to `hub.2.chatwoot.com/send_push` | `push_notification_service.rb:102-115`, `notification.rb:117-128` | `ENABLE_PUSH_RELAY_SERVER=false`; use own FCM credentials or no mobile push (P1-3) |
| **Gravatar** | **ON** unless `DISABLE_GRAVATAR` | MD5 of every contact email, to gravatar.com | `avatar_from_gravatar_job.rb` | `DISABLE_GRAVATAR=true` (P2-3) |
| **Daily hub ping** | **ON**, hard-coded URL, no switch | Install UUID, version, `FRONTEND_URL` host, edition; account/user/inbox/conversation/message counts unless `DISABLE_TELEMETRY` | `chatwoot_hub.rb` `sync_with_hub`; `schedule.yml` daily 00:00 UTC | `DISABLE_TELEMETRY=true` + egress-deny `hub.2.chatwoot.com` at the client firewall (P2-4) |
| Onboarding "subscribe to updates" | Opt-in checkbox | Admin's company, name, email, to the hub | `onboarding_controller.rb:31-37` | Leave it unchecked |
| Channels | Per channel chosen | WhatsApp/Facebook/Instagram -> Meta; SMS -> Twilio etc.; email -> the client's mail provider | n/a | Client's choice; Meta processes WhatsApp Cloud API traffic |
| AI | Captain is `enterprise/` (paid on self-host); CE gems `ruby-openai`, `ai-agents`, `ruby_llm` dormant without keys | Conversation text to OpenAI by default; endpoint configurable (`CAPTAIN_OPEN_AI_ENDPOINT`) | `.env.example:339-341`, `Gemfile:204-207` | Off. Any LLM on client conversations is Class A, so it's a council call |
| APM / S3 | Off | Errors/traces/files | `.env.example` | Leave off, or use the client's own accounts |

### Auth surface

- **Agents:** `devise_token_auth` plus `devise-two-factor` (MFA exists; enforce it for every agent). Account sign-up is disabled by default (`ENABLE_ACCOUNT_SIGNUP=false`); keep it that way.
- **Super admin:** `/super_admin` lives on the same origin, with rack-attack throttles of 5 per 5 minutes per IP and 5 per 15 minutes per email (`rack_attack.rb:151-164`). Restrict `/super_admin` to the operator's IP at the reverse proxy.
- **API:** per-user API access tokens (long-lived, user-scoped) and platform-app tokens (super-admin-issued, powerful). Inventory them and rotate on staff exit.
- **Widget:** a public `website_token` by design. Identity validation is optional and **`hmac_mandatory` defaults to false** (`db/schema.rb:790`). If the client's site calls `setUser`, a visitor can claim another contact's identifier, which is what Chatwoot says identity validation exists to "disallow" (P2-5). What that exposes of prior conversations I did not verify.
- **Template defaults to fix:**
  - `FORCE_SSL=false`;
  - `SECRET_KEY_BASE=replace_with_lengthy_secure_hex`;
  - blank `POSTGRES_PASSWORD` and `REDIS_PASSWORD`;
  - `FRONTEND_URL=http://0.0.0.0:3000`.
  - The official compose correctly binds 3000, 5432 and 6379 to `127.0.0.1`; front it with TLS.

### Dependency and supply-chain risk

- **Project health:** 40,268 stars; pushed 2026-11-20; release cadence days, not months (v4.20.0 on 11-18, v4.20.1 on 11-20). SECURITY.md supports **"latest" only**, so a client deployment needs a patch obligation, not a one-time install.
- **Advisory history** (GitHub security advisories, fetched 2026-11-20):
  - GHSA-g8f9-hh83-rcq9: **critical**, blind SQL injection in conversation/contact filters, fixed 3.16.0 (2025-01);
  - GHSA-9pgm-75gg-6948: **high**, SQL injection in the same filter API via custom attribute, fixed 4.11.2 (2026-05);
  - GHSA-8qxm-4p4p-cfhm: medium, pre-account takeover via OAuth, fixed 4.13.0 (2026-05);
  - GHSA-x288-jh8j-348c: medium, cross-account resource transfer via `account_id` (2026-07).
  - The same filter API took two injection bugs in 16 months, and the account boundary has been crossed once.
- **Dependencies:** 149 Gemfile lines (mostly `>=` ranges), 79 npm dependencies plus 37 dev. `Gemfile.lock` and `pnpm-lock.yaml` are both present at the tag, so the image build is lockfile-pinned. The Dockerfile pins base images by tag, not digest (`node:24.22.1-alpine`, `ruby:3.4.13-alpine3.23`). The official production compose floats `chatwoot/chatwoot:latest`, `redis:alpine` and `pgvector/pgvector:pg16` (P3-2). I ran no CVE scan (no install).

### Verdict per deployment shape

| Shape | Verdict | Why |
|---|---|---|
| On this box (JARVIS host) | **NO** | 3.2 GB commit headroom vs a 4 GB floor before Docker; WSL SIGBUS history; client data on a personal machine. |
| Client-owned box or VPS, `v4.20.1-ce` pinned by digest, one install per client | **SHIP, conditional** | Conditions follow this table. |
| One Auctus-hosted instance, many client accounts | **NO** | A cross-account advisory (GHSA-x288) in 2026, and Auctus becomes processor of every client's customer conversations on one blast radius. One install per client. |
| Default EE image or a clone, or Captain/SAML without an Enterprise licence | **NO** | Enterprise code in production without a licence (P1-4). With a licence, Captain is still a Class A council call. |
| Chatwoot Cloud (SaaS) | Not audited | Out of scope; Chatwoot Inc. would be the processor. |

**Conditions on the client-box SHIP:**
1. Use the `-ce` image by digest.
2. Set `ENABLE_PUSH_RELAY_SERVER=false`, `DISABLE_GRAVATAR=true` and `DISABLE_TELEMETRY=true`, and egress-deny `hub.2.chatwoot.com`.
3. Use a real `SECRET_KEY_BASE` and real Postgres/Redis passwords; set `FORCE_SSL=true` behind TLS.
4. Enforce MFA for every agent; restrict `/super_admin` by IP.
5. Enforce `hmac_mandatory` on any widget that identifies users.
6. Agree a written patch SLA with the client before go-live: a security release applied within 72 hours.
7. Agree the client's backup and retention policy before go-live.
8. Ultron re-gates the actual compose and env before the first real conversation.

---

## Findings

### P0 -- fix before next deploy

None. Nothing audited is live: KILLSWITCH is present (written 2026-10-27), no verifier exists, and no Chatwoot is installed.

### P1 -- fix this week

#### [P1-1] The send gate accepts provenance as deliverability
- **Where:** `bin/outbound/send_gate.py:176-235` (`load_verified_recipients`), `:390` (`check_message`); `areas/auctus/enrich/channels.json`.
- **What:**
  - An address passes provenance if dyno routed it with `checks.email == "pass"` or the sidecar holds it at `confidence == "verified"`.
  - 144 of the sidecar's 153 email entries are `verified`, and every `method` string describes where the address was printed on a page.
  - `record_email.py` defines `verified` as "READ on that source page".
  - Nothing anywhere proves the mailbox exists. That is the 10-27 root cause (os/auctus/2026-10-27-bounce-kill.md), and it is still in code.
- **Why it matters:** live mode also needs `--live` and `AUCTUS_ALLOW_SEND=1`, but those are invocation switches. The only *deliverability* control is one file, `KILLSWITCH`. Delete it and the gate authorizes the same class of address that bounced at 71%, on a domain young enough to be suspended for it.
- **Fix:** the evidence gate in "Minimal wrapper spec" and "What fresh means": a DENY in `check_message` without fresh, ledgered ZeroBounce evidence, with the eight tests listed. TORQUE builds it; KILLSWITCH stays until it lands and a verified queue exists.
- **Effort:** S (gate) + M (runner).

#### [P1-2] ZeroBounce Verify+ sends a real email to the prospect
- **Where:** ZeroBounce Verify+ doc; the `/v2/validate` and `/v2/validatebatch` `verify_plus` parameter.
- **What:** "During validation, we send an email to check for bounces." The per-call flag "overrides the account settings", and the account default is UNVERIFIED.
- **Why it matters:** an unannounced vendor email lands in a prospect's inbox before Kenneth's first touch. It breaks the brief's "never sends" requirement and burns the first impression, even though it doesn't come from our domain.
- **Fix:** the runner hard-codes `"verify_plus": false` on every request, and a test fails if the key is absent or truthy. Kenneth sets Account Help -> Verify+ -> Disable.
- **Effort:** XS.

#### [P1-3] Chatwoot's default push relay ships client customers' message text to Chatwoot Inc.
- **Where:** `app/services/notification/push_notification_service.rb:102-115`, `app/models/notification.rb:117-128`, `.env.example:313`.
- **What:** with `ENABLE_PUSH_RELAY_SERVER` unset or true, every mobile (FCM) push is also POSTed to `hub.2.chatwoot.com/send_push`, carrying the notification body, which is the message text.
- **Why it matters:** a client deployment would leak its customers' conversations to a third party by default, with no notice to the client.
- **Fix:** `ENABLE_PUSH_RELAY_SERVER=false` in the client `.env`, plus egress-deny on the hub host.
- **Effort:** XS.

#### [P1-4] A stock Chatwoot clone or default image runs `enterprise/` code in production
- **Where:** `lib/chatwoot_app.rb` (`enterprise?`), `01_inject_enterprise_edition_module.rb`, `.github/workflows/publish_ee_docker.yml`.
- **What:** enterprise modules are prepended whenever the directory exists. Only the `-ce` image strips it.
- **Why it matters:** Auctus would be running source-available code in production at a paying client without the licence `enterprise/LICENSE` requires. That is a contract liability, not just a technicality.
- **Fix:** deploy `chatwoot/chatwoot:v4.20.1-ce@sha256:5c88eb71...a377e43` only; never `latest`, never the EE tag.
- **Effort:** XS.

### P2 -- fix this month

#### [P2-1] ZeroBounce result cache: contractual grant, opt-out, contradicted FAQ
- **Where:** ToU §4; privacy policy 2026-06-30; FAQ "Are My Emails Stored After Verification?".
- **What:** the ToU grants "may cache and store results"; the policy offers an opt-out ("Help Make ZeroBounce Better"); the FAQ says "never stores". What the cache holds, and whether it is reused across customers, is UNVERIFIED. `global_suppression` and Activity Data show a cross-customer per-address dataset exists.
- **Fix:**
  - Kenneth turns the toggle off at sign-up.
  - He e-signs the US DPA, which per §14.1 takes effect only when signed.
  - He keeps a dated written instruction ("do not cache or retain Validation Data beyond processing"). DPA §4.2 binds ZeroBounce to documented instructions, and §15.1 puts the DPA over the ToU.
  - Before the first run, he asks ZeroBounce support in writing what the cache stores. That is his account, and his send.
- **Effort:** XS.

#### [P2-2] Evidence forgery in the wrapper as specced
- **Where:** the `areas/auctus/enrich/channels.json` sidecar, which bosch writes.
- **What:** any agent that can write the sidecar could type a `deliverability` block. That is the 09-28 forgeable-`authorized.json` class again.
- **Fix:** the gate requires a matching `run_id` and `raw_sha256` in the runner's out-of-repo `ledger.jsonl`, and a test covers a hand-written block. It is documented as a tripwire against fabrication, not a same-user boundary.
- **Effort:** S.

#### [P2-3] Chatwoot sends a hash of every contact email to Gravatar by default
- **Where:** `app/jobs/avatar/avatar_from_gravatar_job.rb`.
- **What:** an unsalted MD5 of the contact email goes to gravatar.com. MD5 of an email is reversible against any address list.
- **Fix:** `DISABLE_GRAVATAR=true`.
- **Effort:** XS.

#### [P2-4] Chatwoot's daily hub ping cannot be switched off
- **Where:** `lib/chatwoot_hub.rb` `sync_with_hub`; `config/schedule.yml` (daily).
- **What:** the client hostname, install UUID, version and edition go to a hard-coded URL with no env override. `DISABLE_TELEMETRY` removes only the counts.
- **Fix:** `DISABLE_TELEMETRY=true` + a firewall egress deny on `hub.2.chatwoot.com`. Update checks then become a manual release-watch, which the patch SLA needs anyway.
- **Effort:** XS.

#### [P2-5] Chatwoot widget identity validation is off by default
- **Where:** `db/schema.rb:790` (`hmac_mandatory`, default false).
- **What:** without enforcement, a visitor can present another contact's identifier.
- **Fix:** enforce HMAC on every website inbox that calls `setUser`, and compute `identifier_hash` server-side on the client's site, never in the browser.
- **Effort:** S.

#### [P2-6] Chatwoot needs a patch obligation, not an install
- **Where:** SECURITY.md (latest only); four GHSAs including two SQL injections in the filter API.
- **What:** a deployment left on its install version will be on a vulnerable one within months, on the advisory history.
- **Fix:** a written 72-hour patch SLA for security releases. Watch the GitHub repo's releases and advisories; one install per client (no shared multi-account instance).
- **Effort:** S per client.

### P3 -- backlog

- **[P3-1] ZeroBounce ToU §2: "knowingly use ... to send unsolicited email, including ... promotions".**
  - That reads against a cold-outreach list, while the Anti-Abuse Policy qualifies it as "in violation of applicable law", which CAN-SPAM-compliant B2B email is not.
  - The risk is account termination with non-refundable credits, so it is a few dollars, not data.
  - Kenneth reads §2 and decides; buy the smallest pack.
- **[P3-2] Chatwoot's official compose floats `chatwoot:latest`, `redis:alpine` and `pgvector:pg16`.** Pin all three by digest in the client compose.
- **[P3-3] ZeroBounce key IP allowlist.** Per-key allowlisting exists. This box's egress IP is likely dynamic (campus or residential), so enable it only if the IP is stable; otherwise rely on a dedicated, rotatable key.
- **[P3-4] `DISABLE_ENTERPRISE` is truthy for any value, including `"false"`.** Prefer the `-ce` image to the env var.

## Not checked

- **Pricing for any vendor.** The brief's "$1-5 per 110 addresses" is TORQUE's figure, not mine. The wrapper takes `usd_per_credit` from Kenneth's receipt rather than trusting a number I didn't verify.
- **ZeroBounce:**
  - API single-call retention;
  - what the "Help Make ZeroBounce Better" cache actually stores;
  - the account default for Verify+;
  - whether `/v2/getcredits` accepts POST;
  - its Trust Center SOC 2 report (available on request only).
- **NeverBounce:** all first-party text (403). Its verdict rests on search-index excerpts and ownership records, labelled as such.
- **MillionVerifier:** attestations (none found); whether its single API accepts POST.
- **Hunter:** API key handling and attestations (moot after the NO).
- **Chatwoot:**
  - no CVE scan of `Gemfile.lock` or `pnpm-lock.yaml`;
  - I did not trace whether any CE code path calls an LLM without a configured key;
  - inbound channel webhook signature checks (Meta, Twilio);
  - what an impersonated widget identifier exposes of history;
  - Chatwoot Cloud's DPA.
- **Close-ritual deviations:** the caller restricted writes to this file and my MEMORY.md. So I did not append to `areas/learning/security-ledger.md` and did not fire `Send-AgentEscalate` for the four P1s. All four are pre-ship conditions on things not yet running. The ledger lines are below for ANVIL to apply.

### Ledger lines for ANVIL to append (`## Open risks`)

```
- 2026-11-20 | auctus (bin/outbound/send_gate.py) | provenance accepted as deliverability: sidecar confidence "verified" = read on a page (144/153), no mailbox evidence | open | P1; KILLSWITCH is the only control. Fix: fresh-ledgered-ZeroBounce-evidence DENY in check_message (os/forge/audits/2026-11-20-auctus-verifier-chatwoot.md)
- 2026-11-20 | auctus (mailbox verifier) | ZeroBounce Verify+ sends a real email to the prospect; per-call verify_plus overrides the account setting | open | P1 pre-ship; runner hard-codes verify_plus=false + account Disable
- 2026-11-20 | auctus (mailbox verifier) | ZeroBounce result cache: ToU section 4 grant vs "never stores" FAQ; contents/cross-customer reuse unverified | open | P2; opt out + signed US DPA instruction (sections 4.2/15.1)
- 2026-11-20 | auctus (Chatwoot client deploy) | default push relay sends message bodies to hub.2.chatwoot.com; stock image runs enterprise/ unlicensed; Gravatar MD5 of contact emails; unswitchable daily hub ping; widget hmac_mandatory=false | open | P1/P1/P2/P2/P2; v4.20.1-ce by digest + ENABLE_PUSH_RELAY_SERVER=false + DISABLE_GRAVATAR + DISABLE_TELEMETRY + hub egress deny + enforce HMAC
```

## For Vision (knowledge-gap topics)

- How to read a SaaS vendor's data chain before sending it PII: what governs when the privacy policy, ToS, DPA and FAQ disagree, how sub-processor lists reveal resellers (Hunter -> ZeroBounce + MillionVerifier), and what "we don't sell your data" does and does not cover (caches, "contribution" licences, affiliate databases).  [ultron other 2026-11-20 P2]
- Default egress in self-hosted open-core apps: how to inventory phone-home paths (telemetry pings, push relays, avatar lookups, update checks) and open-core licence loaders before deploying one for a client, using Chatwoot as the worked example.  [ultron other 2026-11-20 P1]

## Next pass

1. **Gate the wrapper's bytes once forge builds it:** `zb_run.py` + tests + `install.py` pin, and TORQUE's `send_gate.py` evidence diff. This is a separate SHIP; nothing goes live on this vendor verdict alone.
2. **Before the first Chatwoot client go-live:** re-gate the actual compose and `.env` on the client box, run a lockfile CVE scan, and spot-check egress with the hub host denied.
