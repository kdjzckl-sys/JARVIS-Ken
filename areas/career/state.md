---
area: career
owner: hunter
last_pass: 2026-09-28
last_verified: 2026-09-28
next_pass: 2026-09-29
board_status: live
roles_total: 118
queue_live: 5
queue_method: bin/career/queue_query.py (query, not hand-assembled) — --check PASS 2026-09-28, exit 0. bin/career/undated.py renders the undated qualifiers as a second surface; --check PASS.
sweep_status: 2026-09-28 — re-verification pass only, no new sourcing sweep run. All 5 dated queue items re-checked first-party plus the two revisit-due items (Bain, and NY Fed's two desks). No net-new postings pulled this pass.
---

# Career — opportunity board

Hunter owns openings. Extro owns people. `belfort` owns interview prep once something converts.

---

# 0. 🔻 THE ONLY NUMBER THAT MATTERS: **0 SUBMITTED**

**34 packets live · 34 pending review · 0 approved · 0 submitted · 14 passes.**

**Churchill expired unsubmitted overnight — the eighth unactioned expiry.** It was open with 12
hours left when the 09-22 pass ran; nobody clicked submit. Re-verified today with controls (direct
Workday endpoint 403s, a control search on TIAA's own board index for `"Portfolio Analytics"`
returns 11 real matches and this requisition is not among them, `careers.tiaa.org` mirror 404s) —
conclusive, not `les-00003` territory. `status: open` → `closed` in
`areas/career/roles/churchill-portfolio-analytics-intern-2027.md`; `applied` stays `""`.

**Bain & Company — Consulting Kickstart takes Churchill's slot** in the cap-5 queue, per
`queue_query.py`'s own ranked output (closes 2026-10-05, score 79).

> **NY Fed closes TONIGHT, 2026-09-28, 11:59 PM EST — re-verified this morning, both desks read
> `canApply: true`.** If it closes unsubmitted, that is the ninth unactioned expiry.

> **Nothing in the queue is blocked on hunter.** All five have a first-party verified deadline, a
> finished packet, a named resume whose ATS gate ran against *that* resume, and pre-written short
> answers. **All five are blocked on one click each.**

---

# 1. 📊 BOARD — ONE STATUS CHANGE TODAY

Only Churchill moved (`open` → `closed`). Everything else on the board is unchanged from the
09-22 pass; this was a re-verification pass on the live queue, not a sourcing sweep.

| Status | Count | Δ today |
|---|---|---|
| Live queue (dated, ≤5) | **5** | Churchill dropped, Bain entered |
| `open` | **35** | **−1** (Churchill → closed) |
| Deferred, dated, above cap | **4** | **−1** (Bain moved from deferred into the live queue) |
| `watch` | **43** | — |
| `killed` | **18** | — |
| `closed` | **18** | **+1** (Churchill) |
| `applied` | 1 | — (Jane Street Bridge, 2026-08-28 — a notification-list signup, not an application) |

**118 role files · queue 5/5 · `queue_query --check` PASS exit 0 · `undated --check` PASS.**

---

# 2. What this pass actually verified

- **Churchill** — expired unsubmitted, confirmed closed with four independent signals (see §0).
- **NY Fed, both desks** — re-fetched raw Workday JSON; a first read this morning misread both as
  closed, the re-fetch shows `"canApply":true"` / `"posted":true"` on both. Live, closes tonight.
- **Amex, Point72, Goldman** — re-verified, nothing moved.
- **Bain** — its `revisit: 2026-09-22` date came due; still open, closes 2026-10-05, promoted from
  the deferred-above-cap list into the live 5-slot queue in Churchill's place.

**Not run this pass:** a new sourcing sweep (no net-new roles pulled), the reviewer against the
Contrary packet, `ats_check.py` re-run on the 4 roles flagged in the 09-22 pass whose stored ATS
verdict names a PDF they no longer attach.

---

# 3. Gate status

`bin/loops/gates/career-pipeline.ps1 -MinRoles 5 -MinLivePackets 1 -MaxStaleDays 3` — was failing
on staleness only (`state.md` last touched 09-22, 6 days stale against the 3-day ceiling) despite
`apply-queue.md` and the Churchill role file already carrying today's re-verification. This file
write closes that gap. Re-run after this write to confirm PASS.

---

# Next pass — in priority order

1. **Did NY Fed get submitted?** It closes tonight, 2026-09-28, 11:59 PM EST. Set `applied:`
   either way. If it expired, that is the ninth unactioned expiry.
2. **Did Bain, Amex, Point72, or Goldman get submitted?** Set `applied:` on whichever moved.
3. **Run a real sourcing sweep** — this pass was re-verification only; the last net-new sweep was
   09-22.
4. **Re-run `ats_check.py`** on the 4 roles whose stored ATS verdict names a PDF they no longer
   attach (`blackstone-bxpe-summer-analyst-2027`, `deutsche-bank-early-careers-info-session`,
   `moelis-discovery-and-ldp`, `sig-discovery-program`).
5. **Run the reviewer on the Contrary packet** with the verbatim resume text layer, not a summary
   — attack the 970+/210+ figures and "live clients" first.
6. **Start Blackstone's written half** (closes 10-09) — Pymetrics + digital interview cannot be
   done on the last evening.
7. **Ask Kenneth about Anthropic** (Claude Builder Club, closed 09-15): did he submit? Carried,
   unanswered, sixth pass.
