---
owner: auctus (TORQUE)
date: 2026-10-03
type: WARRANT Phase 0, Track B call sheet (10 SMB discovery calls)
routed_from: os/forge/routed/2026-10-03-warrant-smb-validation.md
kit: os/forge/research/cyber-2026-10/05-validation-kit.md
status: DRAFT. Kenneth makes every call. Nothing here sends.
class: A (names and phones, stays on Claude, never the revolver)
---

# WARRANT Track B: 10 SMB discovery calls

**This is a discovery call, not an Auctus pitch.** No deck, no proposal, no Auctus offer. Ask Q1 to Q6 in order and hold Q7 for the last 5 minutes. "Interesting" doesn't count as a pass.

**Pass (the only thing that counts):** a *named* agent or automation with write access to money, email or customer records, **in production now**. A pilot doesn't count, a plan doesn't count, and "we use ChatGPT" doesn't count.

## Read this before dialing: what the pipeline already says

Kenneth has had **4 decision-maker conversations** in the brokerage pipeline where AI usage came up (Mission Realty 08-19, The Gallery 08-19, HomeQuest 08-19, BHS Hoboken 08-20). Every one ended at "ChatGPT, used by hand, no automations." Those were sales calls, not kit calls, so they aren't logged as kit results. As a prior, though, it's **0 of 4** for agents with write access in RE brokerage. So I've weighted this list toward title, mortgage and the few brokerages with evidence of a production tool (an AI ISA, Lofty, "AI-driven lead gen"). Those three known negatives are left off on purpose. Re-calling them would only log a fail we already know.

**Selection bias:** this list is deliberately skewed toward likely agent users. Read a 3/10 pass here as a *ceiling* on the SMB base rate, not an estimate of it.

## The 10, ranked by chance of a pass

Every phone below is either dyno-verified or a number Kenneth has held a live conversation on. Two higher-prior targets are **gated**, see below.

| # | Firm (vertical, size) | Who | Phone | Warmth | Why they might pass |
|---|---|---|---|---|---|
| 1 | EFK Group (PR/marketing agency, Trenton) | Randy, Head of AI; Eleanor Kubacki, CEO | 609-393-5838 | **Met 09-02** | Bought a custom AI platform holding workflows *and financials*; has a Head of AI. ⚠ Off-vertical, see flags |
| 2 | Jill Biggs Group, CB Hoboken (RE mega-team) | Jill Biggs | 201-798-3300 ✓ | Replied 06-20 | 6,000+ closings, so a team that size almost certainly runs CRM drip or an ISA that emails and texts leads |
| 3 | Hauss & Dwell (RE brokerage, Hoboken) | Julio Gallardo, Broker/Founder | 201-877-5815 ✓ | Contacted | Their own job copy says "AI-driven lead generation" |
| 4 | Hudson Digs Realty (RE brokerage, WNY) | Michael Dibi, BoR | **201-749-2056** ✓ | Contacted | Runs Lofty CRM, whose AI assistant can text and email leads on its own. ⚠ deals.json lists 703-217-1659; dyno verified the 201 number |
| 5 | Bond Street Mortgage (mortgage, Paramus, 51-200) | James Di Piazza, CEO | (201) 740-6363 ✓ | Gatekeeper "very nice" | A scaling LO shop is likely to run automated borrower email and doc-chase |
| 6 | Scott Title Services (NJ title, Shrewsbury) | Richard Scott, Principal | 732-842-9900 ✓ | Contacted | Money-moving (wires, escrow); active order pipeline |
| 7 | Hometown Title Agency (NJ title, Elizabeth) | Lenin Paredes, Owner/CEO | (908) 469-8441 ✓ | Gatekeeper said owner reachable | Money-moving; investor/LLC buyer book |
| 8 | Stanton Company REALTORS (RE, Montclair) | Richard Stanton, Broker/Owner | (917) 536-8257 (cell) | **Paying client** | Will take the call. ⚠ See contamination flag |
| 9 | SPiRALNY (RE brokerage + training, SI) | Marcel Bellucci, Founder/CEO | 917-532-6019 ✓ | Contacted | Bills itself as tech-forward; runs an agent-training arm |
| 10 | Brown Harris Stevens NJ, Hoboken (RE) | Richard Woodhold | 551-655-4130 | **Good convo 08-20** | Low odds (ChatGPT only), but warm. A brand-level CRM automation would count |

✓ = dyno phone-verified.

**Gated (not callable until verified, per the hard rule):**
- **Action Title Research** (NJ title, ~60 staff, PE-backed; CEO Christopher Leonard was hired to scale the MaestroX automation platform). This is the **highest prior in the whole pipeline**, but dyno logged the phone as *unverified* on 07-01. Run `/enrich` (bosch) on it. If it clears, it replaces #10.
- **Hudson Valley Home Connection** (RE, Newburgh; runs Ylopo, whose AI texter works leads unattended). Still at the *sourced* stage with no verified phone. Same path: bosch first. If it clears, it replaces #9.

