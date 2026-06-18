---
agent: extro
mode: weekly
date: 2026-05-25
network: mixed
people_count: 0
top_priority: Seed the CRM — export LinkedIn connections, triage 8-12 into the four networks
---

# Weekly Network Review — 2026-05-25

## State of the world (what I actually read)

- `areas/network/state.md` — 95 bytes. Says `## Current state` → "TBD — Kenneth fills this in." Empty `## Open threads` and `## Recent context`. No data.
- `areas/network/contacts/` — directory exists, **zero files**. No tracked contacts.
- `areas/network/parked.md` — 263 bytes, untouched template. "Last parked: —", all sections empty.
- `compass.md` — still the blank skeleton. "The bet" is `[ ]`. No quarter, no refresh date. So I can't yet anchor network priority to a stated compass bet — I'm inferring from CLAUDE.md (S&T career target, Auctus cashflow, Alt. Ego the big bet).

There is nothing to review. So this week's brief is not a review — it's a **seeding operation**. The CRM does not exist until you run the workflow in §3. Everything below is the real machinery to do that.

**Top priority this week:** export your LinkedIn connections and triage 8-12 of them into the four networks. ~20 minutes. Nothing else in networking matters until the buckets have real names in them.

---

## 1. The four networks — named down to actual targets

This is the map you're triaging *against*. When you open your connections CSV, every row gets sorted into one of these four (or "other / drop"). The named targets below are who you're *looking for* in your existing connections, and who you build toward if they're not there yet.

### S&T / asset-mgmt recruiting
Career target per CLAUDE.md: S&T at a bank or in asset management. You're a freshman — the game is "be on the radar when they hire," not "get hired now."

