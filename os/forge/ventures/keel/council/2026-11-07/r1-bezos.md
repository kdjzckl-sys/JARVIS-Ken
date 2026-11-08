# Bezos lens — round 1

**Restatement:** Keel is a phone-first app for founders and executives with no human EA. The founder talks one or more assistants into existence by voice (for example, Pipeline for lead follow-up). Keel writes each one a one-page charter he can edit. Each assistant tracks, remembers and holds time on its own, and drafts anything addressed to another person for a one-tap send. Price: $20-50/user/mo.

Lens sources: the PR/FAQ method in *Working Backwards* (Bryar and Carr, 2021, ch. 5: write the press release and FAQ before building, and don't build if the release doesn't excite a customer); the 1997 letter (obsess over customers); the 2016 "Day 1" letter (customer obsession over competitor obsession, resist proxies); the 2015 letter (one-way vs two-way doors); the 2012 re:Invent remark about building on what won't change; and Amazon's flywheel, after Collins's *Good to Great*. All of these are paraphrased. None is quoted.

## Through this lens

**1. The press release, in the customer's words.** Here is the best release the snapshot supports:
> *Keel: talk for two minutes, and your leads stop dying after the first email.* A founder who does his own cold outreach describes out loud the assistant he wants. Keel writes it a one-page charter. From then on it remembers every lead and what was promised, flags the ones gone quiet, holds a slot on his calendar, and drafts each follow-up for one tap. Nothing goes out under his name without that tap.

The headline is a benefit a customer would feel, and the snapshot shows it well: the activity strip says "Left Marisol Vega alone: she asked for no follow-up before Jan 6", and a spoken "make it five days" adds a new draft to the queue. The customer quote slot is empty, though. The only founder on the page is invented ("Rae Calder, an invented founder", snapshot footer). PITCH.md says "What they do today. UNKNOWN. No founder conversation is logged", and USE-CASES.md says "no founder has validated any of it".

The FAQ is where the release breaks. The first external question is "I already have a sequencer." Pipedrive steps become drafts when "Send automatically" is off. Apollo has "Manual email" steps. A HubSpot manual email task "will not be sent automatically" (FACTS A2). The second is "I already pay $20 for Claude Pro." Duet sets up by "text or voice" and waits for approval before it "sends a message, makes a payment, signs a document, or deletes anything" (FACTS A1, though Duet is a US-only waitlist preview). The third is "where does my voice go?" Anthropic's API takes no audio, and default Chrome speech goes to a web service (FACTS §2), which strains the "never leaves Anthropic" promise.

Keel's only honest answer to the first two questions is the interface: a page you can read, and several named assistants. That is a feature the company is proud of, not a benefit a customer has asked for.

**2. The need that won't change in 10 years.** Two needs here will still matter in 2036: follow-through on every lead and every promise, and control over what goes out under your own name. Both are durable, and the snapshot's locked "Never" lines express the second one well. What v2 changed is the part that isn't durable to Keel. Voice and conversational setup is being absorbed into platforms that already ship it (Duet, Lindy's "Describe what you need in a conversation", FACTS A1).

**3. Customer-obsessed or competitor-obsessed?** It isn't competitor-obsessed, which is to its credit. It isn't customer-obsessed either. Every v2 product line is Kenneth describing his own system ("similar to how i created you", PITCH line 9), and "Why him" rests on JARVIS. Per the 2016 letter's warning about proxies, the evidence offered is process: vitest 312/312, 186/186 mutants, an ultron gate. The gate's own closing line is "A hosted build is not demand" (FACTS §7). The answer to a KILL whose gap was "no customer" was a product revision, with the founder test still at 0 of 10 (FACTS §7).

**4. The flywheel.** The snapshot shows a real loop, but only inside one account. It reads 30 days of sent mail and builds memory lines, which sharpen the drafts (Marisol is left alone). Each Approve or Kill teaches it ("won't draft this one again"). Trust then leads the founder to add assistants, and the roster already suggests Calendar and Investors. Nothing compounds across customers. Charters aren't shared, drafts go out under the founder's name, and pooling mail data would break the privacy promise. Where the founder already uses a CRM, the memory compounds there: the HubSpot chip says Pipeline "keeps its own list of leads from your mail" only "until" HubSpot is connected. So every new customer costs the same to win, which matches one of this lens's instant-PASS patterns.

