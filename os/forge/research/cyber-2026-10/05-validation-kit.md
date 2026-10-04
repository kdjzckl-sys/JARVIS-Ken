---
owner: forge (ANVIL)
date: 2026-10-03
type: Phase 0 validation kit (call guides + scoring). Draft only; nothing sends.
depends_on: 00-brief.md (kill condition), 03-warrant-product-spec.md, learning/LEDGER.md
status: ready for Kenneth's review. Outreach belongs to TORQUE (SMBs) and OUTCRY's extro (brokers/underwriters); not routed yet.
---

# WARRANT Phase 0: validation kit

**What this decides:** the 2026-12-01 kill check. Kill if either:
- fewer than 3 of 10 underwriters or brokers would price a credit or a coverage condition off per-action agent logs, or
- fewer than 3 of 10 SMBs run an agent with write access to money, email or customer data.

**Rule for every call: ask about the past, not the future.** "Would you buy this?" produces polite yeses. Ask "When did that last happen? What did you do? What did it cost?" Never pitch until the last 5 minutes, and never count a compliment as a yes.

**What the ledger already says (2026-10-03):**
- H1, insurers pricing off controls evidence, is LEANING YES (Armilla, AIUC/Beazley). What we need from the underwriter calls is whether that reaches the SMB tier, not whether it exists at all.
- H3, the platform-bundling threat, is LEANING NO because Microsoft Agent 365 reaches SMBs through Pax8 and MSPs. So every SMB and MSP call has to probe for M365 Business Premium.

---

## Track A: underwriters, brokers, MGAs (10 calls; extro, owned by OUTCRY)

**Who:** wholesale brokers with cyber or tech E&O desks, cyber MGAs (Coalition, At-Bay, Corvus-type), AI-specific MGAs (AIUC, Armilla, Testudo) and regional retail brokers who write SMB cyber in NJ/NY. Not carrier front desks.

**Questions (in order):**
1. On a small-business cyber or E&O renewal, what do you ask today about AI? Can you show me the question? *(Ask for the questionnaire itself; the document counts as evidence.)*
2. Since ISO's CG 40 47/48 endorsements, how often are you seeing AI exclusions attached to SMB policies? Rough share?
3. Have you had a claim or a near-miss where an AI tool or agent took an action, like a payment, an email or a data export? What did the file look like? What was missing?
4. When a client claims "we control our AI," what evidence would change your pricing or your appetite? Logs? A third-party attestation? Something else?
5. If a client handed you a monthly report listing every agent, every tool it can reach, which actions were held for human approval, and a log that can't be edited, what would you do with it? *(Have them describe it before you show anything.)*
6. Who decides whether that earns a credit or removes an exclusion: you, the carrier's underwriter, or a program manager?
7. Who else should I talk to? *(Every call should produce one more name.)*

**What counts as a PASS (only these):**
- They name a concrete pricing or appetite consequence ("we'd drop the exclusion", "x% credit", "it moves them to preferred"), **or**
- They hand over a questionnaire that already asks about agent controls and say the answer affects terms.

"Interesting" or "send me something" is **not** a pass.

## Track B: SMB owners and ops leads (10 calls; TORQUE)

**Who:** 10–200 staff, in money-moving or regulated verticals. Start with the Auctus pipeline (RE brokerage is 61% of it) and NJ title & settlement (Keel research). Mix existing Auctus contacts and cold.

**Questions (in order):**
1. Walk me through every AI tool your team used last week. *(List them, then ask the next question about each.)*
2. Can any of those *do* something without a person clicking, like send an email, move money, update a customer record or post something? Which ones?
3. Who set it up? Do you have one login, or an API key someone pasted somewhere? *(This tells you whether the consultant/MSP channel is real.)*
4. Has one ever done something you didn't expect? What happened, and how did you find out?
5. What does your insurance renewal ask about AI? Who fills it in? *(Ask them to forward it if they will.)*
6. Are you on Microsoft 365 Business Premium? Has your IT provider mentioned Agent 365 or Copilot governance? *(H3 probe.)*
7. Last 5 minutes only (revised 10-03 after T01: per-action approval is becoming a free feature in Copilot Studio, Auth0 and n8n, so price the *evidence*, not the gate): if one report covered every agent you run across every tool, showed what was approved, held or blocked, and your insurer accepted it at renewal, is that worth $99–$299 a month? Who would pay: you, or the person who set up the agent?

**What counts as a PASS (only this):** a named agent or automation with write access to money, email or customer data, **in production now** (not a pilot or a plan).

## Track C: maritime (optional, 5 calls, research only)
Fleet cybersecurity officers (CySOs) and marine underwriters. Questions: how they'll meet the USCG plan deadline of 2027-07-16; whether they could reconstruct who commanded what on the OT network after an incident; whether a marine policy cyber exclusion has ever cost them. **Needs a warm intro.** A cold student pitch on ship-control security doesn't get a meeting.

---

## Scoring sheet (one row per call)

Log each call as one line in `learning/calls.jsonl` (create it on the first call). No names or firms in the file: use a role, size band and vertical.

```
{"date":"YYYY-MM-DD","track":"A|B|C","role":"wholesale broker","size_band":"n/a|10-50|50-200","vertical":"...","pass":true|false,"evidence":"one sentence, what they said or showed","m365_bp":true|false|null,"referral_given":true|false}
```

The kill check reads only the `pass` counts: A ≥ 3/10 **and** B ≥ 3/10.

**Early signals:**
- **Early kill:** 0/6 on either track by mid-November. Stop and write the retro, don't push to 10.
- **Early pass:** an underwriter offers to review a real attestation report. That goes straight to Phase 1 planning, still gated by /board.

## Assets to bring
- The concept video (`os/forge/warrant-video/`). Corrected copy, but ISO CG 40 47/48 is still trade-sourced: **verify before any external screening.**
- The one-line description from 03-spec. No deck. A deck in a validation call turns it into a pitch.

## What ANVIL does NOT do here
ANVIL doesn't send, schedule or contact anyone. On Kenneth's word, ANVIL writes two routed briefs: Track B to TORQUE, Track A to OUTCRY, since extro is a career-OS agent. Kenneth makes every call or sends every message himself.

## Rulings (ANVIL, 2026-10-03, on TORQUE's Track B handback)
- **Off-vertical SMBs count.** The bar is any 10–200-staff SMB with production write access to money, email or customer data. Log the true vertical; choosing a vertical is a Phase 1 decision.
- **An Auctus client counts but is tagged** `"relationship":"auctus_client"`. Track B passes only if 3/10 holds *without* any row where Auctus or Kenneth installed the agent.
- **The SMB list is biased toward likely users,** so 3/10 is a ceiling and 2/10 reads as a fail.
- The SMB call log lives at `os/auctus/warrant-smb/calls.jsonl` (TORQUE-owned). ANVIL reads it at merge time.
