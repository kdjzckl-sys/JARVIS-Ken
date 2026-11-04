# Thiel lens — round 1

**Restatement:** A dating app for autistic adults that matches people on their written profile answers and location, shows each match as a side-by-side same / close / different ledger of both people's answers, lets them message or schedule a call, and charges a token to search another city or state.

Lens sources: *Zero to One* (Thiel with Masters, 2014), ch. 13 "Seeing Green" for the seven questions, and ch. 3–5 for the four sources of monopoly and the last-mover idea. Also "Competition Is for Losers" (*WSJ*, 2014): competition drives profits toward zero, so the job is to escape it. Everything below paraphrases those works. Nothing is quoted from them.

## Through this lens

**1. What is the secret? One sentence most smart people would disagree with.**
The pitch doesn't state one: problem, why now and why him are all `UNKNOWN` (PITCH.md lines 5, 13, 17). The prototype points at a possible secret: that autistic daters want explicit, literal agreement on logistics (reply speed, plans in writing, first-meeting conditions) more than photos or chemistry (prototype: the ledger rows "Reply speed", "Plans", "First meeting", and no photos). That isn't contrarian, though. Hiki already matches on "preferences, special interests and personality", and Wable built "chat wheels" and a sensory-friendly interface on the same premise (FACTS §1). A belief that the existing category already holds and has funded since 2019 doesn't count as a secret.

**2. What is the smallest market this can dominate first, and who is in it?**
The pitch doesn't name a beachhead. The prototype implies one: autistic adults within 25 miles of Montclair, NJ. Nobody knows how many of them are single and looking (FACTS §2, "Share of autistic adults who are single and looking: UNKNOWN"). The US-wide reference figure is about 245k current users and about 86k payers, worth roughly $20–35M a year, and even that rests on general-population usage rates the clerk marks `UNSOURCED` (FACTS §2). The small market is the right size by ch. 5's logic, but someone already holds it. Hiki claims "nearly 200,000 active users", has a 6-year head start and has raised at least $1.3M, and Wable entered the US in late 2025 with $1.5M (FACTS §1). So Kenneth would start with a near-zero share of a small market that already has a leader. That's the opposite of what ch. 3 asks for.

**3. Which of the four monopoly sources does it build, and how fast?**
- *Proprietary technology:* none. The "AI" is hand-written, and the page itself says "No AI runs here" (FACTS §6; prototype "How matching works"). AI matching is also being commoditized: Tinder Chemistry rolled out in March 2026, and Sitch, Amata, Keeper and Ditto raised $4–9M each (FACTS §4).
- *Network effects:* this is the only real source in dating, and it's local liquidity. Liquidity favors whoever already has density, which is Hiki. The token mechanic admits that local supply is thin, since it charges you to look farther away. A new entrant in a small network-effects market splits the same thin pool instead of escaping competition.
- *Economies of scale:* none at this stage.
- *Branding:* the incumbents hold it. Hiki ran a Getty Images campaign, and Wable has a *Love on the Spectrum* cast endorsement (FACTS §1). Kenneth has no record of any tie to the autistic community (FACTS §5, "Ties to the autistic community: none on record").

None of the four sources is under construction.

**4. Is it 10x better at something that matters, or 20% better at many things?**
Neither. The money mechanic, paying to match in another city, already exists as Tinder Passport, Bumble Travel Mode and Hiki Premium's "view profiles in other cities" (FACTS §1, "Paid location-change features already exist"). The answer ledger is a thoughtful UI, and it may be meaningfully clearer for literal-minded users. But it's a presentation layer over profile fields, and Hiki or Wable could copy it in a sprint. Ch. 13's rule of thumb is about 10x over the closest substitute, and this is a design improvement.

**5. Will this position hold in 2036? What erodes it?**
No position exists yet to defend. Three forces would erode one if it did. The neurodivergent incumbents can copy any UX advantage. Mainstream apps are adding AI curation and explanation (Tinder Chemistry, FACTS §4). And cohort growth would draw the larger players in: CDC reports 1 in 31 eight-year-olds, a cohort that reaches adulthood in 2032 (FACTS §2). Kenneth would be roughly the sixth entrant after Hiki, Atypikoo, Mattr, Wable and HyperSparks, not the last mover (FACTS §1, §4).

