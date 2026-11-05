---
agent: vision
query: Email sender authentication - SPF, DKIM, DMARC alignment and policy, ARC, and why a sending domain without p=reject is spoofable in Kenneth's name; what auto-send deliverability actually depends on
date: 2026-11-04
mode: concept
domain: networking
top_finding: auctussystemsops.com publishes DMARC p=none (live DNS 2026-11-04), so a forged From kenneth@ or portal@ fails DMARC while the domain asks receivers to take no action. The two known legitimate senders (Workspace and Resend) should already align by construction, so moving to reject is mostly blocked by one unknown sender (the newsletter send path) and by the fact that no code reads the rua reports. Separately, JARVIS's reply capture trusts the displayed From header and nothing else, which is open Ultron P2-4.
applies_to: [auctus, jarvis]
connects_to: [auctus-systems-and-ops, 2026-09-30-magic-link-passwordless-threat-model, 2026-10-13-webhook-signature-verification-hmac-raw-body-replay, 2026-06-16-public-key-crypto-signatures-vs-encryption-tls-handshake]
---

VERIFY: (1) Workspace sends and portal (Resend) notifications from auctussystemsops.com pass DKIM with `header.d=auctussystemsops.com`. This is inferred from DNS, and no message header was read. (2) The From address and DKIM domain used by The Bottleneck's manual send to the 176-address list. (3) At 10 sends a day, Google complaint signals (Postmaster Tools spam rate, FBL) produce no data Kenneth can see.

# Email sender authentication: SPF, DKIM, DMARC, ARC, and what auto-send deliverability depends on

## Mode
Concept. This is a technique Kenneth needs to own: his cold lane now auto-sends from his company's primary domain. The brief lands on live DNS and real code, not on the protocols in the abstract.

## Answer
SPF checks the envelope sender (SMTP MAIL FROM / HELO). DKIM checks a signature made by some domain `d=`. Neither one, alone, says anything about the `From:` header a human reads. DMARC is the only layer that ties the visible From domain to a passing SPF or DKIM result ("alignment") and tells receivers what to do when that tie fails. Its policy is `p=none`, `quarantine` or `reject`.

`auctussystemsops.com` today:

- SPF is `~all`.
- The Google DKIM key is 2048-bit. The Resend DKIM key is 1024-bit.
- DMARC is `p=none` with a `rua` going to `kenneth@`. There is no `sp` tag.

So anyone on the internet can put `From: kenneth@auctussystemsops.com` on a message. It fails DMARC, and the domain owner has asked receivers to do nothing about it. That is what "spoofable in Kenneth's name" means precisely. It does not mean the forgery always lands, because Gmail and Microsoft heuristics junk some of it. It means the domain has opted out of enforcement.

Deliverability for the auto-send lane is a separate question. At 10 a day, authentication is a floor Kenneth already clears. The Google and Microsoft bulk rules apply from 5,000 a day, 500x his volume. What decides inbox placement at his volume is domain reputation and recipient reaction. The kill condition's complaint signals are close to unobservable at this scale (see Application, item 4).

## How it works

**SPF (RFC 7208) authenticates the envelope, not the letter.**
- A receiver checks whether the connecting IP is authorized by the TXT record of the MAIL FROM domain, or of HELO if MAIL FROM is null. "Verifiers MUST check the MAIL FROM identity" [1, s2.4].
- The visible `From:` header is never consulted.
- Results include `pass`, `fail` (`-all`), and `softfail` (`~all`). Softfail is "a weak statement by the publishing ADMD" [1, s2.6.5].
- Evaluation is capped. Terms that cost a DNS lookup (`include`, `a`, `mx`, `ptr`, `exists`, `redirect`) are limited: "implementations MUST limit the total number of those terms to 10... If this limit is exceeded, the implementation MUST return permerror" [1, s4.6.4]. Void lookups SHOULD be limited to two [1, s4.6.4].
- SPF breaks on plain forwarding. The forwarder's IP is not in the original domain's record.

**DKIM (RFC 6376) is a signature by `d=`, over chosen headers and a canonicalized body.**
- The signer publishes a public key at `<selector>._domainkey.<d>`. The signature's `h=` lists the signed headers, and the From header MUST be among them [2, s5.4].
- `d=` can be any domain the signer controls. DKIM alone says "example-esp.com vouches for this message", not "this is from Kenneth".
- Two known weaknesses:
  - The `l=` body-length tag lets anyone append content after the signed length and keep a valid signature [2, s8.2]. Never set it.
  - A validly signed message can be replayed to any number of new recipients, because DKIM binds no recipient and no time [2, s8.6].
  - This is the same shape as a webhook signature with no timestamp (see the 2026-10-13 webhook brief).
