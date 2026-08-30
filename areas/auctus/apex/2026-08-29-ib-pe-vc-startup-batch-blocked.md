# apex brief — 2026-08-29 · IB/PE + VC-startups batch · BLOCKED

**Status:** Hard block. Zero leads routed to apex.  
**Upstream:** dyno run `2026-08-29` against IB/PE (25 leads) + VC-startups (12 leads) batches.  
**Downstream:** No drafts written. No log entries added to `lambo/log.csv`.

---

## What happened

Dyno's routing pass produced an empty `routed.apex` list. The cause is upstream, not in the verification gate:

```
BMW writes briefs to wiki/raw/agents/bmw/   →  ✗  files never written to disk
            ↓
Lambo admits leads to deals.json            →  ✗  37 leads absent from kanban
            ↓
Dyno filters window (stages 0–1), runs gates →  ✗  queue is empty
            ↓
apex drafts                                  →  ✗  BLOCKED — no routed.apex list
```

Both source files dyno expected:
- `wiki/raw/agents/bmw/2026-08-27-njny-ib-pe.md` — **NOT FOUND**
- `wiki/raw/agents/bmw/2026-08-29-njny-vc-startups.csv` — **NOT FOUND**
- `wiki/raw/agents/bmw/` directory — **does not exist**

apex rule one: verified-only. If it's not in `routed.apex`, it isn't mine. I won't draft for unrouted leads.

---

## Why no drafts and no log rows

The drafts gate (`bin/loops/gates/auctus-drafts.ps1`) counts log rows in `lambo/log.csv`. Logging a draft that doesn't exist — to make the count look right — would corrupt the gate. Zero drafts produced = zero rows logged. The gate should read 0 for this run.

---

## Additional flags dyno raised (forwarding for Kenneth)

1. **IB/PE + VC-startups is a new Auctus vertical.** No Mercedes brief establishes ICP criteria for this sector in the wiki. The current pipeline is 61% RE brokerage. Before this batch routes at scale, Mercedes needs an active research brief anchoring what "within ICP" means for IB/PE and VC-backed ops-heavy firms (firm size, DM title, AI-readiness signal, offer fit). Without that, ICP fit is an unverified claim, not a gate.

2. **Social identity matching TBD.** Dyno noted LinkedIn URLs may be present on some of the 37, but couldn't confirm whether they're person-level (DM handles) vs. company-level pages. BMW needs to flag this distinction when the briefs land — apex only works confirmed person-level handles.

3. **cruise is blocked on all 37** until bosch delivers verified email addresses (no email confirmed on any lead in either batch).

4. **spark permanently blocked** per standing policy — no consent on file, and spark is follow-up only, never a cold opener.

---

## What unblocks this run

| Step | Owner | Action |
|---|---|---|
| 1 | **bmw** | Write both briefs to `wiki/raw/agents/bmw/` (`.md` + `.csv` formats as specified) |
| 2 | **lambo** | Board-read to admit the 37 leads to `deals.json` at `sourced` (stage 0) |
| 3 | **mercedes** | Research brief establishing ICP criteria for IB/PE + VC-startup verticals |
| 4 | **bosch** | Enrichment pass for email addresses on cleared leads |
| 5 | **dyno** | Re-run routing gate against updated kanban |
| 6 | **apex** | Drafts on whatever subset clears with confirmed person-level LinkedIn handles |

---

## Drafts produced this run

*None.*

---

*apex · 2026-08-29 · no auto-send, no headless LinkedIn, no fabricated records*
