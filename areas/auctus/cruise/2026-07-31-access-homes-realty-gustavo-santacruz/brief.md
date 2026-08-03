# Access Homes Realty — First Touch (Email)
**Date:** 2026-07-31
**Stage:** Sourced
**Decision-maker:** Gustavo Santacruz · Broker / CEO
**Channel:** Email (cruise)
**Status:** DRAFT — ⚠️ SEND GATED pending MX verification. See flag below.

---

## Flag clearance — MX domain mismatch

**Flag:** Dyno noted that the email domain `accessrealtynj.com` (Gustavo's email) does not match the site domain in the kanban record (`accessnjhomes.com`). One of the two is stale.

**Resolution: UNRESOLVED — requires live DNS/MX lookup.** Cannot confirm that `accessrealtynj.com` has valid MX records from within this context.

**Gate: Do not send until one of the following is resolved:**
1. Live DNS check confirms `accessrealtynj.com` has active MX records → email is deliverable to `gustavo@accessrealtynj.com`.
2. bmw identifies the correct sending domain (whether `accessrealtynj.com` or `accessnjhomes.com`) and updates the kanban.
3. A test email bounce pattern confirms deliverability.

If `accessrealtynj.com` is the dead domain, the correct address may be `gustavo@accessnjhomes.com` — but do not email that address until it's confirmed.

---

## Email

**To:** gustavo@accessrealtynj.com *(send gated — confirm MX first)*
**Subject:** buyer-rep intake without a franchise back office

**Body:**

Hi Gustavo,

Running an independent brokerage in Union City means buyer-rep compliance is entirely your operation's problem — no franchise back-office to absorb the paperwork. Since the NJMLS written-agreement mandate went live, the gap between who has a signed BA on file and who doesn't traces directly back to the BoR.

Auctus builds that compliance layer: automated buyer-agreement intake, file status tracking per agent, and exception alerts before close. Nothing that requires an enterprise contract.

Worth 15 minutes?

Kenneth Lionel
Auctus Systems & Ops

---

## Verification

| Gate | Result | Notes |
|---|---|---|
| ICP fit | PASS | Independent owner-broker; Union City + Hudson County coverage; named personal mailbox (once domain confirmed); no franchise dependency |
| Email deliverable | ⚠️ UNCONFIRMED | gustavo@accessrealtynj.com — domain `accessrealtynj.com` doesn't match site domain `accessnjhomes.com`; MX unverified; send gated |
| Social identity | NOT CHECKED | Apex not routed this lead |
| Referral path | FAIL | No intro_path on file |
| Phone | NOT VERIFIED | Not listed in routing record |
| Spark eligible | NO | No logged prior consent; cruise opens the thread |

## Metadata

| Field | Value |
|---|---|
| Lead ID | access-homes-realty |
| Lead source | bmw cadence batch |
| Verified by | dyno |
| Signal | NJMLS buyer-rep mandate (live); independent Hudson County brokerage; BoR owns the compliance obligation; no franchise overhead |
| CTA | 15-min call |
| Approval gate | Kenneth — **plus MX confirmation before send** |
| Send tool | — (not queued, never auto-sends) |
