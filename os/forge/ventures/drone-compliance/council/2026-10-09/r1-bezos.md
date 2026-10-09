# Bezos lens — round 1

**Restatement:** An AI evidence desk for 20-200-person US drone and component makers. The maker uploads a part-number BOM, and the tool maps each line against the Drone Dominance Program phase levels, Blue UAS status, FCC Covered List and 65% domestic-content exposure, and the §889/1260H screens. It drafts evidence requests to suppliers and returns the program's BOM template plus an evidence binder. It would be sold per SKU and per submission, with suppliers paying once to be verified.

Sources this lens draws on: the PR/FAQ method as documented in *Working Backwards* (Bryar and Carr, 2021), the 1997 shareholder letter (long term, customer obsession), the 2016 "Day 1" letter (customer over competitor, resist proxies, embrace external trends), the 2015 letter (Type 1 vs Type 2 decisions), the 2012 re:Invent remarks on what won't change in ten years, and Amazon's flywheel (after Collins, *Good to Great*). Everything below paraphrases them. Nothing is quoted from Bezos.

## Through this lens

**1. The press release, in the customer's words: benefit or feature?**
The *Working Backwards* PR/FAQ method says to write the launch release first, with a customer quote, and drop the product if the release wouldn't excite that customer. Here is my best draft. Headline: *"Small US drone makers can prove their supply chain in days, so a won Drone Dominance order actually gets paid."* Hypothetical customer quote: *"We'd won the order, then found out the magnets in our motors came from a company we'd never heard of. It found that in an hour and wrote the email."* The headline is a real, felt benefit. PITCH.md l.5 cites the RFS saying non-compliance "may result in … forfeiture of payment", and FACTS.md §2 puts per-vendor Phase II orders at roughly $22-47M (a trade estimate).

The FAQ is where it fails. **No real customer is quoted, because none has been spoken to.** PITCH.md l.3 says the wedge "came from the `/scout` pass … not from Kenneth", l.7 says the buyer's compliance staffing is UNKNOWN, and l.13 says the price is UNKNOWN. The only real customer voice in the file is second-hand trade press: an OEM executive saying "We don't really have that level of traceability" (FACTS.md §1, S28 via scout). That is a complaint about *visibility at tiers 3-5*, not about filling in a template.

**2. Which need won't change in 10 years?**
The durable need passes. A defense hardware maker will still need to prove where its parts come from to a government buyer, and will still want that to cost fewer staff hours and produce fewer surprises at delivery. FACTS.md §2 and §4 list several policies pushing in the same direction: EO 14415 (tracing to raw-material origin), §5949 (chips, 2027-12-23), §842 (batteries, 2028-01-01) and the FCC Covered List. The 2016 letter's advice to embrace external trends counts in the pitch's favour here. The *instrument* the product is built on is less stable. The FCC exemption date has already moved from 2027-01-01 to 2028-01-01, and the DDP phase schedule was never read in primary form (FACTS.md §4, §7). So the need underneath is durable and the wedge on top of it is perishable.

**3. Customer-obsessed or competitor-obsessed?**
It is neither. It is **regulation-obsessed**. The pitch reasons from the rules (RFS, FCC, Covered List) to a buyer it hasn't met. The 2016 letter warns against managing to a proxy, and here the rulebook is standing in for the customer. To the pitch's credit, it doesn't attack competitors.

**4. The flywheel: which loop gets stronger with every customer?**
The pitch names a plausible loop (PITCH.md l.13). Each OEM's evidence requests get suppliers verified, so the next OEM's BOM arrives partly pre-verified, so the binder is faster and cheaper, which brings more OEMs. Three things break it:
- **The incumbent already runs this loop.** Altana's DDP page describes BOM upload "once into a shared catalog", suppliers verifying "without a separate subscription", and a verified supplier carrying forward to the next platform. It runs AUVSI's Green UAS supply-chain layer and says it handled DDP Gauntlet I, "certifying 30+ platforms in two weeks" (FACTS.md §1, S1).
- **The prototype doesn't contain the loop.** The supplier request cards read "Drafted, not sent", and the footer says "you review each draft and send it from your own mail." Suppliers never touch the product, so nothing compounds across customers. As built, every customer costs the same to serve, which is an instant-PASS pattern for this seat.
- **The closest analogue died on exactly this kind of loop.** TradeLens shut because, in Maersk's stated reason, "the need for full global industry collaboration has not been achieved" (FACTS.md §3).

**5. Two-way door?**
The ask is a two-way door: 10 discovery calls in 2 weeks (PITCH.md l.17). Under the 2015 letter's framing that lowers the bar to try. The doors right behind it are heavier. Hosting customer BOMs runs into the ITAR/CUI question, and liability for a wrong binder is UNKNOWN (FACTS.md §7). Both are Type 1 commitments that a "yes" would reach within weeks.