**Seven-question scorecard (*Zero to One*, ch. 13):**
- **Engineering: weak.** There's no proprietary tech, and the AI is unbuilt and commoditizing (FACTS §4, §6).
- **Timing: weak.** The pitch gives "Why now: UNKNOWN", the clerk found nothing specific to autistic adults that changed in the last 24 months, and the category predates the window (FACTS §4).
- **Monopoly: weak.** It's a small market with an incumbent leader (FACTS §1).
- **People: weak.** Kenneth has no community tie, the venture isn't in compass.md, and five other ventures have kill checks before 12-15 (FACTS §5).
- **Distribution: weak.** His consumer channel is at 0 posts and the founder launch kit at 0 impressions (FACTS §5). Distribution is another seat's function, so it's scored here and not argued.
- **Durability: weak.** See question 5.
- **Secret: absent.** See question 1.

That's 0 of 7 strong. INVEST needs five.

**Instant-PASS patterns this matches:**
- *A crowded category where the product competes on features.* Tokens plus calls plus a ledger is a feature set.
- *No secret.* Anyone who read the same news would build this, and four or five teams already have.

**What I'd ask Kenneth (unanswered in the record):** what does he believe about autistic daters that Hiki and Wable get wrong? The record has no answer (PITCH.md "Why him. UNKNOWN").

## The deciding reason
There's no secret here, and the small market that a monopoly would start from already has a leader. Hiki has a 6-year head start and claims about 200k active users, Wable is funded and entering the US, and the one monopoly source that matters in dating, local network density, compounds for them, not for a sixth entrant. The pitch's revenue mechanic, paying to search another city, is a feature every incumbent already sells, and its "AI" isn't built and is commoditizing. This is competing for a share of a small, contested pool, which is the trap "Competition Is for Losers" names. It isn't a zero-to-one move.

```vote
{
  "seat": "thiel",
  "round": 1,
  "restatement": "A dating app for autistic adults that matches people on written profile answers and location, shows each match as a side-by-side same/close/different answer ledger, offers messaging and scheduled calls, and charges a token to search another city or state.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "PITCH.md: 'Problem. UNKNOWN', 'Why now. UNKNOWN', 'Why him. UNKNOWN' (no secret stated)",
    "FACTS.md §1: Hiki (2019) matches on 'preferences, special interests and personality', claims 'nearly 200,000 active users', $1.3M pre-seed; Premium already lets users 'view profiles in other cities'",
    "FACTS.md §1: Wable raised $1.5M (2025-09-09) and entered the US and UK in late 2025; Atypikoo, Mattr, HyperSparks also active",
    "FACTS.md §1: paid location change already sold as Tinder Passport, Bumble Travel Mode and inside Hiki Premium",
    "FACTS.md §4: Tinder 'Chemistry' AI matching rolled out March 2026; Sitch, Amata, Keeper, Ditto funded 2024-2026; nothing specific to autistic adults changed in 24 months",
    "FACTS.md §5: 'Ties to the autistic community: none on record'; venture absent from compass.md",
    "prototype: match reasons hand-written, page states 'No AI runs here'; the differentiator on screen is the same/close/different ledger, a UI layer over profile fields"
  ],
  "falsifier": "Kenneth states in one sentence a belief about autistic daters that Hiki and Wable demonstrably get wrong, and evidence shows it: at least 5 of 20-50 autistic adults who have used Hiki, Wable or a mainstream app in the last 12 months name that same failure in their own words, unprompted, and no more than 1 of them says an incumbent serves them well. Separately, a source showing that Hiki's real US active base in one metro is thin enough (e.g. under 1,000 in the NJ/NYC area) that a dense local cluster could be won outright would weaken the incumbent-network point.",
  "kill_condition": "If by 2026-11-18 Kenneth cannot write the secret in one sentence that Hiki's or Wable's product contradicts, and cannot show 5 of 20 target users confirming it in their own words, the idea is dead: it is a sixth entrant in a small, already-led market with no monopoly mechanism.",
  "test": "Days 1-3, zero contact: code the 200 most recent 1-2 star App Store and Play reviews of Hiki and Wable by failure mode. Pass if at least 25% name one failure the explicit-answer ledger fixes (mismatched expectations about communication, plans or intent), rather than thin local supply, safety, bugs or price. Days 4-14: Kenneth recruits 20-50 autistic adults in North NJ/NYC who dated online in the last 12 months, only through consenting community channels, and runs short calls. Pass if at least 5 of 20 independently name that same failure and at most 1 says an incumbent serves them well. Either step below its number = PASS stands.",
  "changed": false,
  "new_evidence": ""
}
```
