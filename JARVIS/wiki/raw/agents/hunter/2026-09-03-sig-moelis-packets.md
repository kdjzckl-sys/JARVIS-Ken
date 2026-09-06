---
agent: hunter
mode: packet
date: 2026-09-03
slug: sig-moelis-packets
roles_touched: 2
packets_drafted: 2
submitted: 0
---

# Hunter — 2026-09-03 — SIG Discovery (Capital Markets) + Moelis Discovery Series packets

**[packet mode]** Two packets written, both reviewed, zero submitted. Neither form was readable
from outside: SIG sits behind an iCIMS account wall, Moelis behind an altcha captcha. Both packets
are written against the posting text and `profile.yml`, and each says so at the top.

## 1. SIG — Discovery Program: Capital Markets (On-site), New York — score 83, `packet: drafted`

**What was actually seen.** All four requisitions re-fetched first-party (200 each, JSON-LD read).
Eligibility unchanged and verbatim: *"planning to graduate in the winter of 2028 or the spring of
2029."* 11148 and 11150 still close **2026-11-16**; 11259 (Capital Markets) still states **no
deadline** — its `validThrough` 2027-08-06 is an ATS expiry, not a close, and is recorded as such.
The Apply button resolves to `https://careers-sig.icims.com/jobs/11259/login` — **account-gated;
curl returns 405; no form fields visible.** The posting's only stated requirement: *"Please submit
your resume in order to be considered."*

**Two corrections to the 08-31 read.** "This invitation-only event" appears on **11148 only**
(Quant Trading), not on both dated tracks; Capital Markets is open-application on its own text.
And the Capital Markets page states **no duration** — the file's "Two-day programme" was inferred
from the siblings' "multi-day event" and is now fixed.

**Packet contents:** form answers from profile.yml (May 2029, 3.9, Hoboken, auth Yes / sponsorship
No; EEO and DOB left as `kenneth_only`); five resume bullets as they read on the FINANCE PDF; a
~200-word statement of interest; a five-prompt short-answer bank (why this program, why markets,
decision under uncertainty, what you're building, demonstrated interest in finance); referral
section; what-only-Kenneth-can-supply. **ATS on FINANCE PDF: hard checks PASS**, 33.3% coverage,
misses are the posting's nouns. **Time to submit ~15 min** including the iCIMS account.

**Reviewer: BLOCKED, then revised once.** Two invented program facts — *"two days"* and *"the one
program on my board that names my graduation year"* (all four SIG tracks carry that line) — both
cut. Also fixed: "derivatives get priced" (nobody in Sell Side Research / Derivatives Sales / ETF
Sales prices them) → sold; "sophomore" → "a sophomore this fall"; one self-commentary sentence
cut; the why-markets answer rewritten off four lines that would paste unchanged into a Jane
Street or Optiver form. **The defect class is program facts, not profile facts** — every number
about Kenneth reconciled. Same lesson as 08-31 and 09-03 (Anthelion/Verisk): a sharper invented
detail is the recurring failure, and it should stop.

**Reviewer observation left for Kenneth, not acted on:** the FINANCE PDF's first Hall Street Fund
bullet (the officer line — pitch process, interviews, events) has no number and sits above the
Merck thesis. Since the resume is the only document SIG certainly reads, that ordering matters
more here than anywhere. It is the 09-01 content.py decision to lead with the officer seat; his
call whether to swap the two lines for this submission via `content.py` + `fit.py`.

**Referral:** no SIG employee in the CRM. Nearest: `joseph-sellitto.md` (Global Execution
Brokers, *"an affiliate of"* SIG — never describe as SIG; planned touch 2026-10-13, blocked by the
STANY thread), `david-silber.md` and `shelly-brown.md` (both ex-Susquehanna, both blocked).
Alumni: the Matthew Walters / Susquehanna Financial Group hit in `unverified.md` has no proven
Seton Hall link and the merge stays refused. **Recorded, not handed to extro** — extro's queue is
saturated and none is a referral path for a resume-only program. Apply cold.

**Sibling to submit in the same sitting:** 11150 Equity + Macro Research — same resume, same
eligibility line, dated close 2026-11-16, not invitation-only.

**Queue:** not added. Capital Markets has no stated deadline and the five slots are held by dated
items; `revisit: 2026-11-09` (one week before the siblings close). It is the first promotion
candidate when a slot frees.

## 2. Moelis — Virtual Discovery Series — score 58, `packet: drafted` (registration, proportionate)

**What was actually seen.** The TalentLink board returns an altcha *"Quick Check Needed"*
proof-of-work page to curl (200, two tries, cookies kept) — a fetch artifact per les-00003, held
open, **form fields not read.** `moelis.com/careers/explore-opportunities/` re-read first-party:
the series is still listed; the LDP is still *"Select, high-achieving college sophomores… an
opportunity to interview for our US Summer Analyst Intern Program."*

**New fact that matters more than the packet:** the same page states **US Summer Analyst
applications "typically open in the December of your sophomore year."** For class of 2029 that is
**December 2026** — the board has been carrying the flagship cycle as "~early–mid 2027." Moelis is
one firm, but it is a first-party statement that the Summer 2028 window can open three to five
months earlier than assumed. `revisit: 2026-12-01` added to the file; this should be checked
against other advisory firms on the next scan pass.

**Packet contents:** a registration answer table from profile.yml; a two-sentence why-Moelis
blurb (300+/100+ Acquisition Network, LDP as the reason) if the form asks; the conversion plan —
which four of the seven sessions to attend and why (09-11 Moelis 101, 10-30 Recruiting Tips,
11-13 Ask the Analysts, 10-09 Capital Markets), three questions to ask in order, and the rule that
any named recruiter or "reach out" analyst goes to extro as a CRM entry with the session as
`how_met`. **Time to register ~10 min. Moelis 101 is 8 days out.** Reviewer: clean by self-review
— a registration did not warrant a subagent.

## Bookkeeping

- `python bin/career/drafts.py` → `DRAFTS 2026-09-03 live_with_packet=21 written=2 unchanged=19 no_packet=9 retired=0` · `review: pending=21 approved=0 changes=0 | submitted=0`. Both drafts are in `areas/career/drafts/`.
- `cv_route.py check` → `ok=25 missing=0 review=5 pdf_missing=none`.
- No `bin/loops/lessons/hunter*.md` exists; `career-pipeline.md` les-00001..3 applied (apply URLs re-checked and corrected on SIG; 405 / captcha treated as artifacts, not closures).
- Not touched: `compass.md`, `memory.md`, `decisions/`, `apply-queue.md`.

## What only Kenneth can supply

- **SIG:** the iCIMS account, EEO/DOB fields, the submit click; whether to file 11150 alongside 11259; whether to swap the two HSF lines on the FINANCE PDF before uploading.
- **Moelis:** the captcha and the registration; the Fridays; the recruiter's name that comes out of the sessions.
