# Speaker candidates, batch 6: BoxGroup, Work-Bench, Inspired Capital, plus a remote builder tier

Event: SHU Entrepreneurship Club, Tue 2026-10-20, evening, in person, South Orange NJ. Topic: how to use AI to build your startup. No budget.
Researched 2026-10-01. Drafts: `batch6-emails.json` (18 emails, all within the style limits: 145 to 167 words, no em dashes, no exclamation marks, unique subjects that include "Oct 20"). Nothing was sent and no one was contacted.

**Count: 18 of 18. Read this before sending: only 5 of the 18 came from the sources the brief asked for.**
- **Tier A (#1 to #5)** comes from sources 1 and 2: BoxGroup, Work-Bench and Inspired Capital. These are NYC funds that publish individual emails.
- **Tier B (#6 to #18)** is remote AI-native builders whose *own personal sites* publish an email. None of them were found through lu.ma, and none is confirmed to be in NYC. Every tier B draft offers 20 minutes on video. Cut tier B if you want only NYC names.

How I verified: every email was pulled from the raw HTML with curl, and the exact page is listed for each person. WebSearch was not used. Discovery used curl on known URLs, the Substack JSON APIs, site RSS feeds, and the public iTunes podcast lookup API.

**Source yield, for the record:**
- **BoxGroup** (https://boxgroup.com/team): all nine investor emails are confirmed. A dated AI hook only exists for **David Tisch** (and **Claire Smilow**, secondhand). Nimi, Adam, Adina, Disha, Holley, Ava and Greg had no fetchable writing. Greg's 2025-08-20 Uncapped episode has a segment titled "The future of code" at 41:03, but the episode notes give no content, so I excluded him. Batch 4 flagged Tisch and Chesley as "no hook yet". That gap is now closed.
- **Other NYC funds:** Notation, Lux, RRE, Long Journey, Greycroft, Harlem, Lerer Hippeau, Torch and Underscore publish only shared inboxes (info@, hello@, press@). Collab, Pace, Contour, Two Sigma Ventures, Afore, Neo, Hustle Fund, Everywhere, FirstMark, Primary, ERA, Techstars, Dorm Room Fund, Contrary, Flybridge, AlleyCorp and Precursor show no individual emails in their HTML (some pages are JS-only or returned errors). **New finds:** Inspired Capital (https://www.inspiredcapital.com/team) publishes about 20 individual emails. Work-Bench also lists daniel@, linda@ and pattie@.
- **lu.ma** (luma.com/nyc, luma.com/ai-nyc; the aitinkerers-nyc and genai-collective-nyc slugs return 404): The events on the page (AI Demos #11, the infra.nyc Founders Forum with Zachary Smith, the MotherDuck/Hex agentic analytics panel) list speakers, but none of them had a personal site with a published email I could reach. **Yield: 0.**

**CRM and collision check.** I grepped `areas/network/contacts/` for all 18 names: no hits. ("Litt" substring-matches unrelated files; "Geoffrey Litt" and "gklitt" have no hits.) No address appears in `EXCLUDE-eclub.txt`, and no prior batch JSON contains any of them. Simon Willison appears in batch 3 only as a quoted source.

**Same-firm staggering:**
- **Work-Bench:** Chesley joins Jessica Lin and Proby Shandilya from batch 4.
- **BoxGroup:** Tisch and Smilow. Send Tisch first.
- **Inspired:** von Tobel and Frankle.

**Considered and dropped:**
- **Simon Willison:** simonwillison.net/about shows `@simon@simonwillison.net`, which is a Mastodon handle, not an email.
- **Tom MacWright:** publishes 2026@macwright.com, but his 2026-08-14 post explicitly sets AI aside.
- **Inspired's 2026-09-28 "What People Will Crave in an AI-led Economy":** has no individual byline, so I couldn't attribute it to anyone.

---

## Tier A: sourced as briefed (NYC funds with published individual emails)

### 1. Daniel Chesley, Principal, Work-Bench (NYC)
- **Hook (2026-03-09):** "The Best Founders Use AI as an Operating Layer." He co-hosted a technical founders dinner at Theory Ventures with 12 founders and came away with five takeaways:
  - AI is a company-wide operating layer, not only a coding tool, and company context compounds across sales and other workflows.
  - SWE hiring is shifting toward people who can manage agents.
  - Dev-tool founders are prioritizing frontier customers.
  - Interfaces are being designed for both humans and agents.
  - Documentation and structured context multiply what agents can do.
  - Source: https://moreintelligent.substack.com/p/the-best-founders-use-ai-as-an-operating
- **Also:** he runs cofounders.nyc (launched 2025-01-15, https://moreintelligent.substack.com/p/introducing-cofoundersnyc-meet-your).
- **Email:** daniel@work-bench.com, published at https://www.work-bench.com/team. He also gives it at the foot of the post above.
- **Fit 5 / Yes 4.** He is local, a principal (so a student talk is a plausible yes), and writes for founders. In-person ask only.

### 2. David Tisch, Managing Partner, BoxGroup (NYC)
- **Hook (2026-09-28):** Something Ventured episode, "David Tisch (BoxGroup): Cursor Exits ... Still Hunting the Next One." Points from it:
  - A lot of AI "revenue" right now is companies trying not to miss something.
  - Fundraising is permission to make progress, not progress.
  - His early tell is whether a founder can recruit.
  - Unsolicited VC advice is close to worthless.
  - Source: https://podcasts.apple.com/us/podcast/david-tisch-boxgroup-cursor-exits-at-%2466-billion-still/id868430404?i=1000792067407
- **Flag:** these points come from the **host-written episode notes**, not a transcript. The draft paraphrases them loosely and deliberately leaves out the exit figure in the episode title.
- **Supporting:** ORIGINS episode (2026-04-16) includes a "ChatGPT Beating Google" chapter. BoxGroup's Cursor investment is listed in the Uncapped #10 notes (2025-05-22).
- **Email:** david@boxgroup.com, published at https://boxgroup.com/team. The episode notes also say "If you want to reach him: david@boxgroup.com."
- **Fit 4 / Yes 2.** He is in high demand, so the draft offers 20 minutes on video.

### 3. Alexa von Tobel, Founder & Managing Partner, Inspired Capital (NYC)
- **Hook (2026-01-28):** she hosted "Kevin Ryan, the Godfather of NYC Tech, on AI in the Decade Ahead" on Inspired with Alexa von Tobel. Chapters include "Drawing the Defensibility Line in Vertical AI," "Why winning the first four years matters" and "Job Loss and AI Displacement." Source: https://podcasts.apple.com/us/podcast/kevin-ryan-the-godfather-of-nyc-tech-on-ai-in-the-decade-ahead/id1455941009?i=1000747008927
- **Also hosted:** Cristóbal Valenzuela (Runway) on world models, 2026-05-06.
- **Flag:** the hook is her interview, and the substance is the guest's. The draft frames it as "your episode."
- **Background:** the team page says she left HBS to start LearnVest.
- **Email:** alexa@inspiredcapital.com. It is published in the team-page structured data, mapped to the "Alexa founded Inspired Capital..." bio: https://www.inspiredcapital.com/team. Don't confuse it with gellman@ (Alexa Gellman).
- **Fit 4 / Yes 2.** Video offered.

### 4. Jonathan Frankle, Venture Partner, Inspired Capital (also Chief AI Scientist, Databricks)
- **Hook (2026-06-04):** Invisible Machines, "Nuclear Fusion, No Power Lines ft Jonathan Frankle." His argument is that million-token context windows are no substitute for real data work, and that specification (what you actually want the system to do) is the bottleneck between model power and useful AI. His advice: be a scientist, curate before you scale, measure success. Source: https://podcasts.apple.com/us/podcast/nuclear-fusion-no-power-lines-ft-jonathan-frankle/id1022990588?i=1000771154563
- **Flag:** the paraphrase comes from the **host-written notes**, which also say it was recorded the previous summer. The draft says "your June episode," which matches the release date.
- **Supporting:** Radical Talks AI Masterclass (2026-01-07), where he calls evaluation the missing infrastructure for enterprise AI.
- **Email:** jonathan@inspiredcapital.com, published at https://www.inspiredcapital.com/team. **Note:** this is his venture-partner inbox, not his Databricks address.
- **Fit 4 / Yes 2.** Video offered.

### 5. Claire Smilow, Investor, BoxGroup
- **Hook (2026-09-28, SECONDHAND and INFERRED):** the notes for the same Tisch episode say "Cursor started as a person Claire met in Dorm Room Fund, before there was a product." **Claire Smilow is BoxGroup's only Claire, but the notes give no surname. Confirm before sending.** If it's wrong, drop this email entirely, because there is no other hook.
- **Email:** claire@boxgroup.com, published at https://boxgroup.com/team.
- **Fit 4 / Yes 3.** Her location is unknown, so the draft makes an in-person ask only. Send a few days after Tisch.

## Tier B: remote AI-native builders, with emails published on their own sites (all offered video)

### 6. Mitchell Hashimoto (Ghostty; HashiCorp co-founder)
- **Hook (2026-02-05):** "My AI Adoption Journey." His steps:
  - Drop the chatbot.
  - Reproduce your own work.
  - Use end-of-day agents.
  - Outsource the slam dunks.
  - Engineer the harness: every line in AGENTS.md comes from a bad agent behavior.
  - Always have an agent running (one, not many).
  - Source: https://mitchellh.com/writing/my-ai-adoption-journey
- **Email:** m@mitchellh.com, published at https://mitchellh.com/about. **Fit 5 / Yes 2.**

### 7. Geoffrey Huntley (Ralph loop)
- **Hook (2026-02-27):** "Software development now costs less than than the wage of a minimum wage worker." It describes a Cursor meetup where nearly everyone showing off creations wasn't a software developer, and links his "Dear Student" advice post. Source: https://ghuntley.com/real/
- **Email:** ghuntley@ghuntley.com, published at https://ghuntley.com/contact/
- **Fit 5 / Yes 3.** He writes directly to students.

### 8. Kent Beck
- **Hook (2025-12-12):** "The Bet On Juniors Just Got Better." AI shrinks the "valley of regret" when juniors use augmented coding (not vibe coding), and they should be managed for learning, not production. Source: https://newsletter.kentbeck.com/p/the-bet-on-juniors-just-got-better
- **Email:** kentlbeck@gmail.com, published at https://kentbeck.com/ (as the "Contact" mailto). **Fit 5 / Yes 2.**

### 9. Nat Eliason
- **Hook (2025-10-07):** "The Past and Future of Vibe Coding." He started vibe coding in January 2024 and wrote under 20% of a "Strava for writing" app. The first code went in on Jan 3, the app shipped in June, and he later abandoned it. Then he came back as the tools improved. He sells the course "Build Your Own Apps." Source: https://blog.nateliason.com/p/the-past-and-future-of-vibe-coding
- **Email:** nat@nateliason.com, published at https://nateliason.com/about. **Fit 5 / Yes 3.**

### 10. Geoffrey Litt
- **Hook (July 2026; the post is dated 2026-07-02 and is a written version of his AI Engineer conference talk):** "Understanding is the new bottleneck." You should still understand the code agents write. His methods are explainer docs, quizzes and micro-worlds. Source: https://geoffreylitt.com/2026/07/02/understanding-is-the-new-bottleneck.html
- **Email:** gklitt@gmail.com, published at https://geoffreylitt.com/ **Fit 4 / Yes 3.**

### 11. Thorsten Ball (Amp)
- **Hook (2025-04-15):** "How to Build an Agent." An agent is "an LLM, a loop, and enough tokens," and a working code-editing agent fits in under 400 lines. Source: https://ampcode.com/how-to-build-an-agent
- **Email:** me@thorstenball.com, published at https://thorstenball.com/ **Fit 4 / Yes 3.** This is the oldest hook in the batch.

### 12. Harper Reed
- **Hook 1 (2025-12-03):** "Getting Claude Code to do my emails." Claude Code with MCP checks his inbox, drafts replies using calendar context, and he edits and sends from his drafts. https://harper.blog/2025/12/03/claude-code-email-productivity-mcp-agents/
- **Hook 2 (2026-01-05):** "Remote Claude Code," running it from his phone over ssh. https://harper.blog/2026/01/05/claude-code-is-better-on-your-phone/
- **Email:** harper@modest.com, published at https://harper.blog/about/ **Fit 4 / Yes 3.**

### 13. Jesse Vincent (Superpowers)
- **Hook (2026-08-21):** "I vibe-coded a C compiler that can build SQLite." He gave one goal from his phone to his Evener harness, using recursive subagents, and by about 4am it was debugging malloc. Source: https://blog.fsck.com/2026/08/21/i-vibe-coded-a-c-compiler/
- **Note:** he is co-hosting an agentic-engineering evening in SF with Simon Willison on Oct 14 (https://blog.fsck.com/2026/09/22/agentic-dev-in-sf/), so he speaks at events like this.
- **Email:** jesse@primeradiant.com, published at https://blog.fsck.com/about/ **Fit 4 / Yes 3.**

### 14. David Crawshaw (Tailscale co-founder)
- **Hook (2026-02-08):** "Eight more months of agents." A year earlier Claude Code wrote a quarter of his code; now Opus writes nine tenths, and all of it is still read. He says to ignore gamed benchmarks. Source: https://crawshaw.io/blog/eight-more-months-of-agents
- **Also:** "I am building a cloud" (2026-04-22).
- **Email:** david@zentus.com, published as plain text on the homepage https://crawshaw.io/ **Flag:** it's an older domain, so it may be stale. It is still the only published address. **Fit 4 / Yes 2.**

### 15. Matt Rickard
- **Hook (2026-03-31):** "The Spec Layer." Agents fail differently from humans: they disable failing tests, reuse the nearest pattern, and add a new path beside the old one, producing "locally valid mistakes." Written intent constrains the agent at the point where it acts. Source: https://mattrickard.com/the-spec-layer
- **Email:** matt@mattrickard.com, published at https://mattrickard.com/about **Fit 4 / Yes 3.**

### 16. Peter Steinberger
- **Hook (2025-12-28):** "Shipping at Inference-Speed." Most software doesn't need hard thinking, so the key decisions are language, ecosystem and dependencies. Everything starts as a CLI so the agent can verify its own output, and he no longer reads most of the code. Source: https://steipete.me/posts/2025/shipping-at-inference-speed/
- **Email:** peter@steipete.me, published at https://steipete.me/about
- **Flag:** his 2026-02-15 post "OpenClaw, OpenAI and the future" suggests his role has changed. I didn't read it, and the draft doesn't mention it. **Fit 4 / Yes 2.**

### 17. Sean Goedecke
- **Hook (2026-09-26):** "Advice to a beginning software engineer." Don't panic about AI, don't delegate your judgement to it, don't avoid it, and don't trust ZIRP-era advice. Source: https://seangoedecke.com/advice-to-a-beginning-software-engineer/
- **Email:** sean.goedecke@gmail.com, published at https://seangoedecke.com/about/ **Fit 4 / Yes 3.**

### 18. Armin Ronacher (Flask)
- **Hook (2026-08-22):** "Fast and Hard Code." LLMs make language choice much less consequential, because the friction that mattered to humans doesn't matter to agents, so people now ship Rust who wouldn't have before. Source: https://lucumr.pocoo.org/2026/8/22/fast-hard-code/
- **Email:** armin.ronacher@active-4.com, published at https://lucumr.pocoo.org/about/ **Fit 3 / Yes 2.** He is in Europe, so this is the most indirect angle for student founders.

---

## Send notes
- **Order:** Tier A first: Chesley, then Tisch, then von Tobel and Frankle (on separate days). Send Smilow only after you've confirmed she is the "Claire" in the episode notes. Tier B is a remote bench to use if Tier A doesn't fill the slot.
- **Format:** if several Tier B people say yes, it becomes a format decision (one video segment versus a live speaker). Settle that before sending more than about 6 of them.
