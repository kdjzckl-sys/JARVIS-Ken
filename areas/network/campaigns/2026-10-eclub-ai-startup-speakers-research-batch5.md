# Speaker candidates, batch 5: NYC AI-native founders sourced from HN "Who is hiring?"

Event: SHU Entrepreneurship Club, Tue 2026-10-20, evening, in person, South Orange NJ. Topic: how to use AI to build your startup. No honorarium.
Lane: founders/CEOs/CTOs who put their own named email in an HN "Ask HN: Who is hiring?" post. Researched 2026-10-01 with curl/WebFetch only (WebSearch quota exhausted).
Drafts: `batch5-emails.json` (11 emails). Nothing sent; nobody contacted.

**Count: 11 of a target of 20.** The source is thin, and here is why:
- **Oct 2026 thread (item 49922569)** was only hours old at research time (82 top-level posts). No NYC founder with a named email had posted yet.
- **Sep 2026 thread (item 49522897)**, 254 top-level posts. Only 29 were NYC/NJ + AI, and of those only 2 founders survived: Jason Rudin and Julian LaNeve. InfoHawk's James McCrindle is the London co-founder (GitHub lists London). Most NYC posts route to recruiting@/join@/ATS links, or are posted by recruiters and hiring managers.
- **Disclosed deviation:** to get past 2, I widened the source to the Nov 2025 through Aug 2026 threads, keeping the same three filters. Each candidate below carries its exact thread month. If you want Oct/Sep only, the strict set is #3 (Rudin) and #8 (LaNeve).

**Exclude list:** no candidate matches `EXCLUDE-eclub.txt` by name or email. Alexander Belanger (Hatchet) and Nicole (Gambit Robotics) came up in the HN scan and were skipped as excluded.

**CRM check:** I grepped `areas/network/contacts/` for every name and domain. **No contact files exist for any of the 11.**
- The only hits were substring false positives ("Genci" inside "agencies"; "Arya" in an unrelated file).
- Batch 3 lists Tarek (River) and Noah (Bevyl) under "Unverified names". Both were benched and never drafted, and neither appears in `batch2-emails.json`, `batch3-emails.json`, `batch34-send.json` or `batch4-emails.json`. So there's no collision, but this batch now resolves them: Tarek is co-founder/CEO and Noah is CTO, both from their own HN posts.

Fit = how well they fit the topic (1-5). Yes = how likely they are to say yes (1-5).

---

## 1. Ethan Steininger: CEO & Founder, Mixpeek
- **City:** NYC (915 Broadway, per mixpeek.com footer/privacy).
- **Email:** ethan@mixpeek.com. **HN (Apr 2026):** https://news.ycombinator.com/item?id=47604920
- **Role source:** https://mixpeek.com/about
- **Hook 1 (2026-02-12, his byline):** "Semantic crons / retriever alerts". He takes Harrison Chase's semantic-crons idea and the objection that polling an LLM every heartbeat is expensive, and answers it by evaluating fuzzy conditions at data arrival with vector math and a webhook, so there are no idle LLM calls. https://mixpeek.com/blog/semantic-crons-retriever-alerts
- **Hook 2 (2026-04-02, his byline):** a no-manual-steps bot for Kalshi "mention markets". YouTube video is transcribed, embedded and LLM-extracted, then searched for trading signals. https://mixpeek.com/blog/kalshi-trading-bot-semantic-search-llm-extraction
- **Supporting (2026-03-25):** pre-publication IP clearance pipeline. https://mixpeek.com/blog/ip-safety-pre-publication-clearance
- **Fit 5 / Yes 4.** Writes in the first person about building with agents and is NYC-based. **CRM:** none.
- **Draft:** `spk5-steininger`, "Seton Hall, Oct 20: semantic crons without the idle LLM bill"

## 2. Andrew Bell: CEO, L2 Labs
- **City:** NYC (L2 Labs / Cornell Tech, New York, per his paper; CS PhD from NYU).
- **Email:** andrew@l2labs.ai, given in the HN post and the paper. **HN (Jun 2026):** https://news.ycombinator.com/item?id=48439500
- **Role source:** team section, https://www.l2labs.ai
- **Hook 1 (2026-09-02 talk deck):** "What happens next? From Poisson counts to transformer-based event models". It treats PO, acknowledgment, shipping notice and invoice as event streams. Some anomalies are something expected that never happened, which counting can't catch. https://www.l2labs.ai/what_happens_next.pdf
- **Hook 2 (June 2026 paper):** "Aligning Real-World Document Schemas to Fine-Grained Concept Vocabularies". A year-long mapping of insurance XML to a decades-old vocabulary, using agents that pair small fine-tuned models with frontier models. It documents where retrieval and re-ranking fail. https://www.l2labs.ai/aligning-schemas.pdf
- **Do not quote** the 74.5% case-study figure (self-reported).
- **Fit 5 / Yes 4.** **CRM:** none.
- **Draft:** `spk5-bell`, "Seton Hall, Oct 20: when the expected event never happens"