**5. Two-way door?** The test is a two-way door. It costs $0, and the snapshot already exists. The ask ("Build time; hours per week UNKNOWN", PITCH line 37) is a one-way door for at least a month. It needs voice capture that keeps the Class A promise (FACTS §2: no audio in Anthropic's API, and Edge's local model is Canary/Dev only). It also needs Google restricted-scope verification with an annual third-party assessment, Slack Marketplace approval or a limit of 1 request per minute, and a Stripe App (FACTS §3). Each assistant in the USE-CASES "Needs" column adds more of this. The bar for that door is high, and nothing in the pitch clears it.

## The deciding reason

The PR/FAQ is meant to be tested on customers before anything is built. This re-pitch answers a KILL whose deciding gap, for this seat, was "no customer to quote" by changing the product, and PITCH.md says outright: "There is no new customer fact." The release I can write has a durable, felt benefit, leads that stop dying after the first email, but customers already get that from their sequencer or from Duet. What is new in v2 (talking an assistant into existence, a readable charter, several assistants) is a feature modeled on Kenneth's own JARVIS, and its customer quote would have to be invented. The next step should be the cheap, ratified two-way-door test, not build time.

```vote
{
  "seat": "bezos",
  "round": 1,
  "restatement": "Keel is a phone-first app where a founder or executive with no human EA talks one or more assistants (e.g. Pipeline for lead follow-up) into existence by voice; Keel writes each an editable one-page charter, and each assistant tracks, remembers and holds time on its own while drafting anything addressed to another person for a one-tap send, at $20-50/user/mo.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "PITCH.md line 7: 'the product changed. There is no new customer fact.'",
    "PITCH.md line 20: 'What they do today. UNKNOWN. No founder conversation is logged.'",
    "USE-CASES.md line 3: 'no founder has validated any of it'",
    "FACTS.md §7: 'Founder test 0/10. The TEST.md log has 10 blank rows and a blank score'; ultron: 'A hosted build is not demand.'",
    "FACTS.md A1: Claude Duet sets up 'through text or voice' and waits for approval before it 'sends a message, makes a payment, signs a document, or deletes anything'; included in Pro/Max/Ultra (US waitlist)",
    "FACTS.md A1: Lindy 'Describe what you need in a conversation'; 'Anything with outside impact waits for your OK'",
    "FACTS.md A2: Pipedrive sequence steps have a 'Send automatically' toggle and are drafts with it off; Apollo has 'Manual email' steps; a HubSpot manual email task 'will not be sent automatically'",
    "FACTS.md §1 summary: no product found turning a spoken setup monologue into rules the user can read and edit (the one unclaimed element, an interface, not a validated benefit)",
    "FACTS.md §2: Anthropic's API takes no audio; Chrome's default Web Speech sends audio to a web service",
    "prototype: PROTOTYPE-SNAPSHOT.html shows the only founder as invented ('Rae Calder, an invented founder'); the HubSpot chip says Pipeline keeps its own lead list only 'until' HubSpot is connected; the roster suggests Calendar and Investors but adding a fourth 'isn't part of this prototype'"
  ],
  "falsifier": "At least 4 of 10 named founders who do their own outbound and have no EA (not friends of the project), shown a one-page PR/FAQ plus the snapshot, say unprompted that they would pay $20+/mo or switch, and name what they would stop using (their sequencer, Duet, a VA, or a manual habit). Or any non-friend founder pre-orders or asks to run it on their own inbox. Either would flip this vote, especially if they name the readable charter as the reason to switch.",
  "kill_condition": "By 2026-11-28 (the ratified kill check), fewer than 3 of 10 named founders with no EA (not friends), shown the snapshot and a one-page PR/FAQ, ask to run it on their own inbox or offer $20+/mo. If so, the idea is dead, and a further re-pitch that changes only the product, with still no customer fact, should be refused under COUNCIL.md §7 rule 6.",
  "test": "By 2026-11-21, Kenneth walks 10 named founders who do their own cold outreach and have no human EA (not friends of the project) through a one-page PR/FAQ plus PROTOTYPE-SNAPSHOT.html, at $0. The FAQ must answer 'why not my sequencer' and 'why not Claude Duet'. Pass: at least 4 of 10 say unprompted that they would pay $20+/mo or switch, and name what they would stop using. Kill: 1 or fewer.",
  "changed": false,
  "new_evidence": ""
}
```
