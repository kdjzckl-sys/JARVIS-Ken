
---

## 2026-09-21 — THE GATE HELD, A NEW DISCOVERY METHOD OPENED, AND THE QUEUE'S OWN ORDERING RULE IS NOW WHAT BLOCKS THE WARMEST NAME IN THE FILE

**Stop rule re-tested, both forms, before anything was written. `grep -c 'status: sent'` → 0. Column-form `awk`
tally → 54 `drafted` / 23 `sourced` / **0 `sent`**. Ninth consecutive week. The judge lane stays CLOSED, the Nov 4
panel lane stays SUSPENDED, nothing is re-dated, BB/AE/AU/AP keep Wed 2026-09-09 unsent.**

### CORRECTION TO THE INSTRUCTION THAT LAUNCHED THIS RUN — today is a MONDAY

The run brief stated *"Today is 2026-09-21 (a Sunday)"* and told this run to get weekdays right. **`2026-09-21` is a
MONDAY.** Verified by calendar call, not by eye, exactly as the 2026-09-19 rule requires. Every date written below was
computed the same way: **Tue 2026-09-22, Thu 2026-09-24, Tue 2026-09-29, Tue 2026-10-13, Tue 2026-10-20, Tue
2026-11-10.** The 09-19 lesson now has a second instance and it generalises: **a weekday assertion is wrong about as
often as it is checked, including when it arrives from upstream. Check it anyway.**

**Consequence worth stating: `BH` (Mushock) was scheduled for Thu 2026-09-17. That is four days ago. It has LAPSED
UNSENT.** It is **not re-dated** — the 2026-09-03 stop rule is not softened here either.

### NET-NEW VERIFIED: FOUR. The zero-verified streak ends at four runs, and it ends because the *method* changed

The three previous runs closed the SHU publication estate, the SEC-hosted ADV route, EDGAR, the magazine corpus and
the whole Advancement estate. **None of those were ever the right shape.** They are *school-side* surfaces, and a
school-side surface answers "who is an alumnus" but almost never "what is their seat today." The surface that answers
both is **the employer's own biography page** — and this run found the way to enumerate those at scale.

**THE METHOD, stated so it can be re-run: the firm bio-sitemap sweep.**

1. `https://www.<firm>.com/sitemap.xml` → the locale sitemap index → the `us-sitemap`.
2. Filter the `<loc>` list to biography paths; **dedupe by page slug.** PGIM publishes each person under four
   audience paths — institutional / intermediary / individual / borrower — so **1,881 URLs are 503 people.**
3. Fetch the *rendered* variant. **Only some paths render server-side.** `/us/en/institutional/about/biographies/…`
   and `/us/en/intermediary/about-us/biographies/…` return the bio; `/fixed-income/biography/…`, `/borrower/…` and
   the non-US locales return a JS shell reading `Router`, or a 37KB skeleton with no bio in it. **A skeleton is a
   fetch failure that looks like a negative result — check the byte count before believing a zero.** This cost three
   false negatives this run (Harnischfeger, Mak, Horbacz) before it was caught.
4. `grep -li 'seton hall'` the lot.

**Yield, measured not estimated:**