- RFC 8301 sets the crypto floor. `rsa-sha1` MUST NOT be used. Signers MUST use RSA keys of at least 1024 bits and SHOULD use at least 2048 [3].
- DKIM usually survives plain forwarding, because the body and headers are unchanged. Mailing lists that add footers or subject tags break it.

**DMARC (RFC 7489, now superseded by RFC 9989) binds the visible From to one of them.**
- Alignment: DMARC passes if SPF passes AND the MAIL FROM domain aligns with the From domain, OR DKIM passes AND `d=` aligns with the From domain [4, s3.1].
- Relaxed mode (the default for both `adkim` and `aspf`) means the organizational domains match. `send.auctussystemsops.com` aligns with `auctussystemsops.com`. Strict mode requires an exact match [4, s3.1].
- Policy: `p=none` means "the Domain Owner requests no specific action be taken regarding delivery of messages" [4, s6.3]. `quarantine` means treat as suspicious. `reject` means refuse in SMTP.
- `sp=` covers subdomains of the From domain and inherits `p` when absent [4, s6.3].
- Reporting: `rua` aggregate reports are daily XML. They list source IP, message count, SPF and DKIM results, and alignment per sending source. They contain authentication data, not spam complaints [4, s7.2]. That matters for item 4 below.
  - A `rua` pointing at a different domain only works if that domain publishes an authorization record [4, s7.1].
- DMARC protects the exact domain and nothing else. A lookalike (`auctus-systemsops.com`) passes its own DMARC perfectly. Cousin domains are a separate defense.

**DMARCbis is now RFC 9989** (Standards Track, May 2026, obsoletes RFC 7489 and RFC 9091) [5]. Reporting is split out into RFC 9990 (aggregate) and RFC 9991 (failure) [12]. The version tag stays `v=DMARC1` [12]. The changes that matter here, read from the RFC text:
- `pct` is removed (Appendix A.6). A `t=` test flag replaces it, with default `n` [5, s4.7].
- `np=` sets policy for non-existent subdomains [5].
- `psd=` flags public-suffix domains [5].
- The Public Suffix List is replaced by a DNS Tree Walk for finding the organizational domain [5, s4.10].
- Kenneth's record uses none of the removed tags, so nothing breaks. A percentage ramp (`pct=25`, then `50`) is no longer a standard tool, so ramp by moving policy level instead.

**ARC (RFC 8617, Experimental) is a chain of custody for intermediaries** [6].
- A forwarder or mailing list that will break SPF or DKIM records what it saw when the message arrived (`ARC-Authentication-Results`), signs the message as received (`ARC-Message-Signature`), and seals the chain (`ARC-Seal`).
- The final receiver may then honor an upstream pass that the current hop can no longer verify. It does not have to. ARC is an input to local policy and overrides nothing by itself.
- Relevance to Kenneth: under `p=reject`, a prospect's internal mailing list that rewrites the message could fail his DMARC. ARC is what lets Google and Microsoft rescue that mail. He does not deploy ARC. Intermediaries do.

**Mailbox-provider rules sit on top of the RFCs. They are vendor policy, not standards.**
- Google says to keep the daily spam rate below 0.1% and never let it reach 0.3% [8].
- Senders of 5,000+ a day to personal Gmail must publish a DMARC record (`p=none` is the minimum) with an aligned From, plus SPF and DKIM. Missing DMARC gets rate-limited [8].
- One-click unsubscribe is RFC 8058 (`List-Unsubscribe-Post: List-Unsubscribe=One-Click`) [7].
- Microsoft enforces the same SPF, DKIM and aligned-DMARC triad for 5,000+ a day to Outlook.com consumer mailboxes from 2025-05-05. Non-compliant mail goes to junk first and is then rejected with `550 5.7.515` [9][10].
- Both pages were read only through search snippets (see Uncertain).

## How this applies to Kenneth's stack

**What was executed versus only read.** I executed:
- Live DNS queries with `Resolve-DnsName -DnsOnly` on 2026-11-04 ET.
- A recursive SPF lookup-term counter.
- A Vercel env-name listing for `auctus-portal` production.