**Fact checked for this vote** (search 1 of 3, plus one page fetch). The program's own buyer pays for verification. In March 2026 the Program Office for U.S. Army UAS contracted SpiderOak to "perform supply chain analysis and cybersecurity assessments for multiple vendors" in the Drone Dominance Program, including "component provenance" (https://spideroak.com/?p=5477). The page doesn't say who pays per assessment. So for the highest-pain customers (the 10 Gauntlet II selectees, FACTS.md §2), the program has hired one assessor, and Altana says it ran another layer. The FCC 65% filers outside DDP have no program-funded assessor, but their count is UNKNOWN (FACTS.md §2).

**What the user actually sees.** The prototype opens on "Drop in a BOM. See which parts won't pass, and who owes you proof." One action, "Use the sample BOM", produces "2 parts fail, 7 are waiting on evidence, 5 are clear", then "Build evidence binder". The result is a four-section binder, a CSV download, 4 supplier requests drafted and 0 sent, 1 internal task, and 2 design decisions. Its own US-content panel works out to 36% verified US, and 58% even if every unverified part proves US. The panel's conclusion reads: "The covered-country radio and ESC are 25% of cost, so they decide it, not the paperwork." Read as a press release, the product's own demo says the customer's deciding problem is a part swap, which this product doesn't do.

## The deciding reason

The release only holds up as far as its headline. The headline benefit is getting a won DDP order paid. For the buyers who feel that most, the program's contracted assessor (SpiderOak, PMO UAS, March 2026) and Altana's free supplier verification through AUVSI are already working on it. Altana also already turns the same supplier-reuse flywheel the pitch names. What this product adds in its own prototype is a drafted email asking a tier-1 supplier to chase a tier-3 one, plus a result panel admitting that the covered parts, not the paperwork, decide the outcome. With no real customer quoted anywhere and the wedge written by a scout agent, there is no release a customer would forward yet, and a cheap two-way door doesn't make up for that.

```vote
{
  "seat": "bezos",
  "round": 1,
  "restatement": "An AI evidence desk for 20-200-person US drone and component makers: upload a part-number BOM, get each line mapped against DDP phase levels, Blue UAS, the FCC Covered List / 65% domestic-content test and §889/1260H screens, plus drafted supplier evidence requests, the program BOM template and an evidence binder; sold per SKU and per submission, with suppliers paying once to be verified.",
  "vote": "PASS",
  "confidence": "MEDIUM",
  "evidence": [
    "PITCH.md l.3: the wedge 'came from the /scout pass ... not from Kenneth'; l.7 buyer compliance staffing UNKNOWN; l.13 price UNKNOWN. No real customer is quoted anywhere.",
    "FACTS.md §1: the only customer voice is trade press via scout, an OEM exec: 'We don't really have that level of traceability' (S28). The pain is tier-3-to-5 visibility, not template-filling.",
    "FACTS.md §1 (S1): Altana takes BOM upload 'once into a shared catalog', suppliers verify 'without a separate subscription', and it ran DDP Gauntlet I compliance 'certifying 30+ platforms in two weeks'. The supplier-reuse flywheel already belongs to the incumbent.",
    "https://spideroak.com/?p=5477: PMO UAS contracted SpiderOak (2026-03-03) to 'perform supply chain analysis and cybersecurity assessments for multiple vendors' in DDP, covering 'component provenance'. The buyer already funds verification.",
    "prototype: US-content panel: 36% verified, 58% best case, 'The covered-country radio and ESC are 25% of cost, so they decide it, not the paperwork.'",
    "prototype: supplier requests are 'Drafted, not sent'; 'you review each draft and send it from your own mail'. Suppliers never enter the product, so no loop compounds across customers.",
    "FACTS.md §3: TradeLens shut because 'the need for full global industry collaboration has not been achieved'.",
    "FACTS.md §4: the FCC exemption date has already moved from 2027-01-01 to 2028-01-01. The durable need sits under a moving wedge."
  ],
  "falsifier": "At least 4 of 10 supply-chain leads or COOs at US drone or component makers, shown the program-funded assessors and Altana as alternatives, say unprompted that they'd pay for this and name a cost they bear today that it replaces (staff hours, consultant or assessor fees). Or evidence that FCC 65% domestic-content filers outside DDP, who have no program-paid assessor, number 100+ and are reachable.",
  "kill_condition": "By 2026-10-23, fewer than 4 of 10 target supply-chain leads say unprompted that they'd pay or switch and name what they'd stop using, or fewer than 10 such conversations can be held at all.",
  "test": "Write the one-page PR/FAQ, including the FAQ 'The program already pays an assessor and Altana verifies suppliers free through AUVSI, so why pay you?', and put it in front of 10 supply-chain leads or COOs at US drone or component makers (DDP qualifiers, Blue UAS applicants, new FCC-ID filers) by 2026-10-23. Pass: at least 4 of 10 say unprompted that they'd pay or switch and name the specific cost they'd stop bearing. Below 4: dead.",
  "changed": false,
  "new_evidence": ""
}
```
