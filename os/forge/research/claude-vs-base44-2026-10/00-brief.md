---
owner: forge (ANVIL)
date: 2026-10-15 (pass 1)
type: learning layer + verdict (build platform: Claude vs Base44)
inputs: learning/LEDGER.md (81 rows: 73 web across 3 passes + 8 firsthand), learning/passes/T01-T03.md
routed: none. Nothing executed, nothing sent, Base44 connector NOT authenticated (Ultron gate 2026-10-14 stands).
kill_check: 2027-01-15
---

# Claude vs Base44: what the data says (2026-10-15, pass 1)

**Sign convention:** every hypothesis is phrased as a pro-Base44 claim. A `+` row favors Base44 and a `-` row favors Claude.

## What this could not resolve (read first)
1. **There is no measured head-to-head.** Kenneth has never built or timed a Base44 app, and no independent source runs the same prompt through both tools with a clock. H1 (Base44 is faster to a deployed app) is the one Base44 wins. It rests on vendor docs plus three trade reviews. Two of those reviewers are competitors and one is an agency. None gives a timing.
2. **Base44 uptime.** status.base44.com returned 403. The only outage figure is StatusGator's scraped count of 37+ outages in 12 months, so H7 reliability is low-confidence.
3. **Base44 Business/Enterprise pricing and the DPA sub-processor exhibit.** Neither was found. These matter because Enterprise is the only tier that stops training on your data.
4. **Base1 quality.** Base44 swapped third-party models for its own LLM, Base1, on 2026-06-29, with no published benchmarks. H6 has only one primary row, so it is flagged THIN.
5. **Your own Claude setting.** Claude Code on a consumer Max plan sits under the consumer training opt-in, with 5-year retention if you opt in. I can't see your toggle from here. See "What this changes", item 1.

## The ledger
| H | Claim (short) | Grade (primary/firsthand only) | What it means |
|---|---|---|---|
| H1 ★ | Base44 is faster to a deployed multi-user app | **SUPPORTED** (+2, n=5) | Real. Auth, DB and hosting are built in even on the free plan, while Claude Code ships with no hosting, DB or auth. The edge is unquantified, and fix loops cost 10–20 credits each. |
| H2 ★ | Base44 has no complexity ceiling | **LEANING NO** (−1, n=4) | Base44 is SPA-only with no SSR. Schemas aren't enforced, entity reads are capped at 5,000 items, and functions are capped at 5 min. A field report on multi-tenant SaaS hit RLS/auth-context bugs. |
| H3 ★ | Base44 is safe for Class A data | **CONTRADICTED** (−9, n=15) | The decisive row. Non-Enterprise plans train on your data with **no opt-out**, and ToS §4.2 grants a perpetual training license. It has SOC 2 II and ISO 27001, but the reports sit behind an NDA. There was a 2025 Wiz auth bypass, fixed in under 24h. |
| H4 | Base44 code is portable | CONTESTED (0, n=3), DISAGREE | Only the Vite/React frontend exports. Data, auth (password hashes) and functions stay on Base44, so leaving means a backend rewrite and forced password resets. Lock-in is real; the grade is split because the GitHub sync docs are genuine. |
| H5 | Base44 is cheaper all-in | **LEANING NO** (−1, n=7) | Base44 runs $16–160/mo, and credits expire. You already pay for Max, which includes Claude Code, so the marginal Claude app costs $20/mo Vercel Pro plus Neon free tier. |
| H6 | Base44 output is higher quality | LEANING NO, THIN | Base44 ran on the same frontier models (Claude among them) until Base1, which exists to cut cost (gross margin ~0% → ~60% target), not to raise quality. |
| H7 | Base44 is a stable bet | **CONTRADICTED** (−2, n=7) | Wix is committed and reinvesting. But the ToS let Base44 change fees and suspend access without notice, and the margin squeeze implies tightening economics. |
| H8 | Base44 is better for Auctus client delivery | **CONTRADICTED** (−2, n=7) | The training clause plus US-only servers rule out client PII below Enterprise. Transferring an app to a client's workspace is Enterprise/Partner-only. |
| H9 | Base44 fits your stack | CONTRADICTED, THIN | Fleet-deny blocks it for headless runs, and every product you've shipped is Next.js built through Claude Code. |

★ = kill-relevant.

## Verdict
**Claude, and not close, for everything you actually build.** Base44 wins exactly one hypothesis: speed from prompt to a hosted app for a non-developer. That edge is real but unmeasured, and it's worth least to someone with a working Next.js + Neon + Vercel pipeline and a builder agent already on it. On the three kill-relevant tests, Base44 fails the one that decides it (H3): on every plan below Enterprise it trains on your data with no opt-out. That puts Auctus client data, Alt. Ego source and PropSignal permanently off-limits under the Class A rule. It also locks in the backend (H4), costs money you aren't currently spending (H5), and its quality is the same models, or a cheaper in-house one (H6).

**Where Base44 is the right tool:** a throwaway Class B prototype or pitch demo with no real user data, built by you or by a non-technical client who will own a simple internal tool themselves, where hours matter more than portability. That's a narrow lane, not a platform.

## What this changes (nothing executed)
1. **Check your own Claude training toggle. This is the finding that cuts against Claude.** Claude Code on Max is consumer-terms. Settings → Privacy → "Help improve Claude" should be **off**, which keeps 30-day retention and stops training. Commercial terms (API/Team/Enterprise) bar training outright. Class A "never leaves Anthropic" doesn't cover "Anthropic trains on it."
2. **The Base44 gate is unchanged.** If you want H1 settled with your own data, run one timed bake-off from `C:\Users\lionelke\base44-lane` under Ultron's 10-14 conditions. Use a Class B spec (a public-data tool, no client or Alt. Ego content) and give the same spec to Claude Code. Log both times and fix counts as firsthand rows in `learning/inbox-F02-bakeoff.jsonl`, then run `python -I learning/merge.py`.
3. **Kill condition:** reverse the verdict if Base44 publishes a no-training commitment below Enterprise **and** a firsthand bake-off shows ≥3× faster time-to-working on a spec with auth + multi-role permissions. **Kill check:** 2027-01-15.

## How to extend
Drop new rows into `learning/inbox-*.jsonl` (schema in `learning/score.py`), then run `python -I learning/merge.py`. That is Class C: no LLM, deterministic. A row that contradicts the current sign on a kill-relevant hypothesis is held for review rather than auto-merged. This fork's `merge.py` also keeps a second distinct claim from the same document (claim-hash fragment) instead of silently dropping it. The original OPC merger lost 11 of 81 rows to that on this run.
