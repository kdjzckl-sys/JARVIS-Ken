---
agent: berkshire
query: Lane 1 one-off diligence on a forge-incubated venture, wedge B (per-write approval + tamper-evident record on the OT remote-access conduit, maritime first), routed ANVIL -> BALLAST 2026-10-04
date: 2026-10-04
lanes_covered: "1"
top_find: The gap is real and re-confirmed today (OPSWAT 2.3.x and Trout v26.9 still don't ship per-write approval), but it is a feature-sized wedge in a ~$200M/yr maritime slice with no moat, no team and no paying buyer yet; the dated USCG forcing function lands on small US fleets where direct sales don't pay back
top_conviction: watch
finds: 1
class: A (proprietary startup thesis; nothing sent, no external surface touched)
---

VERIFY: (1) USCG MTS rule figures from the Federal Register final rule: 11,222 vessels / 2,075 owners, of which ~6,379 vessels / ~1,686 owners need MFA for remotely accessible systems; 3,718 facilities / ~1,372 owners; plan + assessment + CySO due 2027-07-16; no delay document in docket USCG-2022-0802 as of 2026-10-04. (2) No OT secure-remote-access vendor ships per-write human approval on OT protocols; re-checked against OPSWAT MetaDefender OT Access release notes (through 2.3.3) and Trout Access Gate v26.9 on 2026-10-04. (3) OT strategic exits are ~20-23x ARR at $200M+ ARR (Dragos/Accenture $4.175B on ~$208M ARR, primary; Armis/ServiceNow $7.75B on ~$340M ARR, trade).

# WARRANT (wedge B): a real gap, a feature-sized product, and a forcing function that lands on the wrong buyer

## Verdict (5 lines)
1. **Not a venture yet.** The gap is real, but nothing here passes Berkshire's moat-first test: no moat, no team in place, and no paying buyer. Conviction: **watch**. It upgrades to research-deeper only if the co-founder gate passes (section 5).
2. **The market splits in two.** Total OT security is about $27B (2026), and strategics pay around 20x ARR once a company reaches ~$200M ARR [trade/primary]. The slice WARRANT can reach, maritime remote-access evidence, is roughly **$200M/yr at 100% penetration** (range $100-380M; my inference, assumptions shown in section 1). It's only venture-scale if WARRANT later expands into ports, energy and utilities, where Claroty and Dragos are already entrenched.
3. **The window is still open but can close fast.** The primitive is feature-sized and already public prior art. I re-checked today: OPSWAT's newest releases log *who approved an access request*, and Trout v26.9 added directory sync and kernel-level enforcement. Neither ships per-write approval. Both ship roughly every quarter.
4. **The forcing function is real but points at the wrong buyer.** The 2027-07-16 USCG plan deadline is verified against the Federal Register. But the rule doesn't prescribe any tooling, and it covers about 6,400 remotely accessible US-flag vessels averaging **~3.8 vessels per owner**. Direct sales can't pay back on fleets that small. The fleets big enough to pay back are mostly foreign-flagged, and the rule doesn't touch them.
5. **Gate order:** co-founder domain, then a buyer pays, then an underwriter gives credit. **Kill check: 2027-01-15** (section 7).

## What I could NOT resolve (read before the rest)
- **Per-vessel price comparables.** I found no published maritime cyber price per vessel. KVH and Inmarsat sell per-vessel subscriptions but don't list prices [trade]. The only hard anchor is a UK G-Cloud reseller listing for Claroty SRA at £2,880 per instance per year (2024) [primary listing]. Every ACV below is an assumption.
- **Whether an underwriter will give credit for per-write evidence.** H11 shows insurers price off cyber *assessments* (DNV claim, in 08-). Nobody has shown they'd price off *command records*. Hull wordings exclude malicious cyber (CL380 / LMA5403), and the buy-back exists (Norwegian Hull Club), but no public buy-back conditions on evidence.
- **Class treatment.** Would a society treat the broker as a zone-boundary device, or as a CBS that needs E27 certification? Unresolved (carried from 06-).
- **FTO.** `12-fto-prescreen.md` **does not exist** as of this run. The IETF draft `draft-das-ot-actuation-finality` is still at -00, last modified 2026-09-29, expiring 2027-02-28 [primary]. The IETF IPR-disclosure search was behind a bot wall, so it's unchecked.
- **Global E26-scope fleet count.** UNCTAD gives 112,500 vessels in the world fleet (Jan 2025) [trade]. I did not get an authoritative count of ships ≥500 GT on international voyages, so the international sizing uses an assumed range.
- **The co-founders.** Backgrounds are unknown and neither has been told. I have not invented anything about them.
- **Claroty revenue.** Its ~$3B valuation is trade-confirmed. The ~$200M revenue figure is single-source scraped, so its multiple is unverified.

---

## 1. Industry structure

**Who earns the profits.** In OT security, the profits go to platforms with installed asset visibility at scale (Claroty, Dragos, Armis, Nozomi). The exits go to *strategics who want to bolt OT onto something else*: a workflow platform (ServiceNow), a consultancy (Accenture), an industrial conglomerate (Mitsubishi Electric). In maritime, the vessel relationship belongs to the **satcom providers** (Marlink, Inmarsat/Viasat, KVH) and the **OEMs** (Kongsberg, ABB, Wärtsilä), who bundle cyber with connectivity and remote service. Maritime-cyber specialists exit as tuck-ins to satcom at undisclosed prices. [trade + inference]

**Deal and funding record**

| Deal | Date | Price | Revenue basis | Multiple | Tier |
|---|---|---|---|---|---|
| Accenture: majority of Dragos + 100% runZero + NetRise | ann. 2026-06-18; close expected Aug/Sep 2026 (a close was reported by one trade outlet; I haven't confirmed it from a primary) | $4.175B combined EV | ~$208M combined ARR, +53% YoY | **~20.1x ARR** | primary (Dragos PR) |
| ServiceNow: Armis | ann. 2025-12-23, closed 2026-04-20 | $7.75B cash | ~$340M ARR, ~50% growth | **~22.8x ARR** | trade (2 outlets) |
| Mitsubishi Electric: Nozomi Networks | agreed 2025; close slated Q4 2025 | ~$1B EV ($883M cash for the 93% it didn't own) | unknown | unknown | trade (2 outlets) |
| Claroty Series F (Golub Growth) | 2026-01-22 | $150M (+ up to $50M) at ~$3B | ARR >$100M (Mar 2024) [trade]; ~$200M [scraped, unverified] | ~15x if $200M (unverified) | trade |
| Shift5 Series C (Hedosophia) | 2025-09-03 | $75M; ~$147.5M total raised | unknown | unknown | primary (shift5.io) |
| Marlink: Port-IT (maritime SOC, 7,000 vessels) | 2025-11-05 | undisclosed | unknown | unknown | trade |
| Marlink: Diverto (IT/OT security) | 2024 | undisclosed | unknown | unknown | trade |
| ServiceNow: Mission Secure (OT, had maritime work) | ~Nov 2024 | undisclosed | unknown | unknown | 06- (primary observation of redirect) |
| CYTUR Series A (maritime cyber, Korea) | 2026 | ~$3.7M | unknown | unknown | trade |
| Cydome Series A | earlier | $8M | unknown | unknown | 04- (trade) |

**What the multiples teach (inference).** About 20x ARR is what a strategic pays for a *$200M+ ARR platform growing 50%*. It is not what a $5-20M ARR maritime point product gets. For the small-company comparable, Berkshire's 2026-08-15 brief logged a median SaaS M&A EV/Rev of 3.1x (Mar 2026), with the $0-5M band at 3.3x. Maritime specialists like Port-IT and Diverto sell to the satcom layer at undisclosed (so presumably unremarkable) prices. The realistic exit for a maritime-only WARRANT is a tuck-in to Marlink, an OEM or an OT platform, not a venture-scale outcome.

**Top-down (vendor-sourced, treat as a ceiling).** Accenture framed the OT security market at ~$27B in 2026, rising to ~$59B by 2031 (~16% CAGR) [trade, quoting the acquirer, so promotional by construction]. Gartner puts total security spend at ~$240B in 2026 [01-].

**Bottom-up: maritime remote-access evidence (my math; every input tagged)**

*US, regulated by the USCG MTS rule* [primary, Federal Register 2025-01-17, 90 FR 6298, regulatory analysis]:
- 11,222 US-flag vessels and 2,075 vessel owners/operators (5.4 vessels per owner).
- Of those, ~6,379 vessels / ~1,686 owners need MFA for "password-protected IT and remotely accessible OT". I use this as the proxy for vessels with a remote conduit. That's **3.8 vessels per owner**.
- 3,718 facilities (incl. 33 OCS) and ~1,372 owners (~2.7 sites per owner).

| Segment | Units | Price assumption [inference] | Annual spend at 100% penetration |
|---|---|---|---|
| US vessels with remote OT | 6,379 | $3k-8k/vessel-yr (base $5k; anchored on Claroty SRA ≈ £2,880 ≈ $3.6-3.9k/instance-yr at 1.25-1.35 USD/GBP) | $19M-51M (base **$32M**) |
| US MTSA facilities | 3,718 | $10k-25k/site-yr (base $15k; a site has more conduits than a vessel) | $37M-93M (base **$56M**) |
| **US subtotal** | | | $56M-144M (base **~$88M**) |
| International fleet in E26-type scope | **assumption** 50k-60k ships ≥500 GT international + passenger (unknown; UNCTAD's 112.5k world fleet includes small craft) | × **assumption** 30-50% with routine OEM remote access (ABB alone reported 1,000+ connected ships in 2019 [06-, trade]) = 15k-30k vessels × $3k-8k | $45M-240M (base 22.5k × $5k = **~$113M**) |
| **Global maritime slice** | | | **~$100M-380M; base ~$200M/yr** |

**Sanity check that cuts against the thesis [primary + inference].** USCG estimates the rule's *entire* cost to industry and government at **$138.7M/yr annualized** (2% discount, 2022 dollars). That covers all labor, drills, exercises, pen tests, MFA and planning. My US base case ($88M) would be 63% of the total regulatory burden, which isn't credible as rule-driven spend. Realistically the rule forces a small fraction of that onto tooling. The rest has to come from insurer pull or risk appetite. The regulation by itself does not fund this market.

**SOM, 36 months [inference].** 5 fleets × 25 vessels × $5k = $625k ARR, plus ~10 exposure reviews × ~$25k = ~$250k in services. **Under $1M revenue by year 3** is the honest base case for a founder-led maritime start.

## 2. Competitors and differentiation

Re-check today (delta vs 11-): **OPSWAT MetaDefender OT Access** is now at 2.3.3 (11- read 2.1.0). Its 2.2.0 release added "logging to track who approves or rejects request emails" and enhanced audit logging for request workflows, and 1.8.0 (2025-03-14) added ServiceNow access approvals [primary, release notes]. That's still *session/request-level*: no per-write approval, no signed log. **Trout Access Gate v26.9** (Sept 2026) adds AD/LDAP/Entra multi-directory sync, kernel-level rule enforcement, and detection of unapproved remote-access tools. No approval action, no log integrity [primary, release notes]. **H15 still holds on 2026-10-04.**

| # | Competitor | What they have today | What they'd ship to kill WARRANT | Time to ship [inference] | Motive |
|---|---|---|---|---|---|
| 1 | **OPSWAT MetaDefender OT Access** | Remote broker; static Modbus/OPC UA/S7 opcode allow/deny per user/session [11-]; approver identity logged for access requests (2.2.0); ServiceNow approvals (1.8.0) | A "hold for approval" action on an existing protocol rule (it already has the approval plumbing at request level) + hash-chained log export | **1-2 releases, ~3-9 months** | Medium; would follow a big-customer ask |
| 2 | **Trout Access Gate** | Protocol-value ACLs (v26.6), kernel enforcement (v26.9), automated compliance PDFs for CMMC/NIS2/ISO/SOC2 (v26.6), quarterly cadence | Approval action on protocol ACLs + an E26/USCG report template. It already generates framework PDFs, which is the evidence-pack DNA | **~3-6 months** | Medium-high; it's the fastest shipper in the set |
| 3 | **Claroty xDome Secure Access** | Session approval + recording; protocol decoding in its detection product; ~$3B valuation, fresh $150M+, stated M&A appetite | Per-write approval inside SRA, reusing its protocol parsers; or **buy** the startup | 6-12 months to build; instant to acquire | Low until customers ask; high if maritime evidence becomes a checkbox |
| 4 | **Xage Fabric** | JIT access + approvals; **ledger-protected "audit evidence"** over access decisions [11-]; positions on USCG/maritime | Extend the ledger from access decisions to individual writes; add an approval action | 6-12 months | High; closest on tamper-evidence plus maritime messaging |
| 5 | **Marlink** (Port-IT + Diverto + Aug 2026 OT Security) | Owns the satcom conduit; SOC covering 7,000 vessels; E26-aligned monitoring | White-label OPSWAT/Trout with approval, or acquire a startup; bundle into the connectivity contract | 6-18 months | High; **the most dangerous on distribution**, since it already invoices the vessel |
| 6 | **OEMs: Kongsberg / ABB / Wärtsilä** | E27-tested remote services (Kongsberg, Aug 2024 [06-]); 1,000+ ABB ships connected; own the proprietary protocols | Onboard per-write confirmation inside their own remote-service stack; they can decode their own commands, which WARRANT can't without them | 12-24 months (type-approval cycles) | Low until class or insurers ask; then they win by default |
| 7 | **Cydome** (EverTrust vendor access) and the OT monitors (Nozomi/Mitsubishi, Dragos/Accenture) | Maritime asset discovery + vendor access on/off (Cydome); passive monitoring (all) | Cydome: per-write gating in EverTrust. Monitors: a recorder report formatted for surveyors | 6-12 months | Medium |
| 8 | **iFactory AI** | *Claims* two-person approval per PLC write + tamper-evident record inside its own platform [11-] | Already claims the combination; would need a third-party-conduit mode | unknown; product reality unverified | Low (manufacturing focus) |

**Where WARRANT is differentiated (today, narrowly):**
- per-write *human* approval of *OT-protocol* writes on the *remote conduit*. Nobody documents that combination (H15);
- an evidence artifact formatted to the three recurring maritime deadlines (E26 annual survey §4.2.6.4.4 / §4.3.1.4.4, USCG Subpart F plan, insurer renewal);
- a recorder-first, satcom-tolerant deployment that fits E26's passive-only rule.

**Where it is NOT differentiated:**
- the primitive itself (public prior art: the IETF draft);
- remote-access brokering, session recording and MFA (20+ vendors, 11-);
- OT protocol parsing (OPSWAT, Trout, Fortinet, TXOne, Stormshield);
- tamper-resistant audit (Xage);
- compliance reporting (Trout's framework PDFs);
- monitoring and SOC (Marlink, Nozomi, Dragos, Cydome).

The defensible residue is **packaging, acceptance and channel**, not code.

## 3. Business model and unit economics

**Who pays [inference unless tagged]:**
- **The operator** (fleet technical director or CSO) pays first, for the S0 review, then the P1 Recorder per vessel-year, then the P2 uplift. This is the only payer with a budget today.
- **The insurer** pays later. It could take a platform fee for the underwriter view (E2), or subsidize indirectly through premium credit. Unproven (H1 contested, H11 supported only for assessments).
- **The OEM** would license a module inside its type-approved system. That's the only path to the inline command path, and it's a 2-3 year BD play [06-].
- **The class society** is a channel and certifier, not a payer [06-].

**Price anchors found:**
- Claroty SRA: £2,880 per instance per year via a G-Cloud 14 reseller (Barrier Networks, pricing doc dated 2024-04-29) [primary listing].
- Claroty xDome: £25.30 "per licence" via G-Cloud 14 (Integrity360); the unit is likely per asset [primary listing; unit ambiguous].
- USCG RA cost assumptions: MFA ~$9,000 first year per vessel company plus ~$150/user/yr; pen test $10,000 initial plus $100 per IP [primary].
- HFW (2023): about a third of shipping organizations spend **under $100k/yr on cyber in total** [trade].
- Per-vessel maritime cyber subscription prices: **unknown** (KVH and Inmarsat don't publish them).

**Proposed price structure (for testing in calls, not for anchoring them):**
- S0: $15k-40k fixed per fleet, credited against P1.
- P1: $3k-8k per vessel-year (base $5k).
- P2: +40-60% uplift on P1.
- E1: included with P1.
- Facility: $10k-25k per site-year.

**Unit economics, two archetypes [all inference]:**

| | Deep-sea ship manager (25 vessels, foreign-flag) | US MTSA operator (3.8 vessels avg, from the USCG RA) |
|---|---|---|
| ACV (P1 at $5k) | $125k | ~$19k |
| One-time install (remote or ship-riding, $1-3k/vessel) | $25k-75k, offset by the S0 fee | $4k-11k |
| Gross margin, year 1 (support ~0.25 FTE ≈ $40k on the large fleet, hosting/anchoring ~$200/vessel) | ~60-65% | ~50% |
| Gross margin at scale (cyber SaaS norm) | 75-80% | 70-75% |
| Sales cycle | 6-12 months (09-) | 3-6 months, but lumpy around the 2027-07-16 deadline |
| CAC, founder-led direct (travel, Posidonia/SMM-type shows, pilots) | ~$60k-120k per logo | same cost base, ~$60k+ |
| **Payback at ~65% GM** | **~0.7-1.5 years: works** | **~5-10 years: fails direct** |
| Churn assumption | 10%/yr | 15%/yr |
| LTV/CAC (undiscounted, steady-state GM) | ~7-12x | <1x direct; viable only via a channel at ~$5-10k CAC |

**What the economics say.** Direct sales work only on fleets of ~20 vessels or more. That's the international ship-manager segment, which the USCG rule doesn't cover. The US segment the rule forces is only reachable through a channel: a satcom provider, an MSP, or a P&I club / insurer program. That makes the channel partner (Marlink, KVH, a club) the real customer, and also the real competitor (section 2, #5).

## 4. Why now (each forcing function tagged)

| Forcing function | Date | Tag | What it actually requires | Fit to wedge B |
|---|---|---|---|---|
| IACS UR E26/E27 Rev.1 mandatory | ships **contracted on/after 2024-07-01** | **regulatory fact** [primary, 06-] | Session-level remote-access acceptance by an onboard role, MFA, remote-access logs kept for offline review, passive IDS only; records shown at annual survey. **No** per-command authorization, **no** non-repudiation (SR 2.12) and **no** audit protection (SR 3.9) | Fits a broker/recorder that produces survey evidence; per-write gating is *beyond* the rule |
| USCG MTS cyber rule (33 CFR 101 Subpart F) | Published 2025-01-17, effective 2025-07-16; incident reporting from 2025-07-16; training by 2026-01-12; **CySO, assessment and plan by 2027-07-16** | **regulatory fact**, verified against the Federal Register [primary] | Outcome-based. USCG "does not prescribe specific systems or equipment"; logging is "customize[d]... and document[ed] in the Plan"; MFA for remotely accessible OT. MARSEC Level 3 example control: "reviewing and authorizing all remote access sessions" (session-level again) | The deadline is real; the product is optional. Evidence helps plan approval but isn't required |
| Possible USCG delay for US-flag vessels | Comments on a 2-5 year delay closed 2025-03-18 | **regulatory fact** that the delay was solicited; **inference** that none has issued: the Federal Register API shows no follow-on document in docket USCG-2022-0802 as of 2026-10-04 | USCG released Policy Letter 01-26 and two work instructions (waivers/equivalency, DoD SAFE submissions) on 2026-06-04, and a waiver clarification on 2026-07-22 [primary USCG site, read via search snippet] | If a vessel delay issues, the vessel-side "why now" moves out 2-5 years. Facilities aren't in the delay solicitation |
| IMO MSC-FAL.1/Circ.3/Rev.4 | approved May 2026 | **regulatory fact, non-mandatory** [primary, 06-] | "collect and securely store logs"; keep incident records; root cause analysis | Soft tailwind only |
| Hull cyber exclusions | CL380 (2003), replaced in practice by LMA5403 (2019) | **contract fact** [trade: Howden, NorClub] | Hull excludes *malicious* cyber; LMA5403 affirms non-malicious; Norwegian Hull Club sells an exclusion buy-back [primary insurer page]; IG P&I supplemental cover includes limited cyber perils [trade] | Creates the insurability gap. **Inference** that evidence will condition the buy-back: no public wording does so |
| Incidents | VL Prosperity (Liberian flag, HMM-managed; compromise early Aug 2026, USCG/FBI boarding) [trade, 04-]; Maersk NotPetya ~$300M (2017) [trade] | **fact that they happened; inference on demand** | Authorities have not confirmed propulsion manipulation or attribution [trade, Sept 2026]; Dragos had not corroborated OT impact [04-] | Strong narrative, weak proof. Note the flagship incident was **foreign-flagged**, i.e. outside the USCG rule |
| AI agents and remote vendors writing to OT | ongoing | **inference** | No regulation yet addresses agent writes to OT | The long-run "why now" for the agent angle; unproven demand |
| Capital for OT security | Armis (Apr 2026), Dragos (Jun 2026), Claroty (Jan 2026) | **fact** on the deals; **inference** on what follows | Strategics are paying ~20x ARR for scale OT | Makes OT fundable, but also means incumbents have fresh cash to close feature gaps |

## 5. Why us (honest)

**Today the honest answer is "not yet".**
- Kenneth: freshman, Mathematical Finance. He has no OT, ICS or maritime operating history, and his focus is already committed to Alt. Ego (the biggest bet), Auctus (cashflow) and S&T recruiting.
- The two security contacts: domain, seniority, employment and commitment are all **unknown**, and neither has been told (09-, 13-).
- In OT, the buyer is a fleet technical director or CSO who buys from people who have stood in an engine control room. 08- and 04- already say that without a domain co-founder the meeting doesn't happen.

**What has to be true about the co-founders (the gate):**
1. At least one is **full-time** and has ≥5 years in OT/ICS security, marine engineering or USCG/Navy engineering, and can walk an engine room and talk to a chief engineer.
2. At least one can **ship protocol-level systems**: Modbus/TCP and OPC UA parsing, an inline broker that fails safe, offline-tolerant buffering over satcom.
3. Between them, they have warm access to **3+ fleet operators** or a marine underwriter within 6 months.
4. Neither is "I'd advise / on the side" (13- red flag).

**What an investor asks on day one:**
- Who on the team has deployed anything on a ship's OT network?
- Why won't OPSWAT, Trout or Marlink ship this next quarter?
- Who's full-time, and what's the founder split given a part-time student CEO?
- What's the FTO position on the IETF author's work?
- Which three fleets are design partners?
- Has a surveyor or underwriter accepted your evidence?
- Why maritime and not energy or utilities, where the money is?

**What Kenneth genuinely brings [inference]:** a finance lens for the insurer channel (pricing risk, premium-credit economics), a research and ops engine that has already produced 15 dossiers, and founder hustle. Those are useful for a CEO/BD seat **if** the domain seats are filled. They don't substitute for them.

## 6. Moat: plausible vs real

The core primitive is public prior art (the IETF draft, 2026-08-27; still -00). So the code is not the moat.

| Moat type | Plausible? | Real today? | Why |
|---|---|---|---|
| **Regulatory acceptance** (class acceptance, E27 type approval, USCG plan reviewers accepting the evidence format) | Yes | **No** | Type approval is voluntary and its cost/timeline is unknown (06-). Class societies are neutral certifiers and will accept any vendor that meets criteria, so this is a **time lead**, not exclusivity. Incumbents can fund the same approvals faster |
| **Insurer distribution** (an underwriter grants terms or credit tied to WARRANT's evidence; insurers pull operators onto it) | Yes, and the strongest candidate | **No** | It would be a real channel moat if first, because insurer programs are sticky. But H1 is contested and no public buy-back conditions on evidence. Also, insurers prefer multi-vendor acceptance criteria over single-vendor lock-in |
| **Switching costs** (installed on the conduit; the hash chain carries survey history, and switching breaks evidence continuity) | Yes | Weak | Real but small per vessel. Install friction is low by design (the passive recorder), which cuts both ways. Ledger exports would be demanded by buyers and surveyors |
| **Data / evidence network** (cross-fleet baselines of "normal" OEM remote writes; anomaly priors) | Plausible at scale | **No** | Needs thousands of vessels. Incumbent SOCs (Marlink at 7,000 vessels) already have a bigger data head start |
| **OEM distribution** (a licensed module inside a type-approved system) | Plausible | **No** | It's the only route onto the inline path, and the most defensible once won. But it takes 2-3 years and the OEM holds all the leverage |
| **Patent** | Unlikely | **No** | Prior art is public. If anything, the risk runs the other way: the draft's independent author may file (11-) |

**Bottom line: there's no durable moat at inception.** The only path to one is to be first to get an evidence format accepted by a named underwriter program *and* a class society, and to put it into a channel (satcom, P&I club, or OEM) before OPSWAT, Trout or Marlink do. That's a speed race against companies that ship quarterly, which is a Thiel-style "create the standard" bet, not a Buffett moat.

## 7. Bear case, kill condition, check date

**The strongest bear case.** It's a feature, not a company:
- The forcing regulation doesn't require it. E26 is session-level, and the USCG rule is non-prescriptive with session-level MARSEC 3 examples.
- The dated deadline lands on small US fleets (3.8 vessels per owner) where direct sales can't pay back.
- The big fleets where sales do pay back are foreign-flagged and have no dated mandate beyond E26 newbuilds.
- The vessel relationship and invoice belong to satcom providers and OEMs, who can bolt the approve-button on.
- The fully penetrated maritime slice is ~$200M/yr. A maritime-only outcome is a tuck-in at small-SaaS multiples (~3x revenue), not the ~20x scale multiples that headline the market.
- The team has no domain founder yet, and the CEO is a part-time freshman with two other ventures.

**Other things that break it:**
- OPSWAT or Trout ships a per-write approval action plus a signed log export;
- Marlink bundles an equivalent into connectivity;
- USCG issues the 2-5 year vessel delay;
- an FTO hit on the IETF author's filings;
- OEMs refuse a third-party broker on their remote-service conduit, citing warranty.

**Kill condition:** By 2027-01-15, any one of these kills it:
- (a) fewer than 2 of 5 qualified fleet CSOs, fleet technical directors or marine underwriters give past-tense evidence or an LOI that they'd pay for per-write remote-access evidence (over and above a static OPSWAT-style write-deny policy);
- (b) no full-time co-founder with ≥5 years of OT/ICS or marine engineering experience has committed;
- (c) OPSWAT, Trout, Claroty, Xage or Marlink has publicly shipped per-write human approval on OT protocols with tamper-evident records.

**Kill check:** 2027-01-15

**Interim tripwire:** if both co-founder conversations (13-) haven't happened by **2026-11-15**, the wedge-B work pauses. Every other gate depends on them.

This matches the 08- proposal and the 15- ladder kill. It still needs Kenneth's ratification; I'm not deciding it. If Kenneth wants this to become a real venture bet, the next step is `/board` (a new company with co-founders is hard to reverse), not `/decide`.

## 8. Open diligence questions (ranked; research can't answer these)

| # | Question | Who to ask | Why it ranks here |
|---|---|---|---|
| 1 | What are each contact's domain, seniority and employment, and will either go full-time? Do they independently name the remote-vendor/OT-write problem? | The two security contacts, separately, using the 13- talk sheet (Kenneth runs it) | Gates everything. If they're AppSec people, wedge A replaces this memo |
| 2 | Would a fleet CSO pay for **human per-write approval**, or does a static read-only/write-deny policy (what OPSWAT ships) already satisfy them? What did they last pay per vessel for remote access, SRA or monitoring? | Fleet cybersecurity officers and technical superintendents at international ship managers with ≥20 vessels; separately, a US tanker/ATB operator subject to Subpart F | Decides whether the "H" in wedge B is worth anything, and sets the price anchor (all ACVs here are assumptions) |
| 3 | Would a marine hull underwriter or P&I club grant terms, a premium credit or a buy-back condition based on per-write remote-access records? What evidence do they ask for today at renewal? | A Lloyd's marine hull underwriter; a cyber buy-back underwriter at a hull club (the NorClub-type product); a P&I club loss-prevention head; the OUTCRY Track A warm contact (08-) | The only plausible moat (section 6) runs through this answer |
| 4 | Does class treat a protocol-aware remote-access broker as a zone-boundary device or as a CBS needing E27 certification? Would a surveyor accept a Recorder report as §4.2.6.4.4 / §4.3.1.4.4 annual-survey evidence? | A DNV or ABS cyber surveyor / class cyber specialist | Sets time-to-market and whether "regulatory acceptance" is reachable |
| 5 | Will USCG plan reviewers accept per-write records as a Subpart F logging/access-control control? Is a US-flag vessel delay coming? | USCG CG-MCP (via public industry days or a NMSAC session); a maritime regulatory lawyer at a firm that has published Subpart F FAQs | The vessel-side "why now" survives or slips 2-5 years on this |
| 6 | FTO: has the IETF draft's author (or anyone) filed claims on single-use per-write authority with pre-actuation evidence? | A patent attorney (FTO search); 12- prescreen when it lands | A blocking claim reshapes the P2 Broker |
| 7 | Will OEMs allow a third-party broker on their remote-service conduit, or void warranty? Will they decode their own commands for it? | Service/digital managers at Kongsberg, ABB or Wärtsilä; a chief engineer who has hosted OEM remote sessions | The OEM veto is the quietest kill in the set |
| 8 | Would a satcom provider resell WARRANT, or build it? What's their per-vessel cyber attach rate and price? | Partner/product managers at Marlink, KVH or Speedcast-type providers; a fleet IT manager who buys their bundle | The channel is the only way into the US small-fleet segment (section 3) |
| 9 | What does the global E26-scope fleet actually count (≥500 GT international + passenger), and how many ships have routine OEM remote access? | Clarksons/Equasis data (paid or library); a class society fleet-statistics contact | Closes the biggest unknown in the sizing |
| 10 | Is Claroty, Xage or Accenture-Dragos building per-write approval or maritime evidence packs? | Former employees and channel partners (conversation, not search) | Time-to-kill estimates in section 2 are inference until this |

## The one move this week
Run **the two co-founder conversations** (13- talk sheet), separately, without pitching. Nothing else in this memo moves until then. Questions 2-5 depend on having a domain founder in the room, and the 2026-11-15 tripwire starts now. The second-priority, parallel move needs no co-founder: put question 3 into the OUTCRY Track A underwriter call. One underwriter saying "we'd condition the cyber buy-back on that record" would be worth more than every vendor teardown so far. When a price emerges from the calls, hand the unit-economics table to **kenny** for a proper cohort/payback model. Nothing here sends or spends. Kenneth sets up every conversation.

## Where I'm uncertain
- **Every ACV, CAC, churn and margin figure is an assumption** (tagged inference). The only hard price anchors are two 2024 UK G-Cloud reseller listings and the USCG RA cost assumptions.
- The international fleet count (50-60k) and the OEM-remote fraction (30-50%) are **assumptions**. The global base of ~$200M/yr could be off by 2x either way.
- The Accenture-Dragos close is reported by one trade outlet; I haven't confirmed it from a primary.
- The Nozomi multiple is unknown (revenue undisclosed). Claroty's ~$200M revenue is single-source scraped.
- The "6,379 vessels need MFA" figure is the USCG's own cost-model population. I'm using it as a proxy for "vessels with a remote OT conduit", which is my inference.
- No delay document in the Federal Register docket is absence of evidence as of 2026-10-04. USCG could still act by other means (enforcement discretion, policy letter).
- The USCG policy-letter contents (2026-06-04, 2026-07-22) were read only via search snippets from the USCG site, not in full.
- The LMA cyber-clause PDF wouldn't extract here. The CL380 / LMA5403 language rests on NorClub (insurer, primary for its own product) and Howden (broker, 2020).
- The OPSWAT and Trout re-checks cover release notes only, not admin guides. Marketing silence isn't absence (same caveat as 11-).

## Sources
Accessed 2026-10-04 unless noted. Prior internal work is cited by filename: 01-market-structure.md, 04-critical-infra-maritime-angle.md, 06-maritime-technical-dossier.md, 08-overnight-synthesis.md, 09-enterprise-pivot.md, 11-ot-remote-access-teardown.md, 13-cofounder-talk-sheet.md, 15-products-and-services.md, learning/LEDGER.md (139 rows as generated 2026-10-03; the routing brief said 113). 12-fto-prescreen.md: absent.

1. **Federal Register, "Cybersecurity in the Marine Transportation System," final rule, 2025-01-17 (FR Doc 2025-00708, docket USCG-2022-0802).** https://www.govinfo.gov/content/pkg/FR-2025-01-17/html/2025-00708.htm. Affected population (11,222 vessels; 2,075 owners; 6,379 vessels / 1,686 owners needing MFA; 3,718 facilities / 1,372 owners), $138.7M annualized cost, the 2027-07-16 plan deadline, the delay solicitation, and the non-prescriptive logging language. Tier: primary (filing).
2. **Federal Register API, docket USCG-2022-0802 document list.** https://www.federalregister.gov/api/v1/documents.json?conditions[docket_id]=USCG-2022-0802. Only the NPRM (×2) and the final rule; no delay document. Tier: primary.
3. **USCG Maritime Commons, policy and guidance for 33 CFR 101 Subpart F (Policy Letter 01-26, WI-002, WI-003, 2026-06-04; waiver clarification 2026-07-22).** https://www.news.uscg.mil/maritime-commons/Article/4512023/. Read via search snippet only. Tier: primary (snippet).
4. **Dragos press release, Accenture transaction, 2026-06-18.** https://www.dragos.com/resources/press-release/dragos-ot-cybersecurity-with-accenture. $4.175B EV, ~$208M ARR, +53%. Tier: primary.
5. **Constellation Research / ITPro / AI Weekly on Accenture-Dragos ($27B to $59B OT market framing).** https://www.constellationr.com/insights/news/accenture-places-42-billion-bet-ot-cybersecurity-amid-mixed-outlook. Tier: trade.
6. **CyberDaily AU, "Accenture closes US$4.2 billion OT cyber security deal."** https://www.cyberdaily.au/security/13781-accenture-closes-us-4-2-billion-ot-cyber-security-deal-with-dragos-runzero-and-netrise. Headline only; single source. Tier: trade.
7. **Yahoo Finance / IT Brief, ServiceNow completes Armis.** https://finance.yahoo.com/markets/stocks/articles/servicenow-now-completes-7-75b-135707058.html ; https://itbrief.com.au/story/servicenow-completes-usd-7-75-billion-armis-acquisition. $7.75B, closed 2026-04-20, ~$340M ARR. Tier: trade.
8. **Cybersecurity Dive / MLex, Mitsubishi Electric to acquire Nozomi.** https://www.cybersecuritydive.com/news/mitsubishi-electric-buy-nozomi-networks-1b/759637/ ; https://www.mlex.com/mlex/articles/2386258. Tier: trade.
9. **SecurityWeek / IT Brief, Claroty $150M Series F, 2026-01-22.** https://www.securityweek.com/claroty-raises-150-million-in-series-f-funding/amp/ ; https://itbrief.news/story/claroty-raises-150m-to-expand-cyber-physical-security. Tier: trade.
10. **multiples.vc, Claroty and Dragos comps.** https://multiples.vc/private-comps/claroty. Revenue figures, unverified. Tier: scraped.
11. **Shift5, "Shift5 raises $75 million Series C."** https://shift5.io/shift5-raises-75-million-series-c/. Tier: primary.
12. **Ocean News / Digital Ship, Marlink acquires Port-IT (2025-11-05; 7,000 vessels).** https://oceannews.com/?p=94932 ; https://thedigitalship.com/news/maritime-satellite-communications/marlink-acquires-cybersecurity-company-port-it. Tier: trade.
13. **Digital Ship, Marlink acquires Diverto.** https://thedigitalship.com/news/maritime-satellite-communications/marlink-acquires-it-ot-security-company-diverto. Tier: trade.
14. **Wowtale, CYTUR Series A (2026-07-01).** https://en.wowtale.net/2026/07/01/234366/. Tier: trade.
15. **UK G-Cloud 14, Barrier Networks, Claroty Secure Remote Access, £2,880 per instance per year (pricing doc 2024-04-29).** https://www.applytosupply.digitalmarketplace.service.gov.uk/g-cloud/services/926698947289645. Tier: primary (government marketplace listing).
16. **UK G-Cloud 14, Integrity360, Claroty xDome, £25.30 per licence.** https://www.applytosupply.digitalmarketplace.service.gov.uk/g-cloud/services/756662757782272. Tier: primary listing.
17. **HFW, Maritime Cyber Risk Report (a third spend <$100k/yr).** https://www.hfw.com/about-us/news/maritime-cyber-risk-report-shipping-industry-remains-easy-target. Tier: trade.
18. **OPSWAT MetaDefender OT Access release notes (through 2.3.3).** https://www.opswat.com/docs/metadefender-ot-access/2.3.2/release-notes. Tier: primary.
19. **Trout Software, Access Gate v26.6 and v26.9 release notes.** https://www.trout.software/docs/release-notes/v26-6 ; https://www.trout.software/docs/release-notes/v26-9. Tier: primary.
20. **IETF Datatracker API, draft-das-ot-actuation-finality (rev 00, modified 2026-09-29, expires 2027-02-28).** https://datatracker.ietf.org/api/v1/doc/document/?name__contains=actuation-finality. Tier: primary.
21. **Norwegian Hull Club, Cyber-Attack Exclusion Buy-Back (CL380 and LMA5403 wording).** https://norclub.com/covers/special-risks/cyber-attack-exclusion-buy-back. Tier: primary (insurer product page).
22. **Howden, Marine cyber risk and insurance (2020-11-06; CL380, LMA5402, LMA5403, IG P&I supplemental).** https://www.howdengroup.com/ae-en/marine-cyber-risk-and-insurance-howden. Tier: trade.
23. **UNCTAD Review of Maritime Transport 2025 (world fleet 112,500 vessels, Jan 2025), via Breakbulk News summary.** https://breakbulk.news/unctad-review-of-maritime-transport-2025-navigating-longer-routes-rising-costs-and-industry-transitions/. Tier: trade.
24. **Maritime Executive / Cybernews, USCG and FBI investigate cyber compromises on US-bound tankers (Sept 2026).** https://maritime-executive.com/article/uscg-and-fbi-investigate-cyberattacks-on-us-bound-tankers ; https://cybernews.com/news/iran-oil-tanker-cyberattack-fbi-texas/. Tier: trade.
25. **The Register / CNBC, Maersk NotPetya ~$300M (2017).** https://www.theregister.co.uk/2017/08/16/notpetya_ransomware_attack_cost_us_300m_says_shipping_giant_maersk. Tier: trade.

Brief landed at JARVIS/wiki/raw/agents/berkshire/2026-10-04-warrant-ot-conduit-diligence.md — ready to /ingest when you want it processed.
