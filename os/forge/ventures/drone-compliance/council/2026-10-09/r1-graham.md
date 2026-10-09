# Paul Graham lens — round 1

**Restatement:** An AI "evidence desk" for the supply-chain lead or COO at a 20-200-person US drone or component maker: upload a part-number BOM, get each part mapped to Drone Dominance phase levels, Blue status, Covered List / §889 / 1260H and the FCC 65% domestic-content test, with supplier evidence requests drafted and a program-ready evidence binder returned.

## Through this lens

**1. Organic or sitcom?** Generated, not noticed. "How to Get Startup Ideas" (2012) argues that the strongest ideas come from a founder who already lives in the domain and sees what's missing, and that ideas produced by trying to think of a startup tend to be plausible and unwanted. PITCH.md l.3 says Kenneth's input was the phrase "ai-native defense company" and the wedge came from the `/scout` agent. FACTS.md §5 finds no drone or defense contact in any repo file, no mention in `compass.md`, and no defense network or clearance (PITCH.md l.15). The underlying problem is real (a payment-forfeiture clause and an FCC deadline, FACTS.md §4), but nobody on this team has felt it, so he can't tell where its edges are. The seat's direct question, "would you use it yourself this week?", gets a no: Kenneth doesn't make drones.

**2. Who, exactly, and how urgently?** The description is precise (PITCH.md l.7), and the shape is the good one: a few buyers, possibly in acute pain. FACTS.md §2 counts 49 qualifiers, 19 in Gauntlet II and 10 selectees sharing 60,000 drones (~$22-47M per vendor, pre-award estimate), plus >30 Blue-listed makers. A search summary also reports 369 submissions in the latest Blue refresh, but I didn't open the page, so the attribution is unconfirmed. Urgency from the users themselves isn't shown. The only user voice in FACTS.md is one OEM executive admitting "we don't really have that level of traceability" (§1, via scout, not re-read). That is a pain admission, not a request. Whether these makers have compliance staff is UNKNOWN (PITCH.md l.7).

**3. What do they use today, and is it bad enough to switch?** Today they use the free DCMA template plus Part E assertions, recognized assessors, vendors' self-published NDAA statements (FACTS.md §1) and Altana. Altana is not a bad substitute: it ran continuous compliance for DDP Gauntlet I ("30+ platforms in two weeks"), lets suppliers verify their tier free, and signed Unusual Machines on 2026-09-03 (FACTS.md §1). Search coverage also says it supplied the program's own supply-chain visibility analysis and is building part-level certification for Gauntlets Two to Four. I found none of the pull signals this seat looks for: no consultants selling Blue prep, no spreadsheet workaround on record. The one public small-maker complaint I found (Terraview and Skyfish, 2022) was about DIU's capacity to evaluate, not about assembling evidence. Whether Altana reaches 20-person makers is UNKNOWN (FACTS.md §7), and that one unknown is the only opening for a switch.

**4. A schlep that scares others off?** Yes, and that counts for the idea. Chasing a tier-3 magnet maker or a tier-2 cell maker for feedstock disclosures, as the prototype's drafted requests do for lines 3 and 6, is exactly the kind of tedious work "Schlep Blindness" (2012) says keeps problems open. But the schlep hasn't scared off the incumbent, which has raised ~$322M (FACTS.md §1). Its legal part (whether a part-number BOM is ITAR/CUI, and E&O exposure if a binder is wrong, FACTS.md §7) is a schlep a solo student carries worse than Altana does.

**5. The first 10 by hand, in two weeks?** Kenneth can't name them, and the route would be cold. The 10 selectees' names weren't even retrieved (FACTS.md §7). A cold list can be built from the Blue Cleared List, the 49 qualifiers and the 60+ ModalAI directory. His cold B2B record is 99 call outcomes, 53 connects and 0 booked; 0 of 1,303 deals inbound; Keel 0 of 12; WARRANT 0 conversations (FACTS.md §5). "Do Things That Don't Scale" (2013) would mean building one maker's binder by hand. That asks a defense supplier to hand an unknown freshman the BOM of a DoD aircraft while its export status is unresolved. The prototype can't stand in for that. It never opens a file, and every run maps the same fictional 14-line sample, so a target user can watch a demo but can't use it.