I read but did not execute:
- `bin/outbound/auctus_autosend.py`
- `bin/outbound/gate.config.json`
- `decisions/2026-10-15-auctus-sender-workspace-warmup.md`
- `os/auctus/2026-10-21-autosend-proposal.md`
- the 2026-09-28 Ultron brief.

I sent no test message, read no `Authentication-Results` header, and opened no DMARC report. Every alignment verdict below is inferred from DNS plus vendor defaults, and is labelled that way.

### 1. The live record set (measured)

| Name | Record | Read |
|---|---|---|
| `auctussystemsops.com` TXT | `v=spf1 include:_spf.google.com ~all` | Google Workspace is the only authorized envelope sender for the apex. Softfail. |
| `_dmarc.auctussystemsops.com` | `v=DMARC1; p=none; rua=mailto:kenneth@auctussystemsops.com` | Monitor only. No `sp`, so subdomains inherit none. Alignment defaults to relaxed. |
| `google._domainkey` | RSA, 294-byte DER key (2048-bit) | Meets the RFC 8301 SHOULD. |
| `resend._domainkey` | RSA, 162-byte DER key (1024-bit) | Meets the RFC 8301 MUST, misses the SHOULD. |
| `send.auctussystemsops.com` | SPF `include:amazonses.com ~all`, MX `feedback-smtp.us-east-1.amazonses.com` | Resend's return-path subdomain (it rides on SES). Relaxed-aligns with the apex. |
| `auctussystemsops.com` MX | `10 smtp.google.com` | Inbound is Workspace. |

The 2026-10-15 decision recorded "DMARC is missing" as a blocker. It is now present, as the exact `p=none` record that decision prescribed, and the 10-21 proposal says SPF, DKIM and DMARC were verified on 10-20 with the first 7 live sends confirmed. The blocker closed. The record has not moved past `p=none` since.

**SPF lookup budget, 5 of 5 domains under the RFC 7208 limit of 10** (recursive count of `include`, `redirect`, `a`, `mx`, `ptr` and `exists` terms; 0 void lookups):

| Domain | Terms | Qualifier |
|---|---|---|
| `auctussystemsops.com` | 1 | `~all` |
| `send.` | 1 | `~all` |
| `student.shu.edu` | 4 | `-all` |
| `shu.edu` | 7 | `-all` |
| `gmail.com` | 1 | no `all` |

Headroom matters for the apex. Every ESP Kenneth adds later (newsletter tool, CRM sequencer) is another `include` with its own nested lookups. The counter does not expand macros.

### 2. Why `p=none` on this domain is a real exposure, not a theoretical one

The attacks below are spelled out defensively, to show what enforcement would close.

- **Invoice / BEC against Auctus clients.** The portal issues documents that clients pay through Stripe, and it notifies them from `PORTAL_MAIL_FROM`.
  - That variable exists in Vercel production (updated 2026-08-24). Its value was not read; the README documents `portal@auctussystemsops.com`.
  - A forged `From: portal@auctussystemsops.com` saying "updated payment link" fails DMARC. At `p=none` the only thing between it and the client's inbox is the receiver's own heuristics.
  - Small and mid-market clients on Workspace or M365 get some of that heuristic protection, not a guarantee.
- **Magic-link phishing.** The portal signs in with a single-use magic link (see the 2026-09-30 brief), so email is the auth channel.
  - Exact-domain spoofing of the link email is closable only by `p=reject`.
  - Lookalike domains are not closable by DMARC at all. Mitigate them by registering the obvious typo domains and keeping the portal link host fixed and documented to clients.
- **The cold lane itself.** Cold email is the case where a recipient is most likely to check whether "Kenneth from Auctus" is real.
  - A `p=reject` record is a cheap credibility signal. It is also the precondition for BIMI (logo in the inbox), which requires `quarantine` or `reject`.

**Path to reject (Kenneth edits Cloudflare himself; nothing here changes DNS):**

