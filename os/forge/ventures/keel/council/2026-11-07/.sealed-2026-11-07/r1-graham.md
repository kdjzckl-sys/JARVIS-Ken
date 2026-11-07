# Paul Graham lens — round 1

**Restatement:** Keel is a phone-first assistant for founders and solo execs with no human EA. The founder talks (or types) for 2-3 minutes about who matters, what to ignore, how he writes and what else to watch. Keel turns that into plain-text rules he can edit, plus connectors (Gmail and Calendar now, Stripe, Slack and more later), and then pushes pre-drafted decisions he approves, holds or kills. Nothing is sent without his tap, and it costs $20-50/user/month.

## Through this lens

**1. Organic or sitcom?** The problem is organic. "Background tabs in his head" is Kenneth's own wording (PITCH.md, Problem), and he built JARVIS and uses it first (PITCH.md, Why him). The *change* doesn't share that origin. Voice programming arrived as a product idea on 11-07 (PITCH.md, What changed), with no moment logged where Kenneth or any founder got stuck typing rules. The precursor counts against it. JARVIS is configured through long, typed, constantly revised files, which is the opposite of a 2-3 minute monologue (inference from the repo's own CLAUDE.md and compass.md). His use of what JARVIS pushes is thin: "1 of 43 daily notes had human writing" (FACTS.md §7, channel record). "How to Get Startup Ideas" (2012) says the warning sign is a user the builder made up, and the prototype has one. Its only founder is invented (Rae Calder), and her scripted 2:35 setup speaks neatly in the product's own four categories (Urgent, Ignore, How drafts sound, Also watch) (prototype, SEGMENTS). Nobody from outside appears anywhere in the user moment.

**2. Who is the user, exactly, and how urgent?** The pitch names a category ("Founders and solo execs with no human EA", PITCH.md), not a person. The founder-test log is supposed to name ten. All ten `who` cells are blank and the score is blank (FACTS.md §7, R8; I read TEST.md to confirm). The one desk signal, "Anything with my name on it, I read first" (PITCH.md, What they do today), supports the approval tap. v1 already had that tap, and the platforms already honor it: ChatGPT Work "checks in when judgment or approval matters" (FACTS.md §1). Nothing in either file shows anyone wanting to set up an assistant by voice or asking for rules they can edit. Urgency is unknown, and the burden of proof sits with the pitch.

**3. What do they use today, and why switch?** The one recorded workaround is "Right now I just use Gmail and copy paste into ChatGPT" (FACTS.md §1). That is the right kind of pull for the *category*. But the tool in that workaround now ships the native version: Claude Duet takes "text or voice with no prompts or setup" with 6,000+ connectors inside Pro (FACTS.md §1), and ChatGPT Work and Gemini Spark do the same (FACTS.md §1). Turning plain language into editable rules also already ships. Inbox Zero has you "Describe how you want your email handled in the instruction box," then "Review the rules generated from your instructions" (docs.getinboxzero.com). It is open source with about 9k GitHub stars (getinboxzero.com). Shortwave's filters are "scripts you write in plain English" (FACTS.md §1). That leaves one new thing: speaking the setup instead of typing it. A phone's keyboard microphone already gives any of those text boxes voice input (FACTS.md §2, UNSOURCED general behavior). The pitch gives no reason a founder already living in ChatGPT or Gmail would move to an unknown two-person tool for that difference.

**4. Is there a schlep that scares others off?** There is a real schlep, and it grows with "its whole job" (PITCH.md). Google's restricted Gmail scopes need an independent assessment every 12 months. Slack limits non-Marketplace apps to 1 request per minute. New Stripe Connect extensions are closed (FACTS.md §3). In "Schlep Blindness" (2012), a schlep counts for an idea when it keeps competitors out. This one hasn't. Town (a $108M Series B, "any MCP"), Lindy (1,500+ integrations), Duet (6,000+) and Shortwave have already been through it (FACTS.md §1). Kenneth hasn't started, and v1.3 is still in Google's Testing mode, with 7-day tokens and a 100-user cap (FACTS.md §3). Here the schlep is a cost to Keel, not a moat.

**5. Can Kenneth get the first 10 by hand in two weeks? What's the route?** The pitch names no route. "Do Things That Don't Scale" (2013) says the founder recruits early users himself, and the tools for that already exist: a prototype link, a 15-minute script and a draft invite (TEST.md). They haven't been used. Six days into a test aimed at finishing on 11-15, there are 0 of 10 calls and no names written down (FACTS.md §7). Kenneth's record with founders: cold email 0/66, Auctus calls 53 connects and 0 booked, and 0 rows from the WARRANT/MUSTER founder launch. LinkedIn opened 89/213 conversations, but for S&T, not founders (FACTS.md §7). He changed and widened the product while the test meant to decide whether to change it had no data. That is building ahead of users, which reverses the essay's order. This matches the instant-PASS pattern: no first 10 named and no working route to them.

**6. Which weekly growth metric?** The right one is non-Kenneth founders who clear at least one queue card on 5 of 7 mornings each week, the registry's own Phase 1 shape (2026-10-29 VERDICT.md §6). Per "Startup = Growth" (2012), the bar is 5-7% a week. The baseline is zero users, and nothing is deployed: v1.3 "not deployed", with no voice and no editable rules (PITCH.md, What exists). So there's no number to grow yet. Kenneth can't even answer this seat's direct question ("would you use it yourself, this week?") with the pitched product, because the voice part isn't built.

**The best case for INVEST, considered.** "How to Get Startup Ideas" favors founders who live in the future, and Kenneth does: he runs a personal agent fleet most founders don't have. The essay's test still applies, though. Other people have to want what the future-dweller builds, and the pitch marks exactly that as unknown ("Whether that transfers to other founders is UNKNOWN", PITCH.md).

## The deciding reason

The 10-29 kill, through this lens, was about the user, not the product. No one outside Kenneth was shown wanting it. The re-pitch admits it brings no customer evidence ("There is no new customer fact", PITCH.md), and a changed product can't fix a missing user. The one new thing, speaking your rules instead of typing them, has no recorded request, and its typed form already ships free or bundled (Inbox Zero, Shortwave, Duet). The hand test that would give Keel a user has no calls and no names six days in. Widening the scope to "its whole job" moves the idea further from the small group with urgent need that this lens requires.

```vote
{
  "seat": "graham",
  "round": 1,
  "restatement": "Keel is a phone-first assistant for founders and solo execs with no human EA: they speak (or type) 2-3 minutes about who matters, what to ignore, how they write and what else to watch, Keel turns that into editable plain-text rules and connectors (Gmail and Calendar now, Stripe, Slack and more later), then pushes pre-drafted decisions they approve, hold or kill, with nothing sent without a tap, at $20-50/user/month.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "PITCH.md (What changed): 'The product changed. There is no new customer fact.'",
    "PITCH.md (Who has it): 'Founders and solo execs with no human EA', a category with no named user",
    "FACTS.md §7: 'Founder test 0/10. The TEST.md log has 10 blank rows and a blank score' (R8); TEST.md's who column is empty in all 10 rows, six days into a test aimed at 11-15",
    "FACTS.md §7 channel record: cold email 0/66; Auctus calls 53 connects, 0 booked; WARRANT/MUSTER founder launch 0 rows; LinkedIn 89/213 was S&T, not founders",
    "FACTS.md §7: JARVIS, the precursor, '1 of 43 daily notes had human writing'",
    "FACTS.md §1: the only recorded workaround is 'Gmail and copy paste into ChatGPT', and Claude Duet now takes 'text or voice with no prompts or setup' with 6,000+ connectors, included in Pro",
    "FACTS.md §1: Shortwave AI filters are 'scripts you write in plain English'",
    "https://docs.getinboxzero.com/essentials/email-ai-personal-assistant: 'Describe how you want your email handled in the instruction box', then 'Review the rules generated from your instructions'",
    "https://getinboxzero.com: open source, about 9k GitHub stars",
    "FACTS.md §3: Google restricted scopes need an annual third-party assessment; Slack non-Marketplace apps are capped at 1 request/min; Town ($108M Series B, 'any MCP') and Lindy (1,500+ integrations) are already past that schlep",
    "prototype: the only founder is invented (Rae Calder); her 2:35 setup is scripted in the product's own four categories; the typed path 'doesn't read for meaning' (keyword sort); no outside user appears anywhere in the flow",
    "PITCH.md (What exists): v1.3 'not deployed', with no voice and no editable rules, so Kenneth can't use the pitched product himself this week"
  ],
  "falsifier": "At least 3 of 10 named founders or solo execs with no human EA (not friends of the project), shown the voice prototype, ask to keep using it, ask to run it on their own inbox, or offer $20+/mo, and at least 2 of them name speaking their rules or the editable rule list as the reason (not the approval tap, which incumbents already offer). Or one founder found already hacking voice-to-rules by hand (for example, dictating standing instructions into ChatGPT or Claude every week) who asks for this.",
  "kill_condition": "Fewer than 3 of 10 named founders with no human EA (not friends of the project) ask to keep using it, run it on their own inbox, or pay $20+/mo by 2026-11-28; or the 10 names are not written in TEST.md by 2026-11-12.",
  "test": "By 2026-11-21 (14 days), write 10 named target founders into TEST.md before the first call, then hand-deliver the voice prototype on 15-minute calls. Before showing anything, ask 'how do you tell your current tool what matters?' and log the answer. Pass: at least 3 of 10 ask to keep using it, ask when it ships, or ask to run it on their own inbox, and at least 2 of those 3 cite the spoken setup or editable rules unprompted. Under 3 means PASS stands.",
  "changed": false,
  "new_evidence": ""
}
```
