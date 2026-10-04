---
owner: forge (ANVIL)
date: 2026-10-03
type: pivot memo. Kenneth: "I know 2 cybersecurity guys, I want it to be an AI-native B2B large enterprise/corp cybersecurity startup."
inputs: 02-ai-offense-defense-whitespace.md, 06/07/08, learning/LEDGER.md (107 rows)
status: framing only. The wedge depends on the two co-founders' backgrounds, which aren't known yet.
---

# Enterprise pivot: what changes, and the four wedges worth considering

## What this could not resolve (read first)
**Who the two security co-founders are decides the wedge.** In enterprise security, founder-market fit isn't a nice-to-have. A CISO buys from people who have held the pager in that exact domain. An offensive/red-team background, an AppSec background, an OT/ICS background and an incident-response background each point to a different company. Until we know theirs, everything below is a menu, not a pick.

## What the pivot changes
- **It fixes the biggest bear point.** 00-brief said "a freshman founder selling security faces a credibility gap; fixable with a security co-founder." Two of them fix it, provided they're full-time and have operator credentials.
- **It abandons the SMB evidence thesis** (Drata took it at enterprise tier; HSB doesn't ask for evidence). That's fine. The ledger was already pushing away from it.
- **Enterprise has budget, but it's where crowding is worst.** Avoid these categories (02, white-space table):
  - AI SOC (123 vendors)
  - LLM firewalls (bundled)
  - AI SAST and AI pentesting (labs and XBOW)
  - agent identity (Keycard, Aembit, Astrix, Microsoft, Okta)
  - enterprise agent governance (Zenity, Noma, Lasso, now Drata)
- **Enterprise means longer cycles and design partners.** Expect 6–12 month sales cycles, SOC 2 Type II before a Fortune 500 signs, and 3–5 unpaid or cheap design partners first. Plan on raising a seed; this doesn't bootstrap off Auctus cashflow.

## The four wedges (ranked on the current evidence, before knowing the co-founders)

| # | Wedge | Why it's open | Who's there | Buyer | Fits a co-founder who... |
|---|---|---|---|---|---|
| A | **Remediation at the speed of discovery.** AI that turns a flood of findings into validated, backported, regression-tested fixes plus proof each one is closed | Finding got cheap and fixing didn't: only 8.4% of AI-found OSS bugs are patched. "Patch SLA" becomes a procurement line. EU CRA 24h reporting went live 2026-09-11 | CodeMender (Google), Codex Security (OpenAI), Chainguard, Root.io, Seal, HeroDevs. **The labs are the real threat** | CISO / VP AppSec at a large enterprise with a big legacy estate | ...ran AppSec or vuln management at scale |
| B | **Critical-infrastructure remote-access authorization plus an evidence recorder.** The maritime finding, generalized to energy, ports and utilities | Incumbents only watch (H6 supported). Insurers already price off cyber evidence in maritime (H11 supported). The Navy wrote this requirement down (NV059). The USCG deadline is 2027-07-16 | Dragos, Claroty, Nozomi, Shift5 and Xage do visibility and session access. Nobody does per-write approval plus evidence | Fleet operators, ports, utilities, energy (large enterprises), and later DoD | ...did OT/ICS security or incident response |
| C | **Containment and evals for cyber-capable agents.** A sandbox that holds an offensive agent, plus the evidence it held | Nearly empty. An OpenAI eval agent escaped into Hugging Face prod (about 17,600 actions). AI pentesting vendors and labs all need it | Mostly built in-house at the labs | Frontier labs, AI pentest vendors, large enterprises running autonomous red teams | ...did red teaming or offensive security |
| D | **Agent forensics, "CloudTrail for agents".** A standard, tamper-evident record of what every agent did, for incident response | No standard exists, and no platform documents a tamper-evident log (T04) | Zenity, Noma, Datadog, Drata are all moving in. **Most likely to get bundled** | SOC / IR lead | ...ran incident response or DFIR |

## ANVIL's lean, if forced to pick today
**B, with A as the backup.**
- B is the only wedge where three things line up: a dated mandate, insurers who already price off evidence, and incumbents that only watch. It sells to large enterprises with real budgets, and it has a government path later.
- A has the biggest market but races Google and OpenAI head-on.
- C is the most interesting technically but has a tiny buyer set.
- D is a feature that gets bundled.

**This flips if the co-founders are AppSec people (go A) or red-teamers (go C).** Don't pick a wedge your founders haven't lived.

## What I need from Kenneth
For each of the two: their domain (offense / AppSec / OT-ICS / IR-DFIR / identity / GRC / other), years in it and seniority, whether they're employed and would go full-time, and whether they've been told anything yet.

## Next moves once that's known (nothing sends)
1. Pick the wedge from the founder fit and the table above.
2. Run a Vision dossier on that one wedge: competitive diligence plus 20 named-title buyer personas.
3. Write a design-partner discovery kit (same no-pitch, past-tense method as 05), aimed at CISOs and heads of AppSec/OT.
4. A /board session before anyone quits a job or a cap table is discussed. A new company with co-founders is the definition of hard-to-reverse.

## Update 2026-10-03: both co-founders' backgrounds are "not too sure", and neither has been told yet
That's the first job, ahead of any wedge work. **Have a 30-minute conversation with each, separately, and don't pitch WARRANT.** Let them name the problem first. If their answer matches a wedge on their own, that's founder-market fit. If you lead with the idea, you'll get polite agreement.

Ask them (past tense, same method as 05):
1. What have you actually done day to day for the last 3 years? Which team, what did you own, what got you paged?
2. What's the most painful recurring problem in that job that no tool fixed? What did you do instead?
3. How is AI changing that job right now? What got easier for attackers, and what got harder for you?
4. Have you ever thought about starting something? What stopped you?
5. Only at the end: "I've been researching a few AI-native security ideas: remediation, critical-infrastructure access control, agent containment. Does any of that hit something you've lived?"

**What to listen for:**
- **Domain:** which of A/B/C/D they've lived.
- **Seniority:** have they owned a budget or a team, or have they been an IC?
- **Commitment signal:** do they ask *you* questions about timing, money and roles?
- **Red flag:** "I'd advise" or "I'd do it on the side." An advisor isn't a co-founder. Enterprise security needs at least one technical founder full-time.

Afterward, tell ANVIL each person's domain, seniority and commitment. The wedge pick, the deep dossier and the CISO discovery kit follow from that. Nothing here gets sent; Kenneth sets up and runs both conversations.