## 3. Jason Rudin: Founder & CEO, Clad (YC W23)
- **City:** NYC ("7 person team in-person in New York City").
- **Email:** jason@withclad.com.
- **HN posts:**
  - **Sep 2026:** https://news.ycombinator.com/item?id=49530894
  - **Also posted** Aug, Jun, May and Jan 2026.
- **Role source:** https://www.ycombinator.com/companies/clad (ex-Instagram PM, ex-McKinsey).
- **Hook 1 (2025-09-03, his byline):** launch of Clad Locates. AI drafts and tracks 811 "call before you dig" tickets from a dig area drawn on a map. It grew out of contractors describing the admin load and the "down days" an expired ticket causes. https://withclad.com/blog/introducing_clad_locates
- **Hook 2 (2026-06-25 changelog):** Locates expanded to Texas and Tennessee, with state-specific rules (maximum dig length, conventions like "INTER"). AI now also writes the driving directions. https://withclad.com/changelog/2026-06-25-texas-tennessee-locates
- **Fit 4 / Yes 4.** **CRM:** none.
- **Draft:** `spk5-rudin`, "Seton Hall, Oct 20: AI for 811 tickets and down days"

## 4. George Kurdin: CEO & Cofounder, Monk
- **City:** NYC ("building in-person in NYC (no exceptions)").
- **Email:** george@monk.com. **HN (Jun 2026):** https://news.ycombinator.com/item?id=48378474
- **Role source:** author metadata on https://monk.com/blog/iso-27001-certification. The founders' Notion page linked from monk.com/careers is signed George.
- **Hook 1 (2026-09-22, company post, NOT attributed to George):** "How to Give an AI Collections Agent Your Company's Policies". Configuring a playbook and tone is not the same as giving an agent context, the account-specific judgment that lives in people's heads. https://monk.com/blog/give-your-ai-collections-agent-your-own-rules
- **Hook 2 (2026-09-09):** Monk hosts Net30, an applied-AI evening summit for finance leaders, on **Oct 21, 2026** at the Times Center, NYC. https://monk.com/blog/net30-ai-finance-summit
  - It's the night after our event. The email mentions it as context, not as a conflict, and offers a 20-minute video option.
- **Supporting (careers page, undated):** they build at the app layer in a workflow "insulated from the labs and the hyperscalers".
- **Do not quote** the exit, raise or revenue figures from the founders' page.
- **Fit 4 / Yes 3.** He's busy that week. **CRM:** none.
- **Draft:** `spk5-kurdin`, "Seton Hall, Oct 20: agent context vs. agent config"

## 5. Ben Lerner: Co-Founder & CEO, Espresso AI
- **City:** NYC/Brooklyn per his HN posts ("NYC ONSITE", "Brooklyn or SF"). His personal base isn't separately confirmed.
- **Email:** ben@espresso.ai, also on his HN profile.
- **HN posts:**
  - **May 2026:** https://news.ycombinator.com/item?id=47978910
  - **Also posted:** Apr 2026, item 47603141; Mar 2026, item 47227261.
- **Role source:** bylines on the posts below.
- **Hook 1 (2024-05-07):** "Introducing Espresso AI, the First Neural Compute Optimizer". LLMs understand code like programmers do, so neural optimizers should replace the hand-written heuristics in compilers and schedulers. The long-term goal is an AlphaGo-style superhuman code optimizer. https://espresso.ai/post/hello-world
- **Hook 2 (2025-08-06):** "Introducing Kubernetes for Snowflake". AI workload scheduling replaces static query-to-warehouse assignment, because idle hardware eats about half the bill. https://espresso.ai/post/introducing-kubernetes-for-snowflake
- **Not used:** "Learning ML" (2026-05-22) has no byline.
- **Fit 4 / Yes 3.** **CRM:** none.
- **Draft:** `spk5-lerner`, "Seton Hall, Oct 20: from neural optimizers to a Snowflake bill"

