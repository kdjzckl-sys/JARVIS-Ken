---
owner: forge (ANVIL)
date: 2026-10-04
type: R0 CRA Readiness Review kit: review template + mock 24-hour drill script
governing decision: decisions/2026-10-04-warrant-kill-condition.md (STAGED, pending Kenneth)
status: DRAFT, DO NOT RUN. Under the decision, no review runs before the co-founder gate clears. This is desk work only.
---

# CRA Readiness Review kit (R0)

## 0. Rules that override everything below (read first)
1. **Not before the gate.** No review runs until a co-founder with 5+ years in PSIRT, AppSec or vuln management has committed (decision §2.3, §2.8). The facilitator is that co-founder, not Kenneth alone. A maker's security lead will judge the drill by who runs it.
2. **We never receive their data.** Receiving customer SBOM or vulnerability data before a co-founder, a legal entity and E&O cover all exist **kills WARRANT** (decision §2.7, hard stop). So, in this kit:
   - **No files are received.** No SBOMs, scanner exports, vuln lists, ticket exports or screenshots of internal systems. If one is offered, decline it on the call and note the decline.
   - Everything we record is **what they tell us about their process**, at the level of "do you have an SBOM per product: yes / partial / no". Never the contents.
   - The drill uses **one public CVE** from CISA's Known Exploited Vulnerabilities (KEV) catalog. Their answer to "is it in your build?" is recorded as yes / no / don't know, plus how long it took. Never which product or version.
   - Notes live in the review record (section 2), stored nameless in `learning/calls.jsonl` per the existing hand-back rule. Company names stay in Kenneth's own notes, never in the repo.
3. **No commitments.** No SLA, no "we'll watch this for you", no on-call promise. An R1 commitment before co-founder + entity + E&O is also a hard-stop kill.
4. **Not legal advice.** Say it at the start and in the written read. Article references are for orientation.
5. **It's free** (Kenneth's standing call). Never let free become a reason to skip qualification: a free yes counts as zero signal (decision §2.6).

---

## 1. Qualify before booking (5 questions, by email or 10 min on the phone)
Book only if all of these are true:
- [ ] They make a product with digital elements (hardware with software, or software) that's sold in the EU.
- [ ] No dedicated PSIRT, or one that's clearly overloaded.
- [ ] The person on the call owns product security or would be on the hook when the 24-hour clock starts.
- [ ] They can get the people who'd actually handle a report into a 90-minute session.
- [ ] They accept that we'll receive no files and that this isn't legal advice.

---

## 2. Review template (the record we keep, one per review)

```
review_id:            R0-YYYYMMDD-NN      (no company name)
date:
facilitator:          (co-founder initials)
archetype:            connected-device | industrial-equipment | software | other
size band:            <50 | 50-250 | 250-1000 | 1000+ employees
psirt:                none | part-time | dedicated-but-overloaded | dedicated
who attended (roles only):

A. PRODUCT INVENTORY (their words, no files)
   products sold into EU (count, approx):
   SBOM per product:            yes | partial | no
   SBOM generated how:          build tool | manual | vendor-supplied | none
   oldest product still supported (years):
   third-party / open-source share: high | medium | low | don't know

B. REPORTING CHAIN
   ENISA SRP primary representative named:     yes | no | don't know
   secondary representatives (count, max 20):
   EU Login with MFA set up for them:          yes | some | no | don't know
   where a vuln report first lands:            security@ | support | sales | GitHub | bug bounty | don't know
   path from "first lands" to representative:  (describe, roles only)
   out-of-hours coverage:                      yes | no
   who decides "actively exploited":           (role)
   who decides "it's in our build":            (role)

C. FIX PATH
   time to ship a fix for a critical (their estimate):
   can they ship to devices in the field:      OTA | manual | customer-applied | can't
   how they prove a fix is closed today:       test + evidence | ticket closed | nothing

D. DRILL RESULTS (from section 3)
   T_aware -> T_exploited_call  (min):
   T_aware -> T_in_build_call   (min):
   in-build answer:             yes | no | don't know
   T_aware -> T_draft_warning   (min):
   would have met 24h:          yes | no | unclear
   blockers named (their words):

E. WHAT THEY USE / PAID (past tense only)
   tools today for vuln handling / CRA:      (category only; names OK if they volunteer)
   last vuln response: what did it cost (hours or $), who did it:
   have they seen a CRA product or service:  yes | no   (if yes, which category)

F. SIGNAL (filled by facilitator after the call)
   named a gap the incumbents miss:          yes | no   (quote it)
   asked about R1 / pricing unprompted:      yes | no
   next step they proposed (their words):
   priced LOI discussed:                     no | yes, amount + start date   (only after the co-founder gate)
```

---

