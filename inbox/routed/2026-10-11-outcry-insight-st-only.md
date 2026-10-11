# Routed to OUTCRY: insight programs are S&T-track only

**From:** JARVIS, on Kenneth's instruction, 2026-10-11.

## What Kenneth said

> "for outcry, I only want S&T related tracks for insight programs no IB unless the S&T track is through that"

## The rule

This is a standing filter on the insight-program lane, not a one-off cleanup.

- **Keep:** insight, discovery and early-ID programs whose track is sales & trading or markets. Prop and market-making trading programs count as S&T.
- **Keep, scoped:** a bank-wide or combined program (IB + Markets) **only when a Markets/S&T track exists inside it.** Apply to that track, never the IB one. Packets, essays and the "why" answers are written for Markets.
- **Drop:** IB-only insight programs, where advisory/M&A is the only track.
- **Ambiguous:** buy-side programs that are investing rather than trading, e.g. PGIM Credit, PGIM Real Estate, Point72 Academy. Don't silently keep or drop them. Classify each one, say which way you went and why, and let Kenneth overrule.

## What the seat should do

1. **Write the rule durably** where hunter will obey it on every pass: `.claude/agents/hunter.md`, `bin/agents/prompts/hunter-daily.md`, and the scoring/lane logic that feeds `areas/career/apply-queue.md`. Do NOT make it a prompt line hunter can trade away against a high fit score.
2. **Re-classify the live board.** Each insight item is marked keep / keep-scoped (name the S&T track) / drop / ambiguous. Dropped items get a status change with the reason. Don't delete role files; leave the history.
3. **Fix the surfaces Kenneth reads:**
   - the apply queue;
   - his green sticky note. That file is `%LOCALAPPDATA%/JARVIS/sticky-todo/notes/20261010-130258-560.md`; quit StickyTodo before editing, ASCII only, then relaunch.
   - If the sticky note is outside OUTCRY's walls, route that part to its owner. Don't route around the wall.
4. **Record it** in `os/career/MEMORY.md` as a dated standing rule.
5. **Report back in under 10 lines:** kept / kept-scoped / dropped / ambiguous, and any deadline that moved off the list.

## What's known (JARVIS read, 2026-10-11; verify before acting)

The insight lines currently on the sticky note:

| Program | Deadline | First read |
|---|---|---|
| William Blair Fast Track to IB | 10/18 | **drop**: IB-only, ends in IB SA final rounds |
| Houlihan Lokey IB Insight Day | 10/18 (Workday pulls 10/19) | **drop**: IB-only |
| Moelis Leadership Development Program | 10/22 | **likely drop**: Moelis is advisory-only. Confirm there's no markets track |
| PGIM Credit Sophomore Externship | 10/20 | **ambiguous**: buy-side credit |
| PGIM Real Estate Sophomore Externship | rolling | **ambiguous**: leans drop |
| Citi Early ID, Markets track | 10/23, not posted | **keep-scoped**: Markets track |
| Morgan Stanley Early Insights (S&T track) | est 10/30 | **keep-scoped**: S&T track |
| SIG Discovery Program | ~11/16 | **keep**: prop trading |
| Five Rings LINK | no close | **keep**: prop trading |
| Point72 Academy Coffee Chats | no close | **ambiguous**: equity research / buy-side |

Other insight role files exist in `areas/career/roles/` (Centerview, Evercore, Barclays Discovery, RBC Capital Markets, Nomura Explore, Standard Chartered, Macquarie, Optiver, IMC, TD Securities Invest in Success, etc.). They need the same pass. Centerview is advisory-only. For bank-wide programs, check whether a Markets track exists.

## What's unknown

- Whether Kenneth wants the ambiguous buy-side programs at all. Ask him once, through the report.
- Whether the WB/HL packets that are already built should be archived or just marked dropped.

## Walls

This sends nothing external, submits nothing, and changes no permission.