## Flags Kenneth decides on

1. **EFK is off-vertical, and it COUNTS** (ANVIL ruling, 10-03). The bar is any 10-200-staff SMB with a production agent that has write access. Log the real vertical ("PR/marketing agency").
2. **Stanton counts, with a tag** (ANVIL ruling, 10-03). Log with `--relationship auctus_client --installed-by auctus|kenneth|other`. **Track B passes only if 3/10 holds without that row.** A pass from an agent we installed proves the channel, not demand.
2b. **2/10 is a fail, not a near-miss.** The sample is biased toward likely users. Separately, deals.json shows Stanton as `stage: lost`, while the log and notes say *won* on 08-24 for $3,000. That's the board rename bug again, and it's lambo's to correct.
3. **EFK, BHS, Jill Biggs and Stanton are lambo-owned threads** (each replied or met). Close the open Auctus question first ("are we a yes or a no on the proposal?"). Then ask for the research conversation as a *separate* 15 minutes. Don't use WARRANT questions to revive an Auctus deal, and don't let an Auctus close ride on a WARRANT call. After each call, log the touch to lambo as you normally would.

---

## The call (same structure for every target)

### Opener: cold or lightly touched (#2-7, #9)
> "Hi [name], it's Kenneth Lionel. I run Auctus Systems in NJ, and right now I'm doing research on how [brokerages / title agencies / mortgage shops] your size actually use AI day to day: what's running, what's broken, what your insurer is asking about. No pitch. Could I get 15 minutes, now or later this week?"

### Opener: someone Kenneth has already spoken to (#1, #8, #10)
> "[Name], Kenneth from Auctus. Separate from anything we've talked about, I'm researching how firms like yours are running AI tools, and you're one of the people I'd actually trust to give me a straight answer. 15 minutes this week?"

*#1 EFK: ask for Randy by name and reference the 09-02 meeting. #8 Stanton: lead with how the work is going for him. #10 BHS: Woodhold specifically, after 1pm.*

### Voicemail (25 seconds)
> "Hi [name], Kenneth Lionel, [number]. I'm researching how [vertical] firms in North Jersey use AI tools and what their insurers are starting to ask about it. Not a sales call. I'd value 15 minutes of your view. Again, [number]."

### The questions: verbatim from the kit, in order
1. Walk me through every AI tool your team used last week. *(List them. Ask the next question about each one.)*
2. Can any of those *do* something without a person clicking, like send an email, move money, update a customer record or post something? Which ones?
3. Who set it up? Do you have one login, or an API key someone pasted somewhere?
4. Has one ever done something you didn't expect? What happened, and how did you find out?
5. What does your insurance renewal ask about AI? Who fills it in? *(Ask them to forward it if they will.)*
6. Are you on Microsoft 365 Business Premium? Has your IT provider mentioned Agent 365 or Copilot governance?
7. *(Last 5 minutes only. Revised 10-03: price the evidence, not the gate.)* If one report covered every agent you run across every tool, showed what was approved, held or blocked, and your insurer accepted it at renewal, is that worth $99–$299 a month? Who would pay: you, or the person who set up the agent?

**Close:** "Who else should I talk to?" (that sets `referral_given`). Then thank them and hang up. No Auctus follow-up in the same breath.

**Vertical prompts for Q2 if they go blank:**
- *Title:* "Does anything send closing-status emails, wire instructions or payoff requests automatically? CloseSimple, Qualia Connect, SoftPro automations?"
- *Brokerage:* "Does your CRM text or email new leads on its own? Follow Up Boss action plans, Lofty's assistant, Ylopo?"
- *Mortgage:* "Does anything chase borrower documents or send status updates without an LO touching it?"

---

## After each call: log one line (no names, no firms)

```
python os/auctus/warrant-smb/log_call.py --role "broker-owner" --size 10-50 --vertical "RE brokerage" \
  --pass false --evidence "ChatGPT by hand only; CRM has no automations on" --m365 null --referral true
```

The script writes to `os/auctus/warrant-smb/calls.jsonl` using the kit's exact schema. It refuses a line whose evidence or vertical contains any firm or person name from this sheet. TORQUE can't write into forge, so ANVIL copies or reads lines from there.

**Kill math (ANVIL ruling 10-03):** 3 of 10 passes are needed by 2026-12-01, counted WITHOUT the auctus_client row. 2/10 is a fail. If it's **0 of 6 by mid-November**, stop and write the retro rather than pushing to 10.
