# WOW Brand — Podcast Guest-Acquisition Engine

**What this is.** The automated outbound engine Kenneth built as a D2D/outbound intern at
**WOW Brand** — a company that runs an in-house podcast featuring small-business owners and
entrepreneurs. The team's whole job is guest acquisition: find owners, reach out, book them
onto the show. Their current motion is manual cold email + cold call + Instagram DM, prospected
by hashtag + locale. This engine automates the find → personalize → book pipeline so the team
can run 10x the volume and spend their time improving the podcast itself.

**The "sale" is a guest invite, not a service pitch.** The offer to the prospect is a FREE
feature on the podcast that promotes THEIR business (exposure, authority, a clip library).
Personalization is built around *why this specific owner would be a great guest*, then a phone
call books them. Nothing auto-sends — every email + call script is drafted for a human to fire.

---

## Pipeline (mirrors the Auctus outbound stack, retargeted to podcast guests)

```
  SOURCE            PERSONALIZE           BOOK
  (bmw swarm)  ->   (cruise + spark)  ->  (Kenneth / team)
  ----------        ---------------       -----------------
  Find NJ/NY SMB    Per-lead invite       Phone follow-up
  owners by         email built on the    off the call
  vertical +        real hook + a phone   script; log the
  IG hashtag.       follow-up script.     outcome.
  Verify owner,     status: packaged.     Book the guest.
  phone, email,
  hook. status:
  sourced.
```

| Stage | Owner agent | Output |
|-------|-------------|--------|
| Source | **bmw** (×3, split by vertical) | verified owner + phone + email + IG + hook → `leads-*.csv` |
| Merge | engine | consolidated `leads.csv`, deduped by phone, slugged |
| Personalize | **cruise** (email) + **spark** (phone follow-up) | `outreach/<slug>.md` per lead, `status: packaged` |
| Book | Kenneth / WOW team | manual — call, book, log outcome |

## Files

- `icp.md` — the podcast-guest ideal-customer profile (who makes a great guest).
- `leads.csv` — master lead store. Schema:
  `rank,business,owner,title,phone,email,ig_handle,ig_followers,city,vertical,hook,confidence,status,outreach_slug,source`
  `status` = `sourced` (found + verified) | `packaged` (invite email + call script drafted).
- `leads-<vertical>.csv` — raw per-cluster pulls from each bmw run (automotive / retail / services).
- `outreach/<slug>.md` — one file per packaged lead: personalized invite email + phone follow-up script.
- `enterprise-offer.md` — the sellable proposal Kenneth pitches to WOW Brand leadership.
- `state.md` — run log, one line per run.

## Verticals (NJ/NY metro, all)

- **automotive** — car washes, auto repair, detailing, tire, body shops, mechanics, quick-lube
- **retail** — clothing boutiques, specialty retail, restaurants/cafés/bakeries, salons/barbershops, gyms/fitness
- **services** — HVAC, plumbing, electrical, landscaping, cleaning, contractors, movers, pest control, roofing

## The cockpit (work the queue)

```
powershell -NoProfile -ExecutionPolicy Bypass -File bin\wow-cockpit.ps1
```

Opens `http://localhost:3037` — a local, zero-dependency dark cockpit (`bin/wow-cockpit.js`
serves `bin/wow-cockpit.html`) that reads the live `leads.csv` + `outreach/` files:

- Filter/search the queue by vertical, work-status, confidence.
- Click a lead → its hook, tap-to-call phone (`tel:`), copy-email/IG buttons, the drafted
  invite (email or IG DM) and the phone-booking script — each with a **Copy** button.
- Set work-status **New → Contacted → Booked → Dead** and log a call note. Every change is
  appended to `worklog.csv` (durable — a nightly rebuild replays it, so call progress is
  never wiped) and mirrored into `leads.csv`.

Draft-only: the cockpit opens `tel:`/`mailto:`/Instagram and copies text — it never sends.
The gate's `status` (sourced/packaged) is separate from cockpit `work` state; working a lead
never un-packages it.

## The loop

`goals/wow-podcast-outbound.md` is the goal file the nightly goal-runner drives. Gate:
`bin/loops/gates/wow-podcast-outbound.ps1` — green when ≥ Target leads are fully **packaged**
(verified owner + phone + email + hook + a drafted `outreach/` file), deduped by phone.

## Hard rules

- No fabricated contacts, ever. Verification gate applies (bmw's standard gate).
- Draft-only. Nothing auto-sends. No headless Instagram automation (account-ban risk) —
  IG discovery seeds the list; a human sends any DM.
- Booking + closing is Kenneth's / the team's — the engine fills the top of the funnel and
  drafts every touch.