| Firm swept | Unique people fetched | Seton Hall hits | Notes |
|---|---|---|---|
| **PGIM** — institutional bios, excl. real estate + media | **350** | **8** (Harnischfeger, Casale, Godwin, Lithgow, Maxwell, Mak, Motta + **Cummings, already banked**) | Prudential Tower, **655 Broad St, Newark NJ** |
| **PGIM Real Estate** | **134** | **2** (Wainer, Cabala) | both below the seat band — see `unverified.md` |
| **Jennison Associates** (PGIM's fundamental-equity affiliate) | **81** | **0** | the negative control: the method discriminates |

**2.3% of one Newark asset manager's investment staff is Seton Hall. That is the densest verified alumni cluster
this CRM has ever found, and it is the closest one to campus.** The grep rule earned its keep a sixth consecutive
run inside the same command: **Rory Cummings, CFA '05 came back as a hit and has been banked since August.**

### THE FOUR THAT CLEARED THE GATE — and the four that did not, for one field each

The gate requires **degree + approximate class year**. Three of the four carry a **printed employment anchor**
("joined the Firm in YYYY") from which an approximate year derives in one step — the Saltaformaggio/Muscara handling
this file already uses. The fourth (Khalil) carries the **widest band in the file** and is flagged as such on its row.

**Four more — Godwin, Maxwell, Casale, Lithgow — have their Seton Hall degree PRINTED BY THEIR OWN EMPLOYER and fail
only on the year.** They are in `unverified.md`. **Two of them (Godwin, Maxwell) are better seats than anything this
run banked** — that is the honest cost of holding the gate, and a ruling is *proposed* there, not enacted here.

### THE DRAFTING FINDING, AND IT IS THE REAL ONE: the queue is ordered by when a draft was written, not by how likely it is to convert

Twelve weeks are staged, 2026-09-17 → 2026-12-09. **The three warmest names in the CRM sit in weeks 8, 10 and 12.**
The mechanism is the **one-first-touch-per-week collision rule**, which fills each week in the order drafts happen to
get written. Applied to a queue that has **never sent anything**, it locked the next open week out to **Mon 2026-12-14.**

**That rule exists to stop two live reply threads opening in one week. There are zero live reply threads. It is
throttling a pipe with no flow in it.**

> **RULING — the one-first-touch-per-week rule is SUSPENDED until a `sent` status exists in this file, and snaps back
> on automatically the moment one does.** Until then the queue is ordered by **conversion probability**. **Nothing
> already scheduled is re-dated.** Two asks are inserted *ahead* of it: **BT Tue 2026-09-22** (same week as BI Thu
> 09-24, deliberately) and **BU Tue 2026-09-29** (same week as BJ Thu 10-01, deliberately).

### WHAT WAS DRAFTED: BT, BT2, BU, BU2 — one conversion, one net-new, and that ratio was the cap this run set itself

The run brief was explicit: *do not make this the ninth week of adding drafts to a queue that never leaves the
outbox; favour converting the cheapest existing yes.* **Honoured, and here is the arithmetic: this run wrote ONE
net-new cold first touch against FOUR verified finds.** Three good Newark seats were found and deliberately left
undrafted, and their rows say so.

- **BT — Vina Reddy '17, BlackRock.** The **highest-probability yes in the entire CRM** and, until today, scheduled
  nowhere. She is on **Seton Hall's Alumni Board** *and* she sat on the **BlackRock alumni panel at the 16th Jim and
  Judy O'Brien Capital Markets Colloquium, Wed 28 Feb 2024** — she has already done an unpaid alumni panel, for this
  university, in this format. Her only existing ask is **Draft B, the oldest draft in the file**, written before the
  no-AUM, no-terminal-count and no-headcount rules existed. **BT supersedes B. Kenneth sends BT or B, never both.**
- **BU — Andrew Harnischfeger, CFA, PGIM Fixed Income, Newark.** The one net-new, justified on geography and nothing
  else: **Newark is nearer to South Orange than any other verified seat in this file** — nearer than Seix in Park
  Ridge (~35 min) and nearer than BlackRock in Princeton (~50 min). A yes here is the cheapest desk visit the fund
  will ever be offered.

**Both are 30-minute Zooms with two analysts. Neither is a judge ask. Neither is an event invitation. Neither asserts
a class year, an AUM figure, a terminal count or an analyst headcount.**

---

### DRAFT BT — Vina Reddy '17 · BlackRock · RE-ENGAGE, SUPERSEDES DRAFT B

- **Channel:** LinkedIn connection note. **290 / 300 characters**, counted with a real `len()`.
- **Send:** **Tue 2026-09-22** (tomorrow). First in the queue, ahead of everything.
- **Ask:** 30 minutes on Zoom with **two** Hall Street Fund analysts. No room, no date dependency, nothing to prepare.
- **Fallback if she declines the Zoom:** a **single panel seat** on a future BlackRock alumni panel — the format she
  has already done once. **Not offered in the note**, because the panel has no room and no date, and offering an
  unbooked event to a cold-ish alumna is exactly how the Nov 4 list reached thirteen names. It is held for the reply.
- **The out:** *"A one-line no is completely fine."*
- **Follow-up trigger:** no reply by **Tue 2026-10-13** → send **BT2**. No reply to BT2 by **Tue 2026-11-03** → `quiet`,
  next touch spring 2027. **Two touches, then stop.**
- **Freshness check before send (the 2026-09-16 rule):** her seat in this file — *Associate, COO team, U.S. Wealth
  Advisory, BlackRock* — comes off the Alumni Board page and a Feb-2024 colloquium page. **Both are old. Confirm the
  firm and the team in the week of send.** The note below deliberately names **no title**, so a title change does not
  break it. (Nzei handling.)

```
Vina - Kenneth Lionel, equity research analyst and portfolio manager at the Hall Street Fund, Seton Hall's student
investment fund. You sat on the BlackRock alumni panel at the 16th O'Brien Colloquium. 30 minutes on Zoom with two
of our analysts this fall? A one-line no is completely fine.
```

**DRAFT BT2 — follow-up. LinkedIn, 144 / 300. Send Tue 2026-10-13 only if BT is unanswered.**

```
Vina - one follow-up on the 30-minute Zoom for two Hall Street Fund analysts. If the timing is wrong, say so and I
will come back in the spring.
```

**Why this note is built the way it is.** It names the fund, the ask, the duration, the audience ("two of our
analysts" — not "our club", and not an inflated headcount), the season, and one specific, Seton-Hall-published
reason it is her. It asserts **no class year, no AUM, no terminal count and no title**. It does not say "as a fellow
Pirate." It is 290 characters because the O'Brien Colloquium line is the whole value of the note and everything else
was cut to fit it.

### DRAFT BU — Andrew Harnischfeger, CFA · PGIM Fixed Income, Newark · COLD FIRST TOUCH

- **Channel:** LinkedIn connection note. **286 / 300 characters**, counted with a real `len()`.
  **Not email — no address for him is published anywhere, and none is to be constructed** (see the guardrail below).
- **Send:** **Tue 2026-09-29.**
- **Ask:** 30 minutes on Zoom with **two** Hall Street Fund analysts.
- **Fallback, and it is the whole reason he outranked two better-matched seats:** **a half-day desk visit for two
  analysts at 655 Broad Street through Seton Hall's own Pathfinder's Job Shadowing Program** — university-administered,
  alumni already opt in, and Newark is a short hop from South Orange. **Deliberately NOT in the 300-character note** —
  it is the second message, offered the moment he engages. Asking a cold alumnus to host anyone in a first touch is
  the mistake this file made all summer.
- **The out:** *"No is fine."*
- **Follow-up trigger:** no reply by **Tue 2026-10-20** → send **BU2** (141/300). No reply by **Tue 2026-11-10** →
  `quiet`, next touch spring 2027.
- **Freshness check before send:** confirm firm and title on the PGIM page in the week of send.

```
Andrew - Kenneth Lionel, analyst and portfolio manager at the Hall Street Fund, Seton Hall's student investment
fund. You joined PGIM in 2007 and now trade agency MBS across client portfolios, in Newark. 30 minutes on Zoom with
two of our analysts on how you risk that book? No is fine.
```

**DRAFT BU2 — follow-up. LinkedIn, 141 / 300. Send Tue 2026-10-20 only if BU is unanswered.**

```
Andrew - one follow-up on the 30-minute Zoom for two Hall Street Fund analysts. If now is the wrong time, I will ask
once more in the spring.
```

**Why him and not Mak or Motta, said plainly so it can be argued with.** Motta is the better *match* — portfolio
management, trading and credit research in one chair. Mak is the more senior seat. **Harnischfeger won on two things
only: the fund is equity long-only and has never had a rates book explained to it by someone who runs one, and
"joined PGIM in 2007" is the cleanest printed anchor of the three, so the note can be specific without asserting a
class year.** Mak and Motta are first in line next run.

**What the note does NOT say.** It does not claim he is an alumnus of a particular year. It does not state an AUM
figure — the **$155,000 vs $630,000 conflict is unresolved for a ninth run** and neither number appears. It does not
state a terminal count (12 vs 14, contested). It does not state an analyst headcount (retired 2026-08-19); it says
"two of us," which is true and is the actual ask.

### A GUARDRAIL THIS RUN HAD TO WRITE DOWN, BECAUSE THE TEMPTATION WAS ON THE SCREEN

**PGIM Real Estate biography pages publish direct work email addresses in the `firstname.lastname@pgim.com` pattern.**
The PGIM Fixed Income pages do **not**. **The pattern is visible and it is NOT to be applied.** Reading a published
address is sourcing; extending a pattern to someone who did not publish one is **guessing an email** — a hard rule,
and it does not bend because the guess would probably be right. **No address for Mak, Harnischfeger, Motta or Khalil
appears anywhere in this file and none is to be constructed.** Both new drafts are LinkedIn notes for exactly this
reason.

### CHANNELS WORKED THIS RUN, AND WHAT EACH RETURNED

- **PGIM / PGIM Real Estate / Jennison bio-sitemap sweeps** — table above. **PGIM is now fully enumerated and CLOSED;**
  re-run only against a sitemap diff. **Jennison is CLOSED at 81/81 with zero.**
- **FINRA BrokerCheck individual API** (`api.brokercheck.finra.org/search/individual`) — **RULING: a corroborator,
  never a discovery vein.** It carries **no education field at all**, so it can never supply the Seton Hall tie, and
  buy-side PMs at an RIA are usually unregistered — Mak, Harnischfeger, Motta, Godwin, Maxwell, Lithgow and Horbacz
  all return nothing. It did two useful things: **confirmed Khalil's current firm** (CRD 7611336, `bc_scope` Active,
  STONEX FINANCIAL INC.) and Casale's (Prudential Investment Management Services LLC), and returned a **clean negative
  on Kolesaire and Pomponio**, so those two `unverified.md` rows cannot be unblocked this way.
- **NJBIZ** — 2025 Finance Power List A–J and K–Z, Leaders in Finance 2025 and 2026. Four pages, ~900KB. **"Seton
  Hall" appears exactly once across all four and it is Edward Bishof, Seton Hall's own CFO — an employee, not an
  alumnus.** NJBIZ honoree pages print name, title and firm and **no education field at all**. **CLOSED for the gate;**
  keep it as event intelligence only.
- **Simon Quick Advisors' firm-hosted Part 2B** re-fetched in full (392KB) — **Belfatto is the only Seton Hall mention
  in the document.** William Conger, who surfaced beside him, is Red Hook Management's CIO and has **no Seton Hall
  tie** — checked and rejected, not assumed. The firm-hosted 2B remains a per-firm confirmation tool.
- **CFA Society New York — Benjamin Graham Conference speaker bios.** `cfany.org` returns **HTTP 403 to this agent.**
  **NOT CLOSED — a Kenneth-browser job**, same category as the Stillman Exchange. A search surface asserts that a
  Seton Hall finance graduate and CFA charterholder, formerly a portfolio manager in **Bank of America Capital
  Management's Quantitative Strategies Group**, is on that page. **That assertion was refused, not used** (Baumgartner
  ruling) — and the profile is consistent with **Matthew W. Wright, CFA, already in this file**, so it may be no find
  at all. One browser fetch settles it.
- **A factual correction for the file: there is no CFA Society New Jersey.** New Jersey is an **interest group of CFA
  Society New York** (`https://cfany.org/new-jersey-group/`). A future run looking for an NJ CFA board roster is
  looking for something that does not exist.
- **SHU athletics as an alumni-in-finance channel** — returns **Mike Nzei and nothing else**, banked since August.
  **CLOSED.**
- **Lord Abbett, Neuberger Berman, Cohen & Steers, First Eagle** — sitemaps carry **no per-person biography URLs**;
  their people directories are client-rendered. **NOT closed, just not sitemap-addressable** — they need a different
  handle than the PGIM method.
- **State Street** — the published leadership bio URL for Anthony C. Bisegna (head of State Street Markets) **404s.**

### THE CONSTRAINT, STATED ONCE AND NOT PADDED AROUND

**Fifty-eight written drafts. Zero sent. Nine weeks.** Everything above — the method, the cluster, the ruling, the
re-ordering — changes the *order* of an outbox that has never opened. **The only thing that changes the number is
Kenneth sending BT on Tuesday.**

