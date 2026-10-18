# super-agents.app: digest (internal, 2026-10-16)

Read by TORQUE from the 16 transcripts in `transcripts/`. Everything below is paraphrased. Each income or result figure the creator states is marked **(unverified, seller's claim)** and must never be repeated as fact.

## Verdict first

**Kenneth is mostly right.** About 60% of the runtime is selling: the affiliate funnel, the high-ticket coaching pitch, income screenshots, and five "mindset" videos that run about 30k words, roughly half the course, with nothing to do with building anything. The build lessons show one person typing a wish into Base44 and accepting the first result. The course names no verification, cost control, failure handling or security practice, and it leaks an API key on camera.

**The 10% worth keeping:**
1. **The three lenses.** Pick what to automate by asking whether it makes money, saves time or saves money. That's Auctus's own framing, so it confirms the pitch rather than teaching anything new.
2. **"If you can write your day as steps, an agent can run it."** This is from Base44's official office-hours session, not the course author. It's the cleanest explanation of agents for a non-technical owner we've seen. Use it, in our words.
3. **Speed-to-lead measured from message timestamps.** Use the time between a lead arriving and a rep reacting, per rep. It's concrete and cheap, and it matches our existing Response-time presentation.
4. **Instrument before you pitch.** The Instagram/Meta lesson pulls the business's own numbers (spend, cost per lead, retention) through a system-user token. The data-access idea is useful; the "let it reply to comments and post for you" part is not.
5. **The "receipts to sheet" pattern.** Parse emailed receipts into a sheet and send a weekly summary. It's a small personal example, but the same pattern is a real SMB spend audit.

## Per lesson

### M1. Which super agents to build (17c61c4a…)
- **Technique:** dump your whole life and business context into a chatbot, then ask for the "best use cases, be extremely creative". The output is a list of agent ideas, such as a morning brief, a sales-call reviewer, an ad-spend watcher, and an "advisor board" trained on famous investors' books.
- **Concrete:** the three lenses (make money / save time / save money) as a filter.
- **Fluff:** "board of billionaire advisors" from scraped books. There is no method for checking whether any idea pays.
- **Claims:** a client cut a post from 3 h to 35 min and charges "thousands per month"; students reach $10k–$50k per month **(unverified, seller's claim)**.
- **Useful to Auctus:** partly. Keep the lens filter. The idea-generation prompt is generic.

### M2a. How to sell Base44 websites (007f94dc…)
- **Technique:** search a niche plus a city on Google Maps, find businesses with no site, build a demo in minutes, then cold call with "I already built yours". Upsell ads, review automation and dashboards.
- **Concrete:** pre-building a demo before the call is a real pattern-interrupt. The "position it as an outcome, not a deliverable" line is right.
- **Problems:**
  - Pricing is $500–$1,000 one-off, the bottom of the market.
  - It suggests a "review automation" that only lets 5-star reviews through. That is review gating, which Google's review policy prohibits and the FTC's 2024 consumer-review rule treats as review suppression.
  - It suggests doing free work "for a testimonial" and then implying a client relationship.
- **Claims:** "100–150 cold calls a day" when the author started **(unverified, seller's claim)**.
- **Useful to Auctus:** partly. The demo-first call is worth testing for the Diagnostic. The offer is "website", which we no longer sell, and the review-gating idea is rejected.

### M2b. "AI money printing bot" (2e6f133b…)
- **Technique:** one prompt that scrapes Maps for businesses with no site, auto-builds a site for each, and auto-sends a personalized cold email with the link. It runs through Gmail, then "Instantly" for volume, at 100+ emails a day.
- **Concrete:** the Maps Places API setup steps, and the idea of a personalized artifact inside the first touch.
- **Problems:**
  - Fully automated cold sending from a personal Gmail.
  - No verification of who receives it, and no CAN-SPAM footer or physical address.
  - It mentions an ElevenLabs voice-calling add-on as "low-key a bit illegal". That likely refers to AI-voice robocalls, which the FCC ruled in 2024 fall under the TCPA.
- **Claims:** $10M+ in client results; a list of month-over-month jumps such as $7k→$47k in 30 days **(unverified, seller's claim)**.
- **Useful to Auctus:** no as built; it violates every TORQUE hard rule. The *personalized artifact* idea survives only as a draft that passes dyno.

### M3. Vibe-coding the community dashboard (88a8e994…)
- **Technique:** speak a long wish-list into Base44 (feed, live chat, wins channel, affiliate links, course modules, leaderboard, an "Eric AI" trained on the course transcripts), then iterate on colours and fixes by chat.
- **Concrete:** a knowledge-base bot built from your own transcripts is a real, cheap internal tool. Speaking the spec out loud is a decent ideation habit.
- **Fluff:** "AI killed software, so build everything yourself". The usage-tracking leaderboard has no consent design beyond "they can opt out".
- **Useful to Auctus:** partly. "Ask-our-SOPs" bots for a client's own documents are a sellable build. The rest is not.

### M4. "Better product than Skool in 1 hour" (95e98614…)
- **Claim:** a one-hour Base44 build beats a product that took 7 years and over $100M.
- **Reality:** a feature list is not a product. There is no comparison of reliability, payments, moderation, scale or support. The $100M figure is asserted from memory **(unverified)**.
- **Useful to Auctus:** no as an argument. The honest version of the point, "audit your subscriptions and replace the ones that are thin forms over a spreadsheet", is a cost-cutting exercise we can teach with a build-vs-buy test.

### M5. Base44 office hours: what are superagents? (YouTube HagyDDWLlxU)
- This is the vendor's own community session, the most substantive video in the set.
- An app agent is a chat bot inside one app. A "super agent" works across the workspace, connects to tools and runs scheduled jobs.
- The workday-as-steps framing.
- Route cheap models to chat and expensive ones to complex jobs, which is our routing law.
- A "soul" markdown file sets identity; memory can be private or shared.
- **Useful to Auctus:** yes, for the framing. It is Base44-specific, so translate it to AGENTS.md / CLAUDE.md for our course.

### M6. Mindset ×5 (limiting beliefs 97926830…, reality tunnels 2db4144d…, conscious congruency 9ea2dd0b…, dopamine 597c150c…, Gateway Experience 8d53234e…)
- **Content:**
  - Write down your feared outcomes and label them "faulty".
  - Pop-psychology "95% subconscious".
  - Jungian shadow.
  - A dopamine detox of "no TV, no girls, nothing but gym and business".
  - The CIA "Gateway" tapes to "warp reality".
- The reality-tunnels video is 16k words and skimmed only. Its one business-relevant idea is that a belief formed early ("salespeople are annoying") can make someone avoid sales work.
- **Claims:** $30k a month within 5 months of using the tapes; students booking calls after affirmations **(unverified, seller's claim)**.
- **Useful to Auctus:** no. Nothing here belongs in a course for owner-operators. Kenneth's own non-negotiables live in BALLAST, not here.

### M7a. Vibe-coding a speed-to-lead tracker (41194c6d…)
- **Technique:**
  - A lead arrives in a Slack channel through the CRM's automation.
  - A rep reacts with an emoji when they call.
  - A small app timestamps the reaction against the lead post and shows average response time per rep.
  - Setup is a Slack app with event subscriptions (reaction_added) and OAuth scopes.
- **Concrete:** yes. It measures the thing that matters with tools the team already uses. The author shows the access token on screen.
- **Useful to Auctus:** yes. It is the measurement half of our Response-time offer and could serve as a Diagnostic exhibit.

### M7b. SEO-ranked blogs (4b0e7864…)
- **Technique:** Base44 drafts a post, Claude rewrites it "longer and SEO-optimized", then publish.
- **Concrete:** nothing measurable is shown, so it isn't useful. Long AI-written posts with no first-hand data are the content Google's helpful-content guidance downranks.
- **Useful to Auctus:** no. Our newsletter's "every figure is third-party and checkable" rule is the opposite approach and better.

### M8. DoorDash expense bot (b1694774…)
- **Technique:** scan Gmail for receipts, write them to a Google Sheet, and send a Monday summary on WhatsApp.
- **Claim:** about $2.6–2.7k (CAD) spent, which took 2 minutes instead of 15–30 minutes by hand **(his personal data; illustrative)**.
- **Useful to Auctus:** partly. The pattern generalizes to vendor-invoice and subscription audits for an SMB.

### M9. How to connect APIs (5d10544e…)
- **Content:** API means connecting apps that aren't in the built-in list; OAuth means log-in-to-connect. Base44 claims about 32,000 connectable apps **(unverified)**.
- **Useful to Auctus:** no beyond vocabulary. Our course covers this properly with MCP and env-var key handling.

### M10. Instagram/Meta data and automation (67b75951…)
- **Technique:** create a Meta app, then a business-portfolio system user, assign the ad accounts and IG account, and generate a long-lived token with insights/ads_read scopes. Paste it into the agent, then ask for daily spend, cost per lead and reel retention.
- **Concrete:** the system-user token route is the correct way to give a tool read access without a personal login.
- **Problems:** it pushes write scopes (auto-replying to comments, posting, DMs) with no approval step, and repeats the income claims **(unverified, seller's claim)**.
- **Useful to Auctus:** partly. Read-only ad and engagement reporting is a real "weekly numbers" build. The auto-replying and auto-posting part is rejected.

## Patterns across the course

- Every build lesson ends at "it works on my screen". No lesson checks output quality, handles a failure, logs anything or estimates cost.
- Secrets are handled carelessly: a Slack token and an API key are visible on screen, and keys are pasted into chat.
- Outbound is fully automated with no consent, verification or compliance step.
- The product sold is Base44 affiliate revenue plus a coaching upsell; the "$6,000 course" anchor is a marketing frame.
