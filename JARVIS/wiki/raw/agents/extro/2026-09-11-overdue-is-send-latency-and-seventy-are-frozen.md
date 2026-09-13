---
agent: extro
mode: campaign
date: 2026-09-11
network: mixed
people_count: 9
top_priority: Kimberly Unger â€” one email unfreezes four people
revisions:
  - { iter: 1, prior_score: 17, new_score: 18, ts: 2026-09-11T16:47:39, source: autoresearch_loop }
---
# "Overdue" is send latency, not decay â€” and 70 people are frozen where no counter can see them

[CRM mode]

Every number below was re-derived from the 205 files on disk at write time. None was
carried forward from the prior brief.

---
agent: extro
mode: campaign
date: 2026-09-11
network: mixed
people_count: 9
top_priority: Kimberly Unger â€” one email unfreezes four people
revisions:
  - { iter: 1, prior_score: 17, new_score: 18, ts: 2026-09-11T16:47:39, source: autoresearch_loop }
---
## 2. Sourcing â€” 7 entered, 4 rejected

All five gate fields verified against pages actually retrieved on 2026-09-11.

| # | Name | Lane | Seat (verbatim) | Channel | Next |
|---|---|---|---|---|---|
| 1 | **Katie Mullen** | s-and-t | *"executive directorâ€¦ portfolio management team within the Asset Management Derivatives Group"* â€” **J.P. Morgan Asset Management** | none published | 09-29 review |
| 2 | **Paul Duffy** | s-and-t | *"joined JonesTrading's outsourced trading desk in New York as a trader and senior vice president"* | none published | 10-08 review |
| 3 | **Mayank Saxena** | s-and-t | *"Vice President - Hybrid Derivatives Trader (QIS) at Societe Generale"* | none published | 10-06 review |
| 4 | **Amrita G. Tiwari, CFA** | s-and-t | *"Investment Analytics at New York Life Investments"* â€” **a function, not a rank** | none published | 10-13 review |
| 5 | **Andy Matuschak** | alt-ego | *"I'm an applied researcher, focused on creating user interfaces that expand what people can think and do"* | **`andy@andymatuschak.org`** | **draft 09-22** |
| 6 | **Michael Radin** | college | *"Professor Michael Radin â€“ Faculty director"*, Red Hawk SMIF, Montclair State | **`radinmi@montclair.edu`** | **draft 09-21** |
| 7 | **Neil Ascione** | auctus | *"Neil Ascione, President of RC Andersen"* | none published | 10-15 review |

**Source-tier honesty.** Only **Mullen** is verified on an **employer's own domain** â€” that
is the tier `les-00001` and the SQA/`petter-kolm` staleness failure both point at as
trustworthy alone. Duffy rests on two independent TheTRADE articles five days apart; Saxena
and Tiwari on two agreeing third-party pages each (Tiwari's *employment* is confirmed by
NY Life's own newsroom, but that page prints **no title at all**); Ascione on Apple
Podcasts + Bisnow, because `stobuildinggroup.com` returns **403** â€” a bot-block, not proof
of absence.

**The two highest-value hooks:**

- **Matuschak** wrote *"Exorcising us of the Primer"*, arguing the personalised-AI-tutor dream fails on authoritarian manipulation, social isolation, and **misplaced faith in gamification**. That is a specific published attack on Alt. Ego's exact architecture â€” an AI mentor plus three gamified worlds. Kenneth built the thing the essay says cannot work. **Hard guard written into the file: Alt. Ego has never had a user, so no claim about usage, retention or outcomes may appear in any message. The draft states this outright.**
- **Ascione** went on a podcast as a sitting construction **President** and named the officeâ†”field scheduling-and-visibility gap â€” the exact Auctus bottleneck, in NJ, spoken by the buyer. **The trap:** he has already been pitched scheduling software. A message positioning Auctus as a better Outbuild is dead on arrival; the opening is the layer *after* the schedule updates.

### Rejected â€” and three were rejected by rules this CRM already held

| Name | Why |
|---|---|
| **Charles Vaccaro** (Partner, Greenbaum Rowe, Red Bank NJ) | **One door per house** â€” `steven-mlenak` holds Greenbaum. All five fields passed and his channel is *better* than the incumbent's (`cvaccaro@greenbaumlaw.com` + 732.476.3338, both published). **Recorded on `steven-mlenak.md` as the stronger successor** if that thread is ever dropped. |
| **Judy Sailer** (Primepoint) | **`christopher-stout.md` already rejected her on 2026-08-06** â€” "Primepoint L&D, not a mid-market decision-maker." |
| **Chrys Bader** (Rosebud) | Already in the CRM, with co-founder `sean-dadashi` alongside him. |
| **Anthony Santostefano** (MD, Siebert Williams Shank) | Dropped at the gate: MD band, seat only as of **June 2025**, and SWS publishes **no live team page** (404) to re-confirm it. |

> **The most useful sourcing signal of the day:** the sweep independently re-derived **two
> people the CRM had already seen and already decided about** (Sailer, Wakiyama). **The NJ
> AI-panel vein is mined out.** Next `auctus` sourcing should move to NY-side construction
> and logistics ops. Separately, **`rseelaus.com`** (Summit NJ, women-owned BD, three
> fixed-income desks) is a JavaScript shell returning 1,548 bytes with zero names â€” the
> highest-yield single site left untapped, and it needs a rendered-browser pass.

### A rule with an undefined term

`amrita-tiwari` (New York Life Investments) and `michael-perilli` (**MacKay Shields**, a
NYLIM boutique, staged 09-18) share an ultimate parent but not a brand or a building.
**The one-door rule never defines whether "house" means legal entity, brand, or ultimate
parent, and this is the first file where the three answers diverge.** Resolved by **25 days
of date spacing rather than a block**, with the reasoning written into her file so a later
pass can overturn it deliberately rather than by accident. A third New York Life name would
be blocked.

---
agent: extro
mode: campaign
date: 2026-09-11
network: mixed
people_count: 9
top_priority: Kimberly Unger â€” one email unfreezes four people
revisions:
  - { iter: 1, prior_score: 17, new_score: 18, ts: 2026-09-11T16:47:39, source: autoresearch_loop }
---
## 4. The standing rule this pass sets

> **Every block written from now on carries a falsifiable condition AND a review date, and
> `next_touch` is SET to that date.**
>
> **A block should make someone un-sendable, not un-seeable.**

All five blocks written today comply â€” Mullen **09-29**, Saxena **10-06**, Duffy **10-08**,
Tiwari **10-13**, Ascione **10-15**. Each names what evidence would clear it and what
happens if that evidence doesn't arrive.

The 70 invisible files exist for exactly one reason: open-ended blocks were allowed to
leave `next_touch` empty. Every "until this thread resolves" in this CRM is a freeze with
no expiry attached to a thread that was never opened.

---

## 5. What did not get done, and the oldest unaddressed item

- **`entry: known` is still 0 after 47 passes.** All 204 files are `entry: sourced`. `les-00002` first raised this on **2026-08-24**. Kenneth's professors, classmates, WOW sales colleagues and teammates are entirely absent from a CRM that defines seven lanes and populates five.
- **`work` and `personal` have never held a single file.** Not a backlog item â€” a scope that has never once been exercised. The three-field known-contact gate exists precisely so these people can enter without a source URL, and it has onboarded nobody.
- **Nothing was sent, queued, scheduled or automated.** `sends_ever` remains **0**. 33 messages are overdue, unblocked, and sendable today.
- `auctus`, `alt-ego`, `faculty`, `college`, `work`, `personal` still carry no channel fields except the three files this pass wrote them onto.

