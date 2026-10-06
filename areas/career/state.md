---
area: career
owner: hunter
last_pass: 2026-10-05
last_verified: 2026-10-05
next_pass: 2026-10-06
board_status: live
roles_total: 153
queue_live: 5
queue_method: bin/career/queue_query.py --check PASS 2026-10-05 (manifest = top-5 query); bin/career/undated.py --check PASS (19 roles).
sweep_status: 2026-10-05 16:56 sweep read first. 1 net-new = Figma PhD Intern AI Applied Scientist (2027), killed (PhD-only). Drift - Future Founders 403 = bot wall (200 with browser UA), stays watch; Munich Re 404 re-verified, req gone, closed. cv REVIEW Bain (MASTER, held) and Centerview (IB, justified - no S&T desk) both resolved in-file. PGIM Credit Workday endDate moved 10-19 -> 10-21. 4 packets built + reviewed.
---

# Career - opportunity board

Hunter owns openings. Extro owns people. `belfort` owns interview prep once something converts.

---

# 0. THE ONLY NUMBER THAT MATTERS: **0 SUBMITTED**

**Bain closes TONIGHT (11:59pm PST = 02:59 ET 10-06), ~10 min. Deutsche Bank by 10-07 (~2 min). Blackstone and Piper Sandler
Equity S&T both 10-09. NEA 10-16.** Five live items, ~2 hours of submit work in total.

**Piper Sandler is the find of the week:** a real Summer 2027 equities desk internship open to "sophomores & higher". Packet
built and reviewed tonight. If one thing gets submitted this week, make it this one.

Goldman closed 10-04 with `applied:` empty. Point72 (10-01), Amex (09-30), NY Fed (09-28) also still read `applied:` empty.

---

# 1. BOARD

| Status | Count | Change today |
|---|---|---|
| Live queue (dated, <=5) | **5** | +Piper Sandler Equity S&T (83, 10-09) into slot 4 |
| `open` | **38** | +5 OUTCRY sweep finds (Piper Eq, HL, Moelis LDP, William Blair, Citi Early ID live); -2 demoted to watch (Piper FI 55, Scotiabank 68); -1 Munich Re closed |
| Deferred, dated, above cap | **8** | William Blair 10-18, HL 10-19, PGIM 10-21 (moved), Moelis 10-22, Citi 10-23 (no packet, blocked), Evercore x2 11-15, KP 2027-01-31 |
| `watch` | **57** | +2 demotions, + OUTCRY sweep watch items |
| `killed` | **28** | +1 Figma PhD (PhD-only) |
| `closed` | **25** | +1 Munich Re (req 404) |
| `unverified` | 4 | - |
| `applied` | 1 | (Jane Street Bridge, a notification signup) |

**153 role files. 1 net-new this pass (killed).** OUTCRY's sweep earlier today supplied the rest.

## By lane, net of this pass (2026-10-05)
- **s-and-t (the sophomore wave is the live window, and it is producing):** Piper Sandler Equity S&T (83, queue), Houlihan
  Lokey Insight Day (82), Moelis LDP (82), William Blair Fast Track (77), Citi Early ID (79, Markets req not yet posted).
  Four of these are IB-flavoured; only Piper and Citi Markets are on the compass line directly. That is honest: the
  sophomore programmes that exist are mostly banking, and they still feed the 2028 SA cycle.
- **ai:** nothing new. Figma's only new posting is PhD-only.
- **pe-vc / founder-edge:** NEA (82, 10-16) in the queue. Thrive (84) and Two Sigma (80) revisit 10-08.
- **sales / corp-dev:** no change. Bain is the only corp-dev item live, and it closes tonight.

---

# 2. What this pass did

- Read `leads/latest.md` first (16:56). Figma PhD killed; Munich Re closed on a re-verified 404; Future Founders 403 is a bot
  wall (200 with a browser UA), not demoted; Bain and Centerview cv REVIEWs justified in-file.
- **Re-verified first-party:** Bain (10-05, bain.com), DB (10-07, events feed), Blackstone (10-09, Workday body), Piper Eq
  (10-09, Workday CXS), William Blair (10-18, Greenhouse API), HL (10-19, Workday CXS), **PGIM Credit 10-19 -> 10-21
  (Workday endDate moved)**, Moelis (10-22, tal.net), Citi (10-23; Markets req still not posted). NEA not readable to a plain
  fetch today; 10-04 read stands.
- **Packets built, ATS-gated and fresh-context reviewed, revised once:** Piper Sandler (S&T.pdf), William Blair (IB.pdf),
  Houlihan Lokey (IB.pdf; the essay is deliberately his, per HL's no-AI request), Moelis (IB.pdf; reviewer blocked the first
  draft at ~318 words and three unsupported sentences, ships at 296).
- `cv_route.py check`: ok 40 / **0 MISSING** / 2 REVIEW (both deliberate). `claims`: 3 stale (Citi Markets SA, T. Rowe,
  Verition - all already `drafted-stale`, Stillman citation). `prose`: 0. `queue_query --check` PASS. `undated --check` PASS.

---

# Next pass - in priority order

1. **Did Bain get submitted tonight?** Then Goldman / Point72 / Amex / NY Fed `applied:` questions.
2. **Citi Early ID:** re-check Workday daily for the Markets-track req. Packet it the day it posts (closes 10-23).
3. **William Blair** takes Bain's queue slot; **HL** takes DB's after 10-07.
4. **Kleiner Perkins:** Bay Area summer yes/no. **Thrive (84) / Two Sigma (80):** revisit 10-08.
5. Rebuild T. Rowe, Verition and Citi Markets SA without the Stillman citation only once something in the queue is submitted.
