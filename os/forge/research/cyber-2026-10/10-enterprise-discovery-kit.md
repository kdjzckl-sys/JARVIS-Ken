---
owner: forge (ANVIL)
date: 2026-10-03
type: design-partner discovery kit, enterprise / critical infrastructure (wedge B in 09). Draft only; nothing sends.
depends_on: 08-overnight-synthesis.md, 09-enterprise-pivot.md, console at https://claude.ai/artifact/6Z1XiTSowFjpYcRt4itzHS
status: ready. Becomes the main kit if the co-founder conversations confirm wedge B. Swap Section B for AppSec questions if they point to wedge A.
---

# WARRANT enterprise discovery kit (wedge B: remote access to OT + agent writes)

**Goal:** 5 design-partner conversations that answer two questions.
1. **Does a named budget owner have the per-write problem?** A remote session is approved once and then trusted for everything, and nobody can show afterwards which command came from where.
2. **Would they put a broker plus a recorder on one real asset for a pilot?**

**Proposed kill check (needs Kenneth's ratification):** by 2027-01-15, fewer than 2 of 5 say "yes, on one asset" to a pilot, OR no technical co-founder is committed.

**Method:** same as 05. Ask what happened last time, not what they would buy. Show the console only in the last 10 minutes, and only after they've described the problem in their own words.

## Who (by title, not name)
| Segment | Titles | Why them |
|---|---|---|
| Tanker / bulk / container fleet operators (US-flagged first) | Company Cybersecurity Officer (CySO), DPA, Technical Superintendent, Fleet IT/OT lead | USCG plan due 2027-07-16; they own remote OEM access |
| Port & terminal operators | Facility Security Officer, OT/automation lead, CISO | Same rule; cranes and terminal OS take vendor sessions |
| Marine insurers / P&I clubs / class | Marine cyber underwriter, loss-prevention lead, class cyber surveyor | They price off DNV assessments (H11); they decide whether a record matters |
| Utilities / energy (adjacent) | OT security lead, NERC CIP compliance manager | Same remote-vendor problem, bigger budgets, later market |

## Section A: their world (15 min)
1. Walk me through the last time an OEM or vendor connected remotely to a vessel or plant system. Who approved it, how, and how long was the session open?
2. During that session, could anyone on board or onsite see which commands were sent? Where would that record be today?
3. Has a remote session ever changed something it wasn't supposed to, or something nobody could explain afterwards? What did reconstructing it take?
4. How are you approaching the Coast Guard cyber plan (due July 2027)? What's still unsolved in the access-control and incident sections?
5. On newbuilds under IACS E26/E27, what does the class surveyor actually ask to see for remote access? On your older ships, what do you show?

## Section B: the money (10 min)
6. Who owns the budget for remote-access tooling: IT, OT/technical, security or compliance? What did the last purchase in this area cost and how long did it take?
7. Has your insurer or P&I club asked about remote-access controls at renewal? Did the answer change terms?
8. Is there a vendor in this slot today (Claroty SRA, Xage, Cydome, OEM portal)? What does it not do?

## Section C: the pilot ask (last 10 min, console shown)
9. Show the console: the vessel scenario, the setpoint held for the Chief Engineer, then tamper and verify. Ask: "If this sat on one ship's VSAT link for 60 days, what would it need to prove for you to keep it?"
10. What would block a pilot? (OEM warranty, class approval, satcom contract, crew workload, IT security review.)
11. Who else should I talk to?

## What counts as a PASS
- **Named:** they name a specific asset (a ship, a terminal) and a specific blocker they'd work through. That's a pilot "yes, on one asset".
- **Strong signal:** an insurer or class contact says a sealed command record would change an assessment, or they'd want to see one.
- **Not a pass:** "interesting", "send me the deck", or a yes conditioned on "once you're class-approved".

## Logging
Same scheme as 05. Log one line per call to `learning/calls.jsonl` with `"track":"E"`, a role, a segment and a size band, and no names or firms.

## Where the warm paths are
- **OUTCRY's Track A list:** the specialty-carrier SVP who writes marine is a natural first call for both the insurer and the fleet side.
- **Kenneth's two security contacts:** ask who they know in maritime or OT once their domains are clear.
- **Cold maritime outreach doesn't work for a student.** Every first call here should come through a referral.

## Not in scope
No outreach is sent by ANVIL. No product code beyond the console prototype until a partner says yes on one asset and the co-founder question is settled. Then the next step is a `/board` session, not a build.