**6. What weekly metric would show it's working?** Real part-number BOMs received per week, then binders delivered per week. Discovery calls booked is an input, not growth ("Startup = Growth", 2012). Until one maker hands over a real BOM, there is nothing to measure.

**On the prototype itself.** It is honest and well aimed. On the sample it reports "2 parts fail, 7 are waiting on evidence, 5 are clear" and "36% verified US." It also says the covered-country radio and ESC (25% of cost) "decide it, not the paperwork." That last line raises a question this seat can't answer: for some makers the urgent want may be compliant parts, not a binder. That is unknown.

## The deciding reason

This seat's INVEST bar is visible pull from a narrow user group plus a hand-made route to the first ten. The pitch has neither. An agent derived the idea from a theme; Kenneth didn't notice it. FACTS.md shows no user asking, hacking a workaround or paying for a bad substitute. The one paid substitute on record is Altana, which sits inside the program's own verification. And Kenneth has no route to ten drone supply-chain leads except cold outreach, where his recorded conversion is zero. The problem is real. The evidence that these users want this from him is absent, and the burden of proof sits with the pitch.

```vote
{
  "seat": "graham",
  "round": 1,
  "restatement": "An AI evidence desk for the supply-chain lead or COO at a 20-200-person US drone or component maker: upload a part-number BOM, get each part mapped to Drone Dominance phase levels, Blue status, Covered List/§889/1260H and the FCC 65% domestic-content test, with supplier evidence requests drafted and a program-ready evidence binder returned.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "PITCH.md l.3: Kenneth's words were 'ai-native defense company'; the wedge came from the /scout agent, not from him",
    "FACTS.md §5: no repo file names a defense or drone contact; compass does not mention defense or drones; PITCH.md l.15 no defense network, no clearance",
    "FACTS.md §1: the only user voice is one OEM executive quote via scout, not re-read ('We don't really have that level of traceability'); compliance staff UNKNOWN",
    "FACTS.md §1: Altana ran continuous compliance for DDP Gauntlet I, '30+ platforms in two weeks', suppliers verify free, Unusual Machines signed 2026-09-03",
    "https://insideunmannedsystems.com/scaling-what-works-drone-dominance-moves-from-demand-signal-to-industrial-reality/ (search summary, page not opened: Altana provided supply-chain visibility analysis to the program in Gauntlet One and is building part-level certification for Gauntlets Two-Four)",
    "https://dronelife.com/2022/02/12/ndaa-compliant-us-drone-manufacturers-petition-congress-to-remove-blue-suas-requirement-from-gsa (the small-maker complaint on record was DIU evaluation capacity, not evidence assembly); a search for paid Blue UAS prep consultants found none",
    "FACTS.md §5: cold B2B record 99 call outcomes, 53 connects, 0 booked; 0/1,303 inbound; Keel 0/12; WARRANT 0 conversations",
    "FACTS.md §7: the 10 Gauntlet II selectees' names not retrieved; whether makers would upload BOMs UNKNOWN; ITAR/CUI status of a part-number BOM unresolved",
    "prototype: never opens a file; every run maps the same fictional 14-line sample BOM ('2 parts fail, 7 are waiting on evidence, 5 are clear'), so it can be demoed to a user but not used by one"
  ],
  "falsifier": "Three or more supply-chain leads or COOs at named 20-200-person DDP or Blue-applicant makers describe, in specifics, chasing tier-2/3 supplier evidence by hand today (spreadsheets, email, a hired consultant), say Altana or the program doesn't produce their binder for them, and at least one sends a real part-number BOM for a hand-built binder.",
  "kill_condition": "By 2026-10-23, zero of 20 named target makers sends a real part-number BOM or describes a current hand-built workaround, or the calls show the program and Altana already produce the maker's evidence package at no cost to the maker.",
  "test": "In 14 days, build a list of 20 named supply-chain leads or COOs at 20-200-person makers from the Blue Cleared List, the 49 DDP qualifiers and the ModalAI directory. Hand-deliver a walkthrough of the prototype with one offer: one real BOM's evidence binder, built by hand, free. Pass: at least 3 of 20 ask when it ships or offer a real BOM, and at least 1 BOM actually arrives. Kill: 0 BOMs.",
  "changed": false,
  "new_evidence": ""
}
```