## 6. Tarek (surname not found): Co-founder & CEO, River
- **City:** NYC, on-site.
- **Email:** tarek@rivergtm.com, from the HN post and https://rivergtm.com/terms. **HN (Aug 2026):** https://news.ycombinator.com/item?id=49176763
- **Role source:** his own post ("Email me (co-founder/CEO)"). HN profile `tarekabi`: "Building River".
- **Surname:** not on the site, its legal pages or his earlier Show HNs. The draft greets him as "Tarek". Get the surname before logging him in the CRM.
- **Hook 1 (2026-03-18, his HN comment):** on the "Have a fucking website" thread, https://news.ycombinator.com/item?id=47421442 (story ID, not the comment's). He argued the failure is a static website, not a missing one: a visitor at 11pm with a question leaves because nobody answers.
- **Hook 2 (product):** River's voice agents run sales calls live and demo the product by driving a browser while speaking. https://rivergtm.com
- **Backstory (2024-03-03):** Show HN for Bridge, built because talking to users was so hard across his micro-SaaS products. https://news.ycombinator.com/item?id=39581947
- **Fit 5 / Yes 4.** **CRM:** none (batch 3 bench only).
- **Draft:** `spk5-river-tarek`, "Seton Hall, Oct 20: an agent that runs the demo itself"

## 7. Joe Urciuoli: Founder & CTO, Courted
- **City:** NYC (in office 3-4 days). **NJ tie:** B.S. Computer Engineering, The College of New Jersey.
- **Email:** joe@courted.io. **HN (Apr 2026):** https://news.ycombinator.com/item?id=47604162
- **Role source:** https://courted.io/about
- **Hook 1 (2026-08-11, company blog, no byline):** ComposeAI writes 1:1 recruiting emails, texts and call scripts from each agent's real production data. AI removes the trade-off between volume and personalization, and "the key is giving AI the right context." https://courted.io/blog/how-to-write-personalized-real-estate-recruiting-outreach-in-60-seconds-with-ai
- **Hook 2 (2026-04-01, his HN post):** real estate "still runs on spreadsheets and cold calls". He asks hires to be comfortable with AI coding tools.
- **Do not quote** the site's "19,000+ agents" or "20x ROI" claims.
- **Fit 4 / Yes 4.** **CRM:** none.
- **Draft:** `spk5-urciuoli`, "Seton Hall, Oct 20: a TCNJ engineer on AI for real estate"

