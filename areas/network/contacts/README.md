---
type: crm-index
owner: extro
created: 2026-07-28
---

# Contacts — Kenneth's 1:1 network CRM

Private to Kenneth. Never surfaced by name in shared briefs or wiki pages
without his explicit ask.

One file per person: `<firstname-lastname>.md`.

## Two gates — check `entry:` before you check anything else

**`entry: sourced`** — Extro found them on a public surface. Kenneth has never met
them. All five fields, no exceptions:

1. Full name
2. Current firm
3. Current seat / title
4. Why-them — one specific concrete reason, not "works in S&T"
5. The public source URL that was actually retrieved

Missing any one → they do not enter. A stale title is a fabrication.
Never guess an email. Never invent a mutual connection.

**Sixth field, `s-and-t` only: `tier:`** — derived from field 3, never guessed.
See the seniority section below. A title that doesn't map cleanly to a tier means
the title isn't verified enough to enter.

**`entry: known`** — Kenneth already knows them and named them. Three fields:

1. Full name
2. `how_kenneth_knows` — one line
3. Why they matter

No source URL. The source is Kenneth (`source: kenneth`).

**Why the split exists.** The five-field gate is an anti-fabrication device for
*cold* sourcing, and on that path it's non-negotiable. Applied to someone Kenneth
eats lunch with it prevents nothing and blocks everything — which is exactly why
this CRM held 10 cold recruiting targets and not one person from his actual life.

**The known-contact rule:** record what Kenneth said and nothing more. Do not
enrich a known contact from the web. An invented detail about someone he actually
knows is worse than one about a stranger — he'll repeat it to their face.

## Lanes

**Career lanes** — cadence-governed, they appear in "overdue follow-ups":

| Bucket | Cadence ceiling | Game |
|---|---|---|
| `s-and-t` | every 4–8 weeks, never faster | **Build internal advocates for the Summer 2028 SA class.** Apps open ~early 2027. |
| `auctus` | 2–4 weeks | Earn the meeting. Solve something small first. |
| `alt-ego` | 6–12 weeks | Genuine peer network. Not pitches. |
| `college` | weekly to quarterly | Relational base for the next decade. |

### `s-and-t` seniority — the `tier:` field (REQUIRED on every `s-and-t` file)

**Changed 2026-09-15 on Kenneth's direction.** The lane was built around MDs and
Heads-of and drifted into a lane where **~48% of 121 contacts were MD/Head-of tier**.
That is the wrong shape for the actual objective.

The objective is **not** name-collection. It is: when Kenneth's Summer 2028 S&T
application lands in early 2027, **someone inside the firm speaks up for him
without being asked.** Advocacy is what's being built, and advocacy is produced at
different rates by different seats:

| `tier:` | Seat | Why they matter to Summer 2028 | Reply rate |
|---|---|---|---|
| `analyst` | Analyst, research associate, junior trader, 0–3 yrs out | **The highest-yield tier and the most under-built.** They sit closest to campus recruiting, often *are* the campus team, and forwarding a name to a staffer costs them nothing. They answer students. Many were in his seat 24 months ago. | High |
| `associate` | Associate, senior associate, 3–6 yrs out | Does first-round interviews. Remembers who they talked to. Cheap for them to advocate. | High |
| `vp` | VP, Director, Executive Director | **Where the vouch actually converts.** Senior enough to be heard in an SA class discussion, junior enough to still reply to a sophomore. | Medium |
| `md` | MD, desk head, Global Head, Partner, CIO | Marquee. Low reply rate and a poor trade to over-index on — but one MD who remembers him outranks ten analysts at decision time. Keep, don't lead with. | Low |
| `recruiter` | Campus recruiting, HR, diversity/early-careers programs | Controls the funnel directly. Distinct from the desk. | Medium |

**Target mix when sourcing `s-and-t` (steady-state, measured across the lane):**

```
analyst + associate   ~40%   <- the tier to grow; currently ~21%
vp                    ~30%   <- currently ~17%
md                    ~25%   <- currently ~48%; do not add more until the base fills
recruiter             ~5%
```

**Sourcing rules that follow from this:**

- **Alumni outrank seniority at every tier.** A Seton Hall analyst at a BB is worth
  more to this objective than a cold Global Head. Where an SHU/Stillman tie exists,
  source the junior person first.
- **Hoboken is a priority pocket (Kenneth, 2026-10-13).** Actively source `s-and-t` people
  whose professional profile places them in Hoboken, NJ. That covers both people who work
  there and the many young NYC desk staff who live there and commute. Why it pays: Hoboken
  is one NJ Transit ride from South Orange (Morris & Essex line), so a coffee is an easy
  in-person ask instead of a cold DM. It's also a real shared-geography hook in the opener,
  the `affinity` rung on the `/connect` ladder. Rules: use only the location the person
  publishes (a LinkedIn location, firm bio or event roster). LinkedIn often shows "New York
  City Metropolitan Area" instead, so treat an absent Hoboken tag as unknown, never as a no.
  Never look up or record a home address. Hoboken ties outrank cold names at the same tier
  but still rank below an SHU/Stillman alumni tie. Tag the file `geo: hoboken`.
- **Source down from a desk, not just across firms.** When an MD is already in the
  CRM for a given desk, the next contact at that house should be an analyst or VP on
  *that same desk* — that's how a name starts circulating internally.
- **The `md` tier is capped, not closed.** While `md` sits above ~25% of the lane, a
  new MD only enters if no `analyst`/`associate`/`vp` candidate on that desk was
  reachable. Record that reason in the file.
- **The one-door-per-house rule still applies** and still governs send order.
- Existing files are **not** re-tiered retroactively by guesswork — backfill `tier:`
  only from the title already verified in the file. Anything ambiguous stays absent
  rather than being invented.

**Standing lanes** — people already in Kenneth's life:

| Bucket | Cadence | Game |
|---|---|---|
| `faculty` | **semester-shaped** — start of term, before rec season, before registration. Never at finals. | They write the recommendation and control the opportunity. |
| `work` | **none.** Ambient. | Be the one they vouch for. WOW team, manager, Acquisition Network. |
| `personal` | **none.** Surfaced at 6+ months quiet, once. | Don't let a real relationship decay by neglect. |

> **`work` and `personal` never get a `next_touch` and never appear in overdue
> follow-ups.** Kenneth sees these people in real life. A board that tells him to
> "reach out to your teammate, it's been 12 days" turns his friendships into a
> queue and costs him trust in the whole system. Surface long-quiet standing
> contacts **once**, with no draft and no prescribed action. If he doesn't act,
> drop it.

## Lane boundary vs `pirate`

Several contacts here are Seton Hall alumni. The split is by **ask**, not by person:

- **extro (this CRM)** owns the 1:1 career relationship — Kenneth's own path,
  his questions, his coffee chats.
- **pirate** (`areas/network/alumni/`) owns the **institutional** ask — Hall
  Street Fund speaker invites, panels, pitch judging.

**Never fire both asks at the same person inside the same 4-week window.** A
student who asks for career advice and then immediately asks the same person to
speak reads as transactional. Files that carry this risk are flagged
`pirate_overlap: true`.

## No automation, ever

Kenneth sends every message himself, by hand. No scripts, no headless sessions,
no scraping. Extro produces draft text only.