1. **Inventory every system that sends `From: *@auctussystemsops.com`.**
   - Workspace (cold lane over CDP, Kenneth's own mail): should be SPF-aligned and DKIM-aligned (`s=google`). Inferred.
   - Resend (portal notifications): should be SPF-aligned (via `send.`) and DKIM-aligned (`s=resend`). Inferred.
   - The Bottleneck manual send to 176 addresses: unknown. If it goes out through an ESP that signs with its own `d=` and uses its own return path, it fails DMARC under reject. This is the blocker.
   - Calendly: sends from its own domain (inference), so it is unaffected.
2. **Make the reports readable.** `rua` lands in the same Workspace inbox the cold lane drives.
   - 0 of 3 inbound mail code paths parse them. `auctus_autosend.py`, `auctus_mail_triage.py` and `bin/network/mail_sync.py` have 0 hits for `dmarc` or `Authentication-Results`.
   - Point `rua` at a dedicated alias, or at a free aggregate-report parser. If the parser is on another domain, it must publish the RFC 7489 s7.1 authorization record.
   - Two weeks of reports with only Google and SES IPs, all aligned, is the evidence to move.
3. **Move to `v=DMARC1; p=quarantine; sp=quarantine; rua=...`.** Then, after one more clean report cycle, move to `p=reject; sp=reject`. Optionally add `np=reject`: RFC 9989 receivers honor it, and older receivers ignore unknown tags.
4. **Leave SPF at `~all`.** DMARC is the enforcement point. Some receivers reject on `-all` before DMARC evaluation, which throws away the DKIM-aligned rescue of forwarded mail. This is practitioner guidance (unverified at a primary source), and either qualifier is defensible once DMARC is at reject.
5. **Optional: rotate Resend to a 2048-bit key** if the Resend dashboard offers it. This is the RFC 8301 SHOULD, low urgency.

### 3. JARVIS trusts an unauthenticated header: Ultron P2-4, still open

- `bin/outbound/auctus_autosend.py:303-305` reads `span[email]` from Gmail's list view, which is the displayed From.
- `:343-344` is the only check: is `frm` in the sent set?
- A match logs `stage-change ... replied` (`:348-350`). If the snippet matches the opt-out regex, it also suppresses the address (`:352-354`).
- Nothing checks the message's DMARC result.
- Consequence: anyone who forges a prospect's address can mark that lead replied. That works if the prospect's domain lacks `p=reject`, and most small-business domains do (inference; prospect domains were not measured).
- Both failure directions stop outreach, so this is not a send hazard. It is an integrity hazard on the kill-condition metric: forged replies defeat "0 replies after 60 sends". That matches the 2026-09-28 Ultron brief's P2-4 and the security-ledger open risk (`auctus_autosend.py replies`, "spoofed-From / first-span issues carry over").
- **Fix, S:** before counting a reply, open the message's original (Gmail's "Show original" view over the same CDP tab). Count it only if `Authentication-Results` shows `dmarc=pass` with `header.from` equal to the sender's domain, or `dkim=pass` with `header.d` aligned. Otherwise log it as `reply-unverified` for a human to confirm.
- Suppression can stay unconditional. Suppressing on a forged opt-out is the safe failure.

The broader rule: a DMARC pass can be a signal in hermes-mail triage, but never authorization. hermes-mail already treats every inbound field as untrusted, which is the right posture.

### 4. What the cold lane's deliverability actually depends on, and what the kill condition can see

- **At 10 a day, the bulk-sender thresholds do not bind.** Google's "all senders" floor still does, and the domain clears it: SPF or DKIM pass, valid PTR on Google's own IPs, and TLS.
- **Placement is driven by domain reputation** (new domain, no history) and recipient behavior: replies, deletes without reading, "report spam".
- **Arithmetic: at 10 messages a day, one Gmail spam report is a 10% daily rate,** 33x Google's 0.3% line. The cap protects reputation only if each send is good, not because volume is small.
- **The 2026-10-15 kill condition names "a Google Postmaster or DMARC report showing spam-rate failures".**
  - DMARC aggregate reports carry no spam data at all [4, s7.2]. That half of the clause cannot fire.
  - Postmaster Tools publishes dashboards only above a daily-volume threshold that 10 a day likely does not reach (unverified).
  - Gmail's complaint feedback loop is built for high-volume senders that set a `Feedback-ID` header (unverified).
- **Net: of the four kill signals, bounce rate and replies are observable; spam complaints and Postmaster data likely are not.** The kill condition is quieter than it reads. Worth amending at the next review. Add one observable proxy, for example seed addresses in a Gmail and an Outlook mailbox Kenneth controls, checked for inbox-vs-spam placement weekly.

### 5. Kenneth's other two sending identities (he controls neither record)