## 3. Mock 24-hour drill script (90 minutes, compressed)

**Purpose:** time the four judgments the CRA clock depends on, using a public CVE, without touching their data.

**Before the session (facilitator, about 20 min):**
1. Pick **one CVE added to CISA KEV in the last 90 days**, in a component widely embedded in their archetype (e.g. an open-source TLS library, an embedded Linux userland tool, a common RTOS network stack). Use the KEV entry and the vendor advisory only. Don't pick a CVE in their own product.
2. Print the KEV entry, the vendor advisory and its EPSS score (the Exploit Prediction Scoring System, a public estimate of exploitation likelihood).
3. Re-read CRA Article 14(1)–(2) on EUR-Lex for the current wording of what each notification must contain. *ANVIL's summary below is from memory, so verify it before the first live run.*

**Opening (5 min), said roughly like this:**
"We're going to run the first day of a CRA report as if it were real, using a public vulnerability. We won't look at your systems or take any files; just tell us what you'd do and how long it would take. This isn't legal advice. Any 'I don't know' is the most useful answer you can give us."

| Clock (simulated) | Real time | Inject (read aloud) | Questions | Record |
|---|---|---|---|---|
| **T+0** | 0:05 | "A researcher emails your support inbox: [CVE id] is being exploited in the wild. They think your product uses [component]." | Where does this email land? Who sees it first? When does the 24-hour clock start for you? | Role chain; time to reach the right person |
| **T+2h** | 0:15 | "It's on the KEV list. Here's the vendor advisory." | Who decides it's *actively exploited* under the CRA? What evidence do they use? | T_exploited_call; the evidence source |
| **T+6h** | 0:30 | "Engineering asks: are we actually shipping the affected version?" | How do you find out, using what? How long? Which products and versions in the field? (Answer yes / no / don't know only.) | T_in_build_call; method (SBOM, grep, ask vendor, don't know) |
| **T+12h** | 0:45 | "It's in at least one shipping product." | Who's your SRP representative? Are they reachable now? Is their EU Login with MFA working? What goes in the early warning? | T_draft_warning; rep readiness |
| **T+20h** | 0:55 | "Legal asks whether you can wait for more facts." | What's the cost of filing late vs filing incomplete? Who decides? | Decision owner; hesitation points |
| **T+72h** | 1:05 | "The full notification is due." | What do you know now that you didn't at 24h? Who writes it? | Gaps between the 24h and 72h states |
| **T+fix** | 1:15 | "A fix is ready. The 14-day final report clock starts." | How do you prove the fix is closed in the field? What evidence would you attach? | Closure-evidence method (or none) |

**Debrief (10 min):** read back the four timings. Ask:
1. "Would you have made 24 hours?"
2. "What was the slowest step?"
3. "What did your last real vulnerability response cost, and who did it?" (past tense)
4. "Have you looked at any CRA product or service? What did it miss?"

Don't pitch R1. If they ask what WARRANT does, describe it in one sentence and stop.

**ANVIL's summary of Article 14 content (verify before use):**
- **Early warning, 24h:** that an actively exploited vulnerability or severe incident exists, and where applicable the Member States where the product is made available.
- **Notification, 72h:** general information on the product, the nature of the exploit and vulnerability, and any corrective or mitigating measures taken or that users can take.
- **Final report, 14 days after a fix or mitigation is available:** a description of the vulnerability, including its severity and impact; information on any malicious actor, where available; and details of the security update or other corrective measures.

---

## 4. The written read (what they keep, about 2 pages)
1. **Your clock:** the four drill timings against the 24h / 72h / 14-day deadlines, as a simple timeline.
2. **The three slowest steps**, in their words.
3. **Reporting-chain gaps:** representative readiness, EU Login and MFA, out-of-hours coverage.
4. **Fix and closure:** how they'd prove a fix is closed, and what's missing.
5. **2027-12-11 flags:** Annex I vulnerability-handling items (e.g. SBOM, coordinated disclosure policy, security updates over the support period) to look at before full application. Orientation, not advice.
6. Footer: "Concept-stage review. Not legal advice. No customer data was received."

No pricing, no R1 offer and no logo in the read.

---

## 5. What a review must teach us (maps to the kill condition)
- **Leg (b) evidence:** a priced LOI, signed *after* the lead has seen CVD Portal and Finite State, and only after the co-founder gate. The review sets that up; it doesn't produce it.
- **Ford's suggested intermediate signal** (not adopted, but logged): 3 of 5 leads name a gap the incumbents miss and book a dated scoping call with the budget owner. Record it in section F anyway, so the data exists if the Board revisits.
- **Feeds the CRA sizing sheet** (decision Unresolved #3): archetype, size band and "last response cost" across reviews give the first real price and size anchors.
