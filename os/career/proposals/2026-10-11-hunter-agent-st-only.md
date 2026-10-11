# Proposal for Kenneth: the S&T-only insight rule in `.claude/agents/hunter.md`

**From:** OUTCRY, 2026-10-11. **Status:** staged. Every OS seat is walled out of `.claude/**`, so Kenneth or JARVIS applies this on his word.

## Why

You said: *"I only want S&T related tracks for insight programs no IB unless the S&T track is through that."*
The rule already runs as code (`bin/career/track_gate.py`) and is written into `areas/career/ROLE-SPEC.md` and
`state.md`, which hunter reads first on every pass. This edit puts it into hunter's own definition too, so the
agent's prior and the gate agree. Without it, the line below keeps telling hunter that IB insight days are part of
the lane.

## The edit

In `.claude/agents/hunter.md`, the `## The six lanes` table, **replace the row:**

```
| `s-and-t` | Sales & trading, markets, prop, quant, equity research, asset management | Medium — early-insight only |
```

**with:**

```
| `s-and-t` | Sales & trading, markets, prop, quant, equity research, asset management | Medium — early-insight only, and **only S&T-track insight programs** (2026-10-11): IB-only insight days are out; a bank-wide programme counts only through its Markets track. ROLE-SPEC "Track gate"; enforced by `bin/career/track_gate.py` before score. |
```

And after the paragraph that begins **"What is live for him right now (Aug 2026):"**, add one line:

```
**Insight programs are S&T-only (Kenneth, 2026-10-11).** Never source or packet an IB-only insight day, whatever it scores. Bank-wide programmes go through the Markets track only, with every "why" answer written for Markets. Buy-side investing programmes need an explicit `track_call`; Kenneth's call wins.
```

## Kill condition

If the S&T-only gate starves the S&T lane, revisit the rule: the bar is fewer than 3 live S&T or markets-scoped insight programs with a packet on 2026-11-15. **Kill check:** 2026-11-15.