- **`kenneth.lionel73@gmail.com` (S&T lane).** `gmail.com` publishes `p=none; sp=quarantine` (measured).
  - DMARC policy does not stop forgeries of a gmail.com From. Google relies on its own signals.
  - It also means mail sent "as" this address through a non-Google path would not be enforced against. That is not Kenneth's to fix.
- **`kenneth.lionel@student.shu.edu` (SHU Outlook fallback).** `p=quarantine; pct=100`, SPF `-all`, 4 of 10 lookups.
  - This is the best-enforced of his three identities.
  - The `pct` tag is now obsolete under RFC 9989, and receivers treat a record without it as 100% anyway.

## How this connects to the wiki
- Strengthens: `[[auctus-systems-and-ops]]`. The domain is now a production trust anchor carrying cold email, client notifications and the auth link at once, and its DMARC posture is a business-risk line, not an IT detail.
- Strengthens: `[[2026-09-30-magic-link-passwordless-threat-model]]`. Email-as-auth-channel inherits the sending domain's spoofability. `p=reject` closes exact-domain forgery of the link email; lookalikes stay open.
- Strengthens: `[[2026-10-13-webhook-signature-verification-hmac-raw-body-replay]]`. DKIM is a signature with no recipient or time binding, the same replay structure as an untimestamped webhook scheme.
- Strengthens: `[[2026-06-16-public-key-crypto-signatures-vs-encryption-tls-handshake]]`. DKIM is the signature half of that brief applied to mail. It gives integrity and attribution to `d=`, not confidentiality.
- New page worth writing: `[[email-authentication]]`. A concept page for SPF/DKIM/DMARC/ARC with the alignment rule as its core. Currently nothing in `pages/` covers it.
- New page worth writing: `[[domain-reputation]]`. How a new sending domain earns or loses inbox placement, and which signals a small sender can actually observe.

## Where we're uncertain
- **No header was read.** "Workspace and Resend align" is inferred from the DNS records plus each vendor's default behavior. One test message from each, to a mailbox Kenneth owns, settles it. Read `Authentication-Results` for `dmarc=pass header.from=auctussystemsops.com`.
- **`PORTAL_MAIL_FROM`'s production value was not read.** Only its existence was (Vercel returns names, not values). If it were left at the code fallback `onboarding@resend.dev`, portal mail would only reach the Resend account owner. That is a separate functional gap, unverified.
- **The Google and Microsoft requirement pages were read through search-result snippets only.** A direct fetch of Google's page returned a 299-byte redirect. The 0.1% / 0.3% figures and the 5,000-a-day thresholds are corroborated across the vendor FAQ snippet and several trade summaries, but not read in full.
- **RFC 9989** was confirmed from the RFC Editor text: header, Obsoletes line, Standards Track, May 2026, and the `np`, `psd` and `t` tags with Appendix A.6. RFC 9990 and RFC 9991 were confirmed only through vendor blogs. The exact receiver semantics of `t=y` were not read.
- **The Postmaster Tools volume threshold and Gmail FBL eligibility** are from memory of vendor docs (unverified). The conclusion that the kill condition is quieter than it reads depends on them, except the DMARC-report half, which is certain from the RFC.
- **Alt. Ego's magic-link sending domain was not checked.** If it sends from a Kenneth-owned domain, sections 2 and 3 apply there too.
- **Prospect-domain DMARC coverage was not measured.** The sent addresses carry prospect PII (Class A); the lookup is DNS-only, but it was out of scope for this pass.

## If Kenneth wants to push further
- Measure the reply-poisoning exposure as N of M. Look up `_dmarc` for every distinct domain in the cold lane's sent set (local DNS only, no egress of addresses beyond DNS) and report the share at `p=reject`. That number is the real size of P2-4.
- Inbound side of the same domain: MTA-STS (RFC 8461) and TLS-RPT (RFC 8460) for `auctussystemsops.com`, so mail to `kenneth@` cannot be downgraded to plaintext in transit. Neither record exists today (inference; not queried).

## Sources