## 8. Julian LaNeve: CTO, Astronomer
- **City:** NYC (his site: "I live in NYC", https://jlaneve.github.io).
- **Email:** julian@astronomer.io. **HN (Sep 2026):** https://news.ycombinator.com/item?id=49523408
- **FLAG:** the post and his site give only the pattern "[firstname]@astronomer.io". The address is built from his own published pattern, not written out.
- **Lane caveat:** Astronomer is a Series D data-infrastructure company, not an AI-native startup. He also isn't a founder; CTO meets the brief's role rule.
- **Hook 1 (2026-09-29, co-author):** Astronomer data-engineering benchmark. On 139 real Airflow tasks, the specialized agent setup beat Claude Code and Codex on the same model. Model choice matters most, and on upgrade tasks domain knowledge beat extra reasoning. https://www.astronomer.io/blog/astronomer-data-engineering-benchmark/
- **Hook 2 (2026-08-31, one of six authors):** "Astro: Airflow re-engineered for speed and scale". Infrastructure, not AI; context only. https://www.astronomer.io/blog/astro-airflow-re-engineered-for-speed-and-scale
- **Fit 3 / Yes 3.** **CRM:** none.
- **Draft:** `spk5-laneve`, "Seton Hall, Oct 20: what 139 Airflow tasks say about agents"

## 9. Jack Solomon: Co-founder & CTO, Guac (YC S23)
- **City:** NYC.
- **Email:** jack@guac-ai.com. **HN (Jun 2026):** https://news.ycombinator.com/item?id=48359699
- **Caveat:** the HN poster (`bananaoomarang`) may not be Jack himself. The post says "email us directly: jack@guac-ai.com".
- **Role source:** https://www.ycombinator.com/companies/guac and https://guac.com/about-us ("Jack (our CTO), who was doing AI research on optimizing grocery logistics").
- **Hook 1 (YC launch, dated 2023-12-19 via TechCrunch):** daily per-item, per-store forecasting from outside variables, e.g. betting odds predicting beer sales.
  - https://www.ycombinator.com/launches/IwA-guac-ending-grocery-food-waste-with-ai
  - https://techcrunch.com/2023/12/19/y-combinator-backed-guac-trains-algorithms-to-predict-grocery-demand/
- **Hook 2 (undated product page):** high-confidence fixes apply automatically and the rest wait for a human. https://guac.com/ai
- **Hook strength:** these are company items, not his essays, and Hook 1 is old.
- **Do not quote** the error-rate or waste percentages.
- **Fit 3 / Yes 3.** **CRM:** none.
- **Draft:** `spk5-solomon`, "Seton Hall, Oct 20: forecasting fresh grocery with AI"

## 10. Isaac Goldstein: Founder & CEO, Waypoint Learning
- **City: UNCONFIRMED.** The post says "NYC or Remote (US)". He did his early work with Boston-area schools at Harvard, and the terms page mixes NY law with a Massachusetts venue. The draft offers 20 minutes on video.
- **Email:** isaac@waypoint-learning.org. **HN (May 2026):** https://news.ycombinator.com/item?id=48012401
- **Role source:** https://waypoint-learning.org/about
- **Hook 1 (2026-04-30 to 2026-05-11):** public hiring challenge instead of a resume screen. Candidates build an MCP server that lets Claude turn a 20+ page IEP plus tomorrow's lesson into concrete classroom changes. It's judged on how the domain data is structured for the model, and "one lesson done well" beats a sprawling system. https://github.com/igoldstein19/waypoint-challenge
- **Hook 2 (undated):** "High-quality IEPs at the click of a button." https://waypoint-learning.org
- **Fit 4 / Yes 3.** **CRM:** none.
- **Draft:** `spk5-goldstein`, "Seton Hall, Oct 20: what your MCP hiring challenge teaches"

## 11. Noah (surname not found): CTO, Bevyl
- **City:** "NYC / open to remote" (post only).
- **Email:** noah@bevyl.ai.
- **HN posts:**
  - **Jan 2026:** https://news.ycombinator.com/item?id=46466795
  - **Dec 2025:** https://news.ycombinator.com/item?id=46110948
- **Role source:** his own posts ("work with me (CTO, ex-Airbnb/Loom/Hightouch)"). The site names no people.
- **Hook 1 (2026-07-22, unsigned company post):** "AI UGC in 2026: Real Footage Beats Fake Faces". Avatar-style AI testimonials stop working; brands should use AI to edit real customer footage at volume. https://bevyl.ai/blog
- **Hook 2 (undated /about):** the north star is a finished, approved, on-brand video that gets posted, not a generated draft.
- **Weakest of the 11:** no surname, no signed essay, and the city is soft.
- **Fit 3 / Yes 3.** **CRM:** none (batch 3 bench only).
- **Draft:** `spk5-bevyl-noah`, "Seton Hall, Oct 20: AI that edits real footage"

---

## Bench and skips
- **Hold, founder status unconfirmed:**
  - **Saul Howard** (Anterior, saul@anterior.com; Sep/Jul/Mar 2026 posts). He has no title on anterior.com, and his personal site says London (possibly stale). He does have a strong hook: "AI is the new frontend" (2026-05-20), https://www.anterior.com/insights/building-ai/ai-is-the-new-frontend.
  - **Ori Schwartz** (Oboe, ori@oboe.fyi; Mar 2026). His role at Oboe isn't confirmed. He has good dated essays at https://orischwartz.com, e.g. 2026-02-27 "Even with a Fleet of Coding Agents, You Still Can't Recreate StackOverflow in a Weekend".
  - Either becomes draftable once a founder title is confirmed.
- **Not a founder (posted a personal email but is a recruiter, manager or engineer):**
  - Eddie Hammond (Kepler; CEO is Vinoo Ganesh)
  - Genci (Bustem; Founder/CEO is Oliver Brocato)
  - Adam (Amperos Health; CEO is Michal Miernowski)
  - Mike Hauschild (Layer Health; Boston/NYC, not a founder)
  - Casey (Evertune)
  - Leo Green (WireScreen)
  - Joshua Napoli (CVector; founders are Richard and Tyler)
  - Jerry (Numeral, engineering manager)
  - Can (Modal, hiring manager)
  - Jody Brookover (Child Mind Institute, PM)
  - Chris Poshka (Pathos), recruiting@starbridge.ai
- **Unidentifiable:**
  - Alp (Goblins, Williamsburg): no team page.
  - Arun (Arya Health): CEO is Kunal Sarda, who has no published email.
  - Maksym (Lantern): no team page.
  - Ian Woodfill (Cassidy): not named on the site.
  - swc@assemblygh.com: the domain doesn't resolve.
- **Wrong city:** James McCrindle (InfoHawk co-founder, London).
- **Not AI-native / out of lane:** Strobe Power (Brooklyn energy), Radar Labs, North Island Ventures (crypto fund), Furtim Modus.
- **Stealth, no hooks possible:** GC-backed stealth AI for engineering firms (CTO used a personal gmail).
