# Steve Jobs lens — round 1

**Restatement:** An AI evidence desk for 20-200-person US drone and component makers. They upload a part-number BOM and see which parts fail or lack proof under the Drone Dominance Program's phased supply-chain rules, Blue UAS, the FCC Covered List / 65% US-content test and §889/1260H. The tool then drafts supplier evidence requests and builds a submission binder.

## Through this lens

**What the prototype shows** (`prototype/index.html`, opened and read). The first screen has the headline "Drop in a BOM. See which parts won't pass, and who owes you proof," a drop zone, and a "Use the sample BOM" button. The action runs about 2.5 seconds of simulated reading across 14 fictional lines and lands on one sentence: "2 parts fail, 7 are waiting on evidence, 5 are clear." Below it are three panels:
- an 11-column matrix (P2/P3/P4, Blue, Covered List, evidence pins, status), with tier-2/3 parts indented under their parents;
- a US-content bar showing 36% verified of a $1,077 BOM and a 58% best case, under the 65% line;
- a phase-rules panel.

"Build evidence binder" then produces four binder sections and a still-open list (4 supplier requests, 1 internal task, 2 design decisions). It also gives four copyable email drafts marked "Drafted, not sent" and a CSV download. Every rule, threshold and template column is labelled illustrative. The binder says: "Columns are illustrative, not the program's real template."

1. **The one moment.** The core moment is the result sentence plus the US-content verdict, which says the covered-country radio and ESC are 25% of cost, "so they decide it, not the paperwork." That line is the best thing on the page, a finding a COO would act on. But the moment is functional, not delightful, because it is bought with fiction that hides the hard part:
   - The sample has 32 of 37 documents already "on file," while FACTS §1 quotes an OEM executive: "We don't really have that level of traceability" [S28].
   - The tier-2/3 gaps that sink a submission (magnets, cells, board fab) end in an email asking the tier-1 supplier to "request them on our behalf, or put us in touch."

   On FACTS' own evidence, a real maker's first run would be mostly amber, and the payoff would be a list of emails to send. (This is an inference.)
2. **One sentence a non-expert understands.** Yes. The hero headline does it in 12 words, and a non-expert gets it. Under this lens it is the strongest part of the pitch.
3. **What Kenneth cut.** Nothing.
   - PITCH.md l.9 stacks six checks: DDP phase levels, Blue, the Covered List, §889, 1260H and domestic content. On top of those come document reading, supplier chasing, the template, the binder and re-checks when a list changes.
   - Line 7 names three buyer types and line 13 names three revenue models.
   - Neither the pitch nor the prototype names one thing v1 refuses. The prototype's "This prototype doesn't" footer lists build limits, not product refusals.

   Per Isaacson (*Steve Jobs*, ch. 25), focus took the form of a 2x2 grid of four products cut out of a sprawl. Here the sprawl sits inside one product, and also across the founder's line. The registry holds 25 ventures, and WARRANT, another compliance product, has 0 conversations (FACTS §5).
4. **Experience first, or technology first?** Technology and category first. Kenneth's only words are "ai-native defense company" (PITCH.md l.3). That is a technology label plus a sector. The wedge was found afterwards by a scout pass, not by anyone watching a supply-chain lead fill in a DCMA template. The 1997 WWDC Q&A argues the reverse order: start from the customer experience and work back to the technology. FACTS §4 also finds no technology change behind the timing (UNSOURCED there), so "AI-native" is where the idea started, not the reason it works now.
5. **Would someone show it to a friend unprompted?** Unknown. The US-content verdict is the line most likely to get forwarded to a CEO, but its numbers are fictional and no target user has seen the prototype.

**End-to-end control.** Per Isaacson, Jobs got simplicity by owning the whole experience. Here the product would own only the middle of an experience that others start and finish:
- The output format is a free government template (DCMA BOM template, FACTS §1).
- The pass/fail rules belong to the program.
- Acceptance happens in the program's verification step, where Altana already sits (Gauntlet I continuous compliance, FACTS §1).

The BusinessWeek (1998) idea that the product leads customers to what they want hardly applies when the regulator fixes the deliverable. In that category the experience isn't the product; correctness and acceptance are, and the prototype can show neither.

**The question this seat puts to Kenneth:** what are the three things v1 will not do? The pitch has no answer.

## The deciding reason

Nobody has said no to anything. Kenneth gave a category label and a scout supplied the wedge. The result spans six checks, three buyer types and three revenue models without a single stated refusal. Under this lens that product hasn't been focused yet, and focusing is the founder's job, not a scout's. The prototype is well made and its core moment lands in under 30 seconds, but that moment rests on pre-filled evidence and illustrative rules, and the hard step (getting tier-3 proof) is a copyable email.

```vote
{
  "seat": "jobs",
  "round": 1,
  "restatement": "An AI evidence desk where a 20-200-person US drone or component maker uploads a part-number BOM, sees which parts fail or lack proof under DDP phase rules, Blue UAS, the FCC Covered List/65% US-content test and §889/1260H, and gets drafted supplier evidence requests plus a submission binder.",
  "vote": "PASS",
  "confidence": "MEDIUM",
  "evidence": [
    "PITCH.md l.3: Kenneth's words are only 'ai-native defense company'; the wedge 'came from the /scout pass ... not from Kenneth'",
    "PITCH.md l.7, l.9, l.13: three buyer types, six regimes plus chase/template/binder/re-check, three revenue models, and no list of what v1 will not do",
    "prototype: first screen 'Drop in a BOM. See which parts won't pass, and who owes you proof.' then 'Use the sample BOM', then about 2.5s later '2 parts fail, 7 are waiting on evidence, 5 are clear.' Core moment is clear in under 30 seconds",
    "prototype: the sample has 32 of 37 documents pre-'on file'; tier-2/3 gaps (magnets, cells, PCB fab) resolve to a 'Drafted, not sent' email asking tier 1 to 'request them on our behalf, or put us in touch'",
    "prototype: every phase rule, threshold and template column is labelled illustrative; the binder says 'Columns are illustrative, not the program's real template'",
    "FACTS.md §1: OEM executive, 'We don't really have that level of traceability' [S28]; the DCMA BOM template is free; Altana already offers BOM upload, a Product Passport and free supplier verification, and ran DDP Gauntlet I continuous compliance",
    "FACTS.md §5: the registry holds 25 ventures; WARRANT, a compliance product, has 0 conversations"
  ],
  "falsifier": "Two things together would flip this to INVEST. First, a Kenneth-written v1 scope that cuts to one buyer, one regime and one deliverable, with at least three named refusals (e.g. no FCC-ID filers, no supplier-verification network, no entity-list screening). Second, at least 2 target users confirming that their real tier-1 certificates of origin and invoices are on file, so a real first run fills the matrix instead of producing a list of emails.",
  "kill_condition": "By 2026-10-23, Kenneth has not written the three things v1 will not do, or fewer than 3 of 5 target users in unguided sessions converge on one single check they would pay for. Either one means the product has no core and the idea is dead.",
  "test": "By 2026-10-23, after Kenneth writes the three refusals, run 5 unguided screen-share sessions on the existing prototype with supply-chain leads or COOs at US drone or component makers (DDP qualifiers or Blue UAS applicants). Pass: at least 4 of 5 reach the binder without help, at least 3 of 5 independently name the same single check (e.g. DDP Phase 3 cell/magnet evidence) as the one that would cost them payment, and at least 2 ask to run their own BOM or forward it to a colleague.",
  "changed": false,
  "new_evidence": ""
}
```