Accessed 2026-11-04. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **RFC 7208, Sender Policy Framework.** https://www.rfc-editor.org/rfc/rfc7208.txt. MAIL FROM/HELO identity (s2.4), softfail (s2.6.5), 10-term DNS limit and void lookups (s4.6.4). Read in full text. Tier: primary.
2. **RFC 6376, DKIM Signatures.** https://www.rfc-editor.org/rfc/rfc6376.txt. From MUST be signed (s5.4), body-length limits (s5.3.1) and their misuse (s8.2), replay (s8.6). Tier: primary.
3. **RFC 8301, Cryptographic Algorithm and Key Usage Update to DKIM.** https://www.rfc-editor.org/rfc/rfc8301.txt. rsa-sha1 MUST NOT; RSA keys MUST be at least 1024 bits, SHOULD be at least 2048. Tier: primary.
4. **RFC 7489, DMARC** (Informational, 2015; obsoleted by RFC 9989). https://www.rfc-editor.org/rfc/rfc7489.txt. Alignment and relaxed/strict (s3.1), `adkim`/`aspf` default `r`, `p`/`sp`/`pct` (s6.3), external report destinations (s7.1), aggregate reports (s7.2). Tier: primary.
5. **RFC 9989, DMARC** (Standards Track, May 2026, obsoletes 7489 and 9091). https://www.rfc-editor.org/rfc/rfc9989.txt. `np`, `psd`, `t` tags, DNS Tree Walk (s4.10), removal of `pct` (Appendix A.6). Tier: primary.
6. **RFC 8617, Authenticated Received Chain** (Experimental). https://www.rfc-editor.org/rfc/rfc8617.txt. ARC sets and intermediary custody. Tier: primary.
7. **RFC 8058, One-Click Functionality for List Email Headers.** https://www.rfc-editor.org/rfc/rfc8058.txt. `List-Unsubscribe-Post: List-Unsubscribe=One-Click`. Tier: primary.
8. **Google, Email sender guidelines FAQ.** https://support.google.com/a/answer/14229414. Spam rate below 0.1%, never 0.3%; DMARC required for bulk senders; missing-DMARC rate limiting. Read via search snippet only. Tier: primary (vendor policy).
9. **Microsoft, Outlook.com Postmaster Policies, Practices, and Guidelines.** https://substrate.office.com/ip-domain-management-snds/postmaster/Policies. 5,000+/day SPF/DKIM/DMARC requirement from 2025-05-05; junk then reject. Read via search snippet only. Tier: primary (vendor policy).
10. **Microsoft Support, Fix NDR error 550 5.7.515 in Outlook.com.** https://support.microsoft.com/en-au/topic/fix-ndr-error-550-5-7-515-in-outlook-com-34cfe8f8-6fbf-457e-9e8b-9e4dbaf4e0ef. Rejection text. Read via search snippet only. Tier: primary (vendor docs).
11. **Microsoft Defender for Office 365 blog, Outlook's new requirements for high-volume senders.** https://techcommunity.microsoft.com/blog/microsoftdefenderforoffice365blog/strengthening-email-ecosystem-outlook%E2%80%99s-new-requirements-for-high%E2%80%90volume-senders/4399730. Announcement context. Tier: trade.
12. **Suped, DMARCbis is now published as RFC 9989, 9990, 9991.** https://www.suped.com/blog/dmarcbis-is-now-published-as-rfc-9989-9990-9991. Orientation for the 9990/9991 split and the unchanged `v=DMARC1`; the 9989 facts were re-read at the RFC Editor. Tier: scraped.
13. **Live DNS, 2026-11-04 ET** (`Resolve-DnsName -DnsOnly`): TXT, MX and DKIM records for `auctussystemsops.com`, `send.`, `gmail.com`, `shu.edu`, `student.shu.edu`, plus a recursive SPF lookup-term count. Tier: primary (measurement).
14. **Local code and records (read):**
    - `bin/outbound/auctus_autosend.py:292-356`
    - `bin/outbound/gate.config.json`
    - `decisions/2026-10-15-auctus-sender-workspace-warmup.md`
    - `os/auctus/2026-10-21-autosend-proposal.md`
    - `JARVIS/wiki/raw/agents/ultron/2026-09-28-auctus-autosend-cdp.md` (P2-4)
    - `areas/learning/security-ledger.md` (open risk, `auctus_autosend.py replies`)

    Tier: primary (source).
15. **Vercel env listing, `auctus-portal` production** (names only, values withheld by design). `PORTAL_MAIL_FROM`, `PORTAL_MAIL_REPLY_TO` and `RESEND_API_KEY` are present. Tier: primary (measurement).

Save to: JARVIS/wiki/raw/agents/vision/2026-11-04-email-sender-auth-spf-dkim-dmarc-arc.md - ready to /ingest after save.
