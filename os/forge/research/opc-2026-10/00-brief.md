---
owner: forge (ANVIL)
date: 2026-10-04
type: learning layer + synthesis (one-person company / OPC)
inputs: learning/LEDGER.md (229 rows, 5 passes), learning/passes/T01-T05.md
status: desk research only. Zero first-hand data from Auctus folded in yet.
---

# The one-person company: what the data says (2026-10-04)

## What this could not resolve (read first)
1. **H5, the Auctus-shaped question, is still open.** Not one verified solo AI-automation operator has disclosed revenue, client count *and* margin. The kill-check grade is CONTESTED (+0, n=4 primary rows). The person who coined the "AI automation agency" model went from 2 to 40 staff in 18 months, which suggests the model scales by hiring, not by agents.
2. **Nobody measures hours per week for a solo operator.** The "agents run the back office in under 5 h/week" claim can't be scored directly, only bounded by benchmarks.
3. **No dataset separates AI-leveraged solo founders from all solo founders, or counts the contractors behind "solo" revenue.** Base44 had 8 staff at exit. Medvi outsources its doctors, pharmacy and compliance.
4. **The NJ S-corp trigger (~$100–120k profit) is the research agent's own arithmetic.** It needs a CPA before anyone acts on it.

## The ledger in one table

| H | Claim (short) | Status |
|---|---|---|
| H1 ★ | Solo $1M+ businesses happen at a real base rate | **SUPPORTED**, but thin: 0.2–0.4% of US no-payroll firms (Census) |
| H2 | Solo founders are rising and not worse | Leaning yes: they survive better, while teams win the top decile |
| H3 | AI-native ≈ $1M+ revenue per employee | Leaning yes on score, **weak on substance**: hit products only; cohort medians are $141–237k |
| H4 | Distribution is the binding constraint | **SUPPORTED** (56% of failures are marketing vs 6% tech) |
| H5 ★ | Solo AI agency: multiple clients, ≥60% margin, no hires | Leaning yes on score, **CONTESTED on primary rows**: the margin holds, the scale isn't shown |
| H6 | Productized beats hourly | **SUPPORTED** on exit value; weaker on revenue ceiling |
| H7 | Solo businesses are sellable | **SUPPORTED**, but services sell at ~1.2x profit vs ~2.7–3.9x for SaaS |
| H8 | NJ: LLC → S-corp at $40–80k → holdco later | **CONTRADICTED** on the number and on Alt. Ego's entity |
| H9 | Burnout is the dominant failure mode | Contested: cash (70%) and product-market fit (43%) dominate; key-person risk is real |
| H10 | VCs fund solos; a one-person unicorn by 2028 | **CONTRADICTED**: solos got 14.7% of priced-round cash; no verified one-person $1B |
| H11 | Governments formalizing the OPC (China, India) | **SUPPORTED** on policy; outcomes are thin |
| H12 | Agents run the back office at under 5 h/week | **CONTRADICTED**: 30–56% on realistic multi-step business benchmarks |
| H13 | A student can run an OPC | **SUPPORTED**: SHU leaves student IP with the student; FAFSA business exclusion restored |

★ = kill-relevant. Score definitions are in `learning/score.py`. H3 and H5 are cases where the mechanical score is more generous than the primary evidence; read the kill-check grade, not the status.

## Verdict
**The OPC is a real, rising, sellable form, but the version that works in the data is not the one in the hype.** The hype says: one person, agents do everything, venture scale. The data says:
- the median solo business is small;
- the top 0.2–0.4% clears $1M;
- the winners built distribution first and sell something recurring;
- agents handle the deterministic back office, not the judgment.

"One person" really means one owner with a lean contractor bench.

## What this means for Kenneth

**Auctus (the cashflow OPC)**
- **Plan around $150–500k, not $1M.** The solo-agency band is $80–180k on 4–8 retainers. Getting past it takes productization, not more hours.
- **Change the offer's shape:**
  - a fixed-scope install of about 7 days with a visible week-1 result;
  - then a monthly run fee that includes an ROI report.
  The $2,500 one-off on its own is the shape the market values lowest (services at ~1.2x vs recurring at a 25–40% premium).
- **Pick one vertical and one channel.** Use the vertical already chosen for Keel (NJ title & settlement) or RE brokerage. Make the channel founder-led content built from anonymized before/after ROI reports. Distribution is the constraint (H4), and outbound to date has produced 0 booked meetings.
- **Automate in this order:**
  1. scheduling and bookkeeping (weekly human review);
  2. tier-1 support and CRM hygiene;
  3. outbound stays at drafts.
  A human signs anything that moves money, touches production or makes a promise to a customer. This matches the fleet's existing draft-only rules; the evidence backs them.

**Alt. Ego (the big bet), entity call**
- **Form it as a Delaware C-corp before it takes money, issues equity or gets paying users,** and file an 83(b). Federal QSBS now excludes 100% of gain after 5 years, up to $15M, and NJ matches from 2026-01-01. An LLC-first path restarts the clock. This is the most valuable finding in the run and it is time-sensitive.
- **Don't plan on VC because you're solo** (H10). If Alt. Ego needs a raise, a co-founder changes the odds more than any deck.

**Holdco**
- **Not yet.** Form a single-member holdco LLC (never a corporation; S-corp shareholders can't be one) only once there are 2+ profitable entities or IP to ring-fence. A Wyoming or Delaware holdco still registers in NJ: two states' fees, no tax gain.

**Student guardrails (T05)**
- Cap OPC hours at about 20 a week in term.
- Keep 90 days of cash.
- Name a backup operator who can run client delivery for two weeks; key-person risk is the exit discount and the closure risk.
- Get the cohort effect China's OPC parks provide from a standing founder peer group (Stillman, NJ EDA).

## Kill condition and check
**Kill condition (H5):** by the check date, Auctus has fewer than 4 concurrent paying retainers, or delivery takes more than ~25 h/week at 3 clients. Either one means the agent-delivered solo shape doesn't hold for Auctus, and the call becomes hire one contractor or narrow the offer.
**Kill check:** 2027-01-15

## How to feed it
New evidence goes in as `learning/inbox-<id>.jsonl` (schema in `score.py`), then run `python learning/merge.py`. It is Class C: no LLM, idempotent, and it holds kill-relevant contradictions in `held.jsonl`. The highest-value next rows are Auctus's own numbers: retainers, hours per client and margin. They are first-hand data on H5 that no web search can supply.
