---
area: career
owner: hunter
last_pass: 2026-10-05
last_verified: 2026-10-05
next_pass: 2026-10-06
board_status: live
roles_total: 138
queue_live: 5
queue_method: bin/career/queue_query.py --check PASS 2026-10-02; bin/career/undated.py --check PASS (19 roles).
sweep_status: 2026-10-04 15:55 sweep read first (fresh, dated today). 1 net-new = Stripe Data Analyst gh 8194291, ALREADY on board as watch (class-blocked). Drift - Goldman Avature 404 = logged-out portal status, program page still says closes 10-04 11:59pm ET, NOT demoted; Future Founders 403 = bot wall, 200 with browser UA, still watch. All 6 dated open roles re-verified first-party, unchanged. 2 leads filed unverified (BofA, Macquarie). 0 packets built.
---

# Career - opportunity board

Hunter owns openings. Extro owns people. `belfort` owns interview prep once something converts.

---

# 0. THE ONLY NUMBER THAT MATTERS: **0 SUBMITTED**

**31 packets in review (drafts.py 2026-10-04) - 0 approved - 0 submitted - 19 passes.**

**Goldman closed 2026-10-04 11:59pm ET — applied status UNKNOWN. Did you submit?** If yes, set `applied: 2026-10-04` in the role file. If no, it's expired. **Bain closes TONIGHT 2026-10-05 11:59pm PST (~10 min, account creation is the real cost). Deutsche Bank register by 2026-10-07 (~2 min). Blackstone 10-09, NEA 10-16.** Four live items. PGIM Credit (87, 10-19) enters as slot 5 once its reviewer pass runs.

> **Point72's case competition closed 2026-10-01 with `applied:` empty.** That is the eleventh
> unactioned expiry unless Kenneth registered a team. The board is not short of packets. It is short
> of submit clicks.

---

# 1. BOARD

| Status | Count | Change today |
|---|---|---|
| Live queue (dated, <=5) | **4** | Goldman expired (10-04 deadline passed, applied: unknown); PGIM Credit next in but needs reviewer pass before entering slot 5 |
| `open` | **35** | -1 Goldman → closed |
| Deferred, dated, above cap | **4** | PGIM Credit 10-19 (next in — reviewer pass required first), Evercore x2 11-15, Kleiner Perkins 2027-01-31 |
| `watch` | **48** | - |
| `killed` | **26** | - |
| `closed` | **22** | +1 Goldman (deadline 10-04 passed, applied: empty — see role file) |
| `unverified` | 4 | +2 (BofA Campus Insight Forum, Macquarie Insight Days - both unreadable first-party, score 0) |
| `applied` | 1 | (Jane Street Bridge, a notification signup) |

**134 role files. 1 net-new this pass (sweep lead, watch, not packet-eligible).**

## By lane, net of this pass (2026-10-04)
- **s-and-t (sophomore wave):** swept the bulge brackets the board had never touched. BofA's Campus Insight Forum (Fall 2026)
  exists on BofA's own domain, but the page will not render to an agent. A search snippet puts its deadline at 08-21, which
  would mean it is already closed. Macquarie's 2026 Insight Days NY requisition 404s. Both are `unverified` with score 0.
  Jefferies' Class of 2029 Global Markets Insight Day (the class-of-2028 edition closed 11-30-2025) has **no first-party
  posting found yet**. Watch for it in November. Wells Fargo / UBS: nothing surfaced.
- Every other lane: no change from 10-02 (below).
- **s-and-t:** Nothing new. The live S&T work is Goldman (10-04), Deutsche Bank (10-07), and the undated
  SIG/Garda/Lazard packets. PGIM Credit (87, 10-19) is the next seat into the queue. Citi, T. Rowe and
  Verition are still `drafted-stale` (they cite the Stillman Exchange, which the attached page no longer carries).
- **ai:** Point72/Cubist Micro-Intern (IAP) filed as **watch 46**: no class year, but CS/engineering-desirable,
  "(IAP)" reads as MIT's January term (inference, not stated), and a January in-office stint fights the
  spring term. **Kleiner Perkins Engineering Fellow (72) now has a packet**, gated on a Bay Area summer.
- **pe-vc / founder-edge:** NEA (82, 10-16) enters the live queue. Thrive (84) and Two Sigma (80) revisit 10-08.
- **sales / corp-dev:** no change. Bain is the only corp-dev-lane item live.

---

# 2. What this pass did

- Read `leads/latest.md` first. 1 net-new lead (Cubist micro-intern, filed watch). URL drift: Point72 case comp
  MOVED = posting removed after the 10-01 deadline, **closed**; Stripe Data Analyst MOVED = new listing URL,
  apply_url updated, still class-blocked; Future Founders 403 = bot wall, 200 with a browser UA, still watch.
- **Re-verified first-party, all unchanged:** Goldman (10-04, Avature), Bain (10-05), DB (10-07), Blackstone
  (10-09, Workday CXS), NEA (10-16), PGIM Credit (10-19, Workday CXS).
- **Packets:** Kleiner Perkins built (AI FOUNDER, ATS PASS 23.3%), fresh-context reviewer ran. No unsupported
  numbers; two overreaches fixed ("eight systems for my own companies", "defended" Merck). The same
  eight-systems overreach was in the **Blackstone** packet and is fixed there too.
- Bain cv REVIEW (MASTER vs FINANCE) **held on purpose**, reason logged in the file: a consulting registration
  whose free-text answer cites the Consult Your Community engagement MASTER carries.
- `cv_route.py check`: 0 MISSING, 14 REVIEW (all deliberate). `claims`: 3 stale, all already `drafted-stale`.
  `prose`: 0. `queue_query --check` PASS. `undated --check` PASS. `drafts.py`: 32 pending, 0 submitted.

---

# Next pass - in priority order

1. **Did Goldman get submitted?** It closes 10-04. Then Point72 / Amex / NY Fed `applied:` questions.
2. **PGIM Credit enters the queue** when Goldman clears.
3. **Kleiner Perkins:** Kenneth's Bay Area summer yes/no. No means kill.
4. **Thrive (84) and Two Sigma (80):** revisit 10-08.
5. Rebuild T. Rowe, Verition and Citi without the Stillman citation, but only once something in the queue
   gets submitted. Building inventory while nothing ships is the failure mode.
6. The undated `open` roles with no packet (`drafts.py` counts 6) stay unbuilt for the same reason.