NY/NJ-reachable desks worth building toward:
- **Bulge bracket S&T:** Goldman Sachs, Morgan Stanley, JPMorgan, BofA, Citi. All run NY trading floors. All have **freshman/sophomore early-insight + diversity programs** — Goldman's "Freshman/Sophomore" and "Possibilities Summit," Morgan Stanley's "Freshman Enrichment Program" and "Sophomore" track, JPMorgan's "Winning Women" / "Launching Leaders" / Sophomore Edge, BofA's "Freshman Discovery," Citi's "HSI / sophomore" programs.
- **Market-makers & quant-adjacent (sales-trading-adjacent seats):** Citadel Securities, Jane Street, Jump Trading, Five Rings, Optiver, IMC, SIG. These run their own first-year/diversity events (Citadel's "Discover," Jane Street's "FOCUS / INSIGHT," SIG's freshman/sophomore days).
- **Asset managers:** BlackRock (Future Forward / sophomore programs), and the trading desks at PIMCO, AllianceBernstein, Bridgewater-adjacent shops.

**Application windows — the part most freshmen miss:** these are *early*. Fall apps for next-summer programs typically **open ~Aug–Sept and many close Sept–Oct 2026**. Some diversity programs run even earlier. So your S&T networking from now through August is positioning for an application cycle that opens in ~12 weeks. Don't wait for syllabus week.

**Who to actually track inside these (not just "the firm"):**
- Campus recruiters / university relations for each target firm (they own the program pipelines).
- Alumni 1–3 years into S&T seats — the highest-value, lowest-friction contacts. Same-school, recent, remember being a freshman, can give you the real read on a desk and forward your name.
- MDs / VPs who did a panel or info session at your school — warm because there's a shared room, cold enough to need a sharp reason.

### Auctus prospects + referrers
Tie to Auctus's actual verticals (CLAUDE.md / agent brief): **real estate, IB, construction, energy, healthcare.** bmw builds the cold lists; Extro handles humans once they're real.

Contact types to look for / build:
- **Ops leads at mid-market firms** in those five verticals — VP Ops, COO, Director of Operations at a 50–500-person RE developer, regional construction GC, independent energy shop, multi-site healthcare practice. These are the people who feel the AI-infra pain and can sign.
- **Prior warm intros** — anyone who's already nodded at Auctus.
- **The "not now" pile** — anyone who said "not right now, circle back." These are your highest-conversion future touches. They get a file with a real `next_touch` date.

### Alt. Ego advisors + peers
Consumer-AI / gamified self-development. Beta target summer–fall 2026. Pre-seed prep — these become your future angels/advisors. Build genuine peer relationships, never pitch.

Communities where these people actually cluster:
- **On Deck** (ODF / founder fellowships), **South Park Commons**, **a16z Speedrun** (consumer-AI accelerator), **Cerebral Valley** (SF AI scene + events/newsletter).
- **Indie Hackers**, **r/SideProject**, **r/gamedev**, **r/artificial** for indie devs in adjacent persona/gamification spaces.
- Gamification / behavioral-design people (Octalysis-adjacent), consumer-app founders shipping AI companions/personas.

You won't have many of these in your LinkedIn export yet — that's expected. For Alt. Ego, seeding means listing the *2–3 communities to plug into*, not contacts you already have.

### College + IB/M&A network
The relational base — decade-long, lowest friction.
- **Acquisition Network deal team** — your IB internship, M&A deal sourcing. Your deal lead, sourcing peers, anyone you've run a sector screen with. These are warm *now*.
- **Close Math Finance classmates** — same major, same world, future bankers/traders/founders.
- **Club leaders / upperclassmen** in finance/investing clubs.
- **Professors** worth keeping warm — especially anyone in the math-finance / quant track who'll write a rec or knows a desk.

---

## 2. Cadence numbers per network

Hard rules. "Overdue" = days past `next_touch` in the frontmatter.

| Network | Min gap between touches | Default `next_touch` after a touch | Overdue threshold |
|---|---|---|---|
| S&T / recruiting (MDs, recruiters) | 4 weeks floor — never faster | +6 weeks | 14 days past `next_touch` |
| S&T alumni (1–3 yrs in) | 3 weeks | +5 weeks | 14 days |
| Auctus prospects / referrers | 2 weeks | +3 weeks | 10 days |
| Alt. Ego peers/advisors | 4–8 weeks (organic) | +8 weeks | 21 days |
| College / IB closest | 1 week min gap | +2–4 weeks | 21 days |
| College / IB rest | — | quarterly | 30 days |

The recruiting floor is the one that protects you: message an MD twice in three weeks and you read as desperate. Monthly minimum, no exceptions.

---

## 3. The seeding workflow — exact procedure

### Step 1 — Export your connections (5 min)
LinkedIn → **Settings & Privacy → Data Privacy → Get a copy of your data → select "Connections" → Request archive.** Connections-only exports usually land in ~10 minutes (the full archive can take 24h — don't request the full one). You get a **CSV** with columns: `First Name, Last Name, URL, Email Address, Company, Position, Connected On`.

This is the one LinkedIn data move that's fully TOS-clean — it's *your* data, exported by LinkedIn, no scraping. We do not automate anything past this.

### Step 2 — Triage (10 min)
Open the CSV. For each row, sort on `Company` + `Position`:
- Bank / market-maker / asset-mgmt title → **s-and-t**
- Ops title at an RE/IB/construction/energy/healthcare firm → **auctus**
- Consumer-AI / founder / indie dev → **alt-ego**
- Classmate / Acquisition Network / professor → **college**
- Everything else → ignore for now

You're not filing all of them. **Pick 8–12 total this week — 2–3 per network** — the highest-value real humans. Quality over coverage.

### Step 3 — Write contact files (5 min)
For each of the 8–12, Extro writes `areas/network/contacts/<firstname-lastname>.md`. Schema:

```yaml
---
name: <Full Name>
network: s-and-t | auctus | alt-ego | college | other
company: <Company>
role: <Title>
how_met: cold | referral | event | mutual | school
last_contact: YYYY-MM-DD        # date of last real touch, or connection date
next_touch: YYYY-MM-DD          # computed from §2 cadence
future_trade: <what you give / what they give — one line>
status: cold | warm | active | dormant | dropped
priority: high | medium | low
---

# <Name>

## Why this person matters
## Touchpoints
- YYYY-MM-DD — <what happened>
## Notes
```

**Filled example — THIS IS A TEMPLATE, NOT A REAL PERSON (placeholder, do not treat as a tracked contact):**

```yaml
---
name: TEMPLATE — Sample Alum
network: s-and-t
company: Morgan Stanley
role: Analyst, Equity Sales & Trading
how_met: school
last_contact: 2026-05-25
next_touch: 2026-06-29        # +5 weeks, alumni cadence
future_trade: he gives a real read on the FEP/sophomore pipeline + a name; I give a sharp, low-effort founder who's easy to vouch for
status: warm
priority: high
---

# TEMPLATE — Sample Alum

## Why this person matters
Recent S&T alum, same school. The exact person who can forward my name into a freshman/sophomore program and tell me which desk culture actually fits.

## Touchpoints
- 2026-05-25 — seeded from LinkedIn export, no message sent yet

## Notes
Placeholder only. Replace entirely when a real alum is filed.
```

### Step 4 — Update state.md
Replace the "TBD" stub with live counts per network and the soonest `next_touch` date. From then on, `/weekly` reads real data instead of stubs.

---

## 4. Next week's review (once seeded)

Once §3 is done, the standing four-section review activates:
- **This week's outbound** — 3–5 people past or near `next_touch`, one draft included.
- **Overdue follow-ups** — anyone past `next_touch` by the §2 thresholds.
- **Gone quiet** — replied once, then stopped.
- **Drop candidates** — inactive >6 months, no future trade.

Right now all four are empty by definition. They fill the moment the CSV gets triaged.

---

## Action this week (the whole point)
1. Export LinkedIn connections CSV (Settings → Data Privacy → Get a copy → Connections). ~5 min.
2. Triage to 8-12 high-value humans, 2-3 per network. ~10 min.
3. Hand them to Extro → contact files written, `next_touch` dates computed. ~5 min.
4. For Alt. Ego specifically: pick 2-3 of {On Deck, South Park Commons, a16z Speedrun, Cerebral Valley, Indie Hackers} to plug into — that network gets *built*, not exported.
5. Note: S&T fall application windows open ~Aug-Sept. Your seeding now is positioning for a cycle ~12 weeks out. Don't drift on it.

Total: ~20 minutes to go from zero-state to a living CRM.
