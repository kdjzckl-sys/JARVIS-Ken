# apex brief — NJ title & settlement batch (2026-09-02)

**Source batch:** `bmw:2026-09-01-nj-title-settlement-targets`  
**Dyno routing record:** `areas/auctus/dyno/2026-09-02-route-the-25-bmw-verified-nj-title-and-settlemen/brief.md`  
**Run date:** 2026-09-02  

---

## Result: 0 drafts produced

Dyno cleared **zero leads for apex** from this 25-lead batch.

| Channel | Count |
|---|---|
| cruise (email) | 2 — North Star Title, Mega Title |
| **apex (social)** | **0** |
| paddock (referral) | 0 — no intro paths confirmed |
| spark (SMS) | 0 — no consent on file |
| Blocked (no cold channel) | 23 |

No draft files written. No `lambo/log.csv` entries appended. Nothing to send.

---

## Why apex is blocked — the gate

Apex requires a social handle at `confidence: "verified"` in bosch's sidecar (`areas/auctus/enrich/channels.json`). A LinkedIn URL sitting in `deals.json` from bmw's sweep does **not** satisfy this gate — it tells me a profile *probably* exists, not that the identity has been confirmed as the right decision-maker on a real, active handle.

10 leads carry LinkedIn `/in/` URLs in deals.json that were not second-sourced for identity. All 10 are **apex-blocked until bosch runs on them.**

---

## What bosch needs to confirm (priority order)

Ranked by fit × signal from the bmw brief. These are the 10 to clear first — every confirmed handle flips the lead to apex-eligible immediately.

| Priority | Lead | DM | Handle in deals.json | Why it matters |
|---|---|---|---|---|
| 1 | **CB Title Group LLC** | Cliff Bernstein | unknown — look up `/in/cliff-bernstein-*` | Only third-party-audited ALTA Best Practices cert in the sweep (HAW LLP). Pillar 3 is already a running process. Fit 5 / Signal 4 |
| 2 | **Heritage Abstract Company** | (confirm name) | unknown | ~17 staff, 1976 vintage, hired SVP Sales 2021 + VP BizDev 2024. Volume growing faster than back office. Fit 5 / Signal 4 |
| 3 | **Criterion Title Agency LLC** | Dawn A. Lagowski | unknown | NJLTA President 2022-23. Best referral node in the entire cohort — a confirmed handle turns this into a warm touch. Fit 5 / Signal 4 |
| 4 | **Simplicity Title LLC** | (confirm name) | unknown | ~23 staff, 3 offices, COO + VP BizDev seated. Owner-can't-see-every-file shape. Fit 5 / Signal 3 |
| 5 | **Rally Point Title Agency** | Emily Robinson | unknown | Qualia processor req live at $50-70k, second NJ req 08-18. Live capacity pressure. Fit 4 / Signal 5 |
| 6 | **Guardian Title Services LLC** | (confirm name) | unknown | 14-16 staff, ALTA current. Fit 4 / Signal 3 |
| 7 | **Capital Title Agency Inc** | (confirm name) | unknown | ~33 staff, approaching the IT-function boundary — qualify first. Fit 4 / Signal 2 |
| 8 | **Olde School Title Services LLC** | (confirm name) | unknown | FL nonresident licence 2022, Westcor-appointed. Fit 3 / Signal 3 |
| 9 | **O'Brien Title Agency** | (confirm name) | unknown | No signal; ships on fit. Fit 3 / Signal 2 |
| 10 | **University Title Insurance Agency Inc** | (confirm name) | unknown | Name-only, no signal. Fit 3 / Signal 1 |

**Not in this list:** The remaining 13 blocked leads are phone-only — bosch can attempt email/social enrichment on them too, but the LinkedIn lane is the fastest unlock.

---

## One lead worth a note before bosch runs

**Criterion / Dawn Lagowski** — bmw flagged `dawn@newdawntitle.com` as published and real, but it's on the **sister entity's domain** (New Dawn Title Agency, same principal, same address). Not routed to cruise because unconfirmed at Criterion. If bosch finds and confirms a Criterion-domain email *or* her LinkedIn handle, this becomes the highest-priority first touch in the batch — NJLTA president-level contact who already knows why compliance infrastructure matters. Worth flagging for bosch explicitly.

---

## Unlock path

1. **Dispatch bosch** on the 10 LinkedIn leads above (pass the deal IDs). Bosch writes confirmed handles to `areas/auctus/enrich/channels.json` at `confidence: "verified"`.
2. **Re-run dyno** on the confirmed subset. Dyno fans the cleared leads to apex.
3. **Apex drafts** the connection request + first-touch DM for each cleared lead and logs to `lambo/log.csv`.

Until step 1 completes, apex has nothing to send. This is the correct state — not a gap.

---

## What apex will draft when leads clear

For each bosch-cleared lead, the first touch will be:

- **Connection request** (300 chars max): no pitch, a reason-to-connect grounded in a specific signal from the bmw research (production system, ALTA join year, hiring shape, compliance move). Industry peer framing.
- **First-touch DM** (after accept): one specific operational observation + a single question. No deck, no feature list. Keel framing: read-only attention layer over the order file, WISP-consistent addendum, $750 diagnostic.

Platform: LinkedIn primary for all 10. None of the 10 have a confirmed X or Instagram identity. If bosch surfaces a non-LinkedIn handle that identity-matches, that channel opens separately.

Kenneth sends manually. No automation, no scheduling, no headless action.

---

*apex | batch complete — 0 drafts, 0 log entries | bosch gate pending*
