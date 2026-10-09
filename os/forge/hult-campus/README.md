---
id: hult-campus
name: Holdfast (confirmed by Kenneth 2026-10-07; working name was Roll Call)
owner_os: forge (incubating; no OS of its own yet)
created: 2026-10-07
status: concept, nothing built, nothing contacted
class: A (student wellbeing + enrollment data)
source_briefs:
  - JARVIS/wiki/raw/agents/bugatti/2026-10-07-hult-prize-altego-fit.md
  - JARVIS/wiki/raw/agents/bugatti/2026-10-07-hult-campus-retention-market.md
---

# Holdfast: Brotherhood repackaged as a first-year retention program (Hult Prize 2027 entry)

**Alt. Ego does not change.** This is a separate venture that licenses the Brotherhood
mechanics into higher ed. Alt. Ego keeps Astra, the chart, the archetypes, the
consumer positioning and its own cap table. Kenneth's words, 2026-10-07: "I want
Alt.ego to stay how it is but for Hult prize create a Brotherhood repackaged as a
peer program keeping first-year college students enrolled."

## One line

Small peer pods of first-year students who make weekly commitments, prove them to each
other, and get flagged to a human before they quietly drop out. Sold to the university
office that loses tuition when they do.

## Why this is the Hult-shaped version

The fit brief scored Alt. Ego 37.5/100. It lost on three things this design fixes:

| Hult gap (fit brief) | Alt. Ego as-is | Holdfast |
|---|---|---|
| Impact unit: winners report physical units or money, never a wellbeing score | "Know yourself" | Students retained, net tuition kept, plus a validated loneliness change |
| SDG 3 lane is clinical; judges want "deep understanding of the problem" | Birth-chart intake | No chart. Matching on schedule, residence hall, major; validated instruments only |
| Business pillar | Consumer subscription, pre-revenue | B2B2C: the university pays per enrolled first-year |
| Team rule 2-4, all enrolled | Solo founder | 2-4 enrolled co-founders (see Team) |

## Brotherhood to Holdfast, mechanic by mechanic

| Brotherhood (in alt-ego-app.html today) | Holdfast | Why the change |
|---|---|---|
| Inner Circle, invite-first | **Pod** of 4-6 first-years, matched by the program (hall, schedule, major), optional invite of one friend | Lonely students are exactly the ones with nobody to invite |
| Commitments, 9 states + proof tiers | **Weekly commitments** on retention behaviors: attend every class, one office hour, one study block, one campus event. Proof = podmate confirms | These are the behaviors the persistence literature ties to staying enrolled |
| Elders | **Peer leaders**: trained sophomores/juniors, one per 3-4 pods, paid or for credit | Universities already fund peer-leader roles; this is the human layer they buy |
| Weekly Council | **Sunday check-in**: 20 minutes, pod plus leader, what happened, what's next week | Same ritual, campus calendar |
| Standing (earned score) | **Pod standing only**, private to the pod and its leader | A public ranking of struggling individuals is harm, not belonging |
| The Roll (public standings) | **Dropped** for students. Leaders see a pod dashboard | Same reason |
| Carries | **Carries**: a podmate covers for you in a bad week and it's logged | The belonging mechanic; keep it |
| (none) | **Quiet flag**: if a student misses 2 check-ins or goes 7 days silent, their peer leader is prompted to reach out; opt-in escalation to an advisor | This is the retention mechanism a university pays for |

**Naming:** "Brotherhood" is male-coded. A program a university runs for all first-years
cannot be single-sex (Title IX exposure for the buyer), and the judges will read it as
exclusion. Holdfast is co-ed. A men's-cohort framing can be a *finding* (men now
persist at lower rates) but not the product.

**Build:** a fork of the Brotherhood module into its own deploy. No commits to the
Alt. Ego repo. Not started; scope after the team and the pilot site exist.

## Impact claim and how it is measured

Primary, measured (SDG 3.4): change in UCLA 3-item Loneliness, belonging and
SWEMWBS from week 0 to week 8, against a waitlist control.
Money, **modeled not measured**: belonging change → the published belonging-to-retention
link → students kept × $72.6K. A pilot of about 120 cannot detect a retention change
(+5 points from 81% needs about 850 per arm), so the pitch shows the model and says so.
Engagement: share of commitments proven, check-in attendance, D30 retention.

Full protocol: [PILOT.md](PILOT.md).

## Market

All figures from `2026-10-07-hult-campus-retention-market.md` (bugatti), with sources there.

**The problem is real and has a price.**
- 69.1% of the fall-2024 US cohort were back at the same school a year later; 77.1%
  were still enrolled anywhere (National Student Clearinghouse, released 2026-06-25).
- 32% of enrolled students considered stopping out in the past 6 months; 24% of those
  named belonging, tied with cost (Gallup-Lumina 2025).
- 52% of students report high loneliness (Healthy Minds 2024-25, n > 84,000).

**Seton Hall, the pilot site.** First-year retention is 81.45% (College Scorecard; a
student-paper figure of 85.2% conflicts and is unverified). The entering class is about
1,625, of whom 27.9% are first-gen and 32.5% Pell. That's about 301 first-year leavers a year
and about **$7.29M a year** of lost second-year net tuition (estimate: assumes the
national average 54.5% discount, since SHU's own rate wasn't found). That works out to about $393K per
retention point and $72.6K per student kept over three years.

**The evidence is thinner than the pitch wants.** The strongest large-scale result
is +2 points (Walton 2023, social-belonging intervention, 26,911 students), and it
held only for groups that usually drop out more, at schools that already supported belonging. The one
randomized peer-mentoring trial found showed **no** retention effect, and Nod,
the closest product, had a null trial. So the pitch doesn't promise a retention lift. It
claims that belonging moves, measures it properly, and models what that is worth.

**Competitors and price anchors.**

| Player | Model | Price signal |
|---|---|---|
| Mentor Collective | 1:1 mentoring, staff-run | $85K over about 3 years, one department |
| EAB Navigate | Advising/early-alert platform | about $220-250K a year |
| TimelyCare | Virtual mental health | about $125-240K a year |
| Nod (Grit Digital) | Belonging app | Null trial result |

**White space: real but narrow.** No one found sells small student-run peer pods
with peer-checked commitments. Enter at department scale (first-year experience,
EOF/first-gen programs, residence life) for $0-30K, positioned as **belonging plus
accountability**, not as retention software competing with EAB.

## Business model

The university pays per enrolled first-year per year, starting with a department-scale
contract ($0-30K) under the Mentor Collective / EAB anchors above. The pitch to the buyer is simple arithmetic: if the
program keeps N students who would have left, it pays for itself at
N x net tuition >= price x cohort. The pilot exists to produce N.

Year 1: one free pilot at Seton Hall, in exchange for an outcome-data agreement and a
letter from the sponsoring office. Year 2: paid at SHU, then two to three NJ/NY
privates with similar first-gen profiles.

## Team (the gating item)

Hult requires 2-4 members, all enrolled and 18+ by 2027-02-28. Kenneth plus:

1. **Outcome lead** (psychology / public health / nursing). Owns the pilot protocol
   and the impact number. Non-negotiable.
   **Plus a faculty sponsor (not a team member):** at SHU an undergraduate cannot be
   principal investigator on an IRB study, so the pilot needs a faculty PI. This is
   the hardest recruit after the co-founder; start with psychology or the College of Nursing.
2. **Community lead**, ideally a current first-year or sophomore. Recruits pods, runs
   peer-leader training, is credible to the users.
3. Optional: a CS student to own the fork.

Each needs a formal legal tie (equity or contract). Hult's 10% warrant comes on top.
Co-founder equity is hard to reverse, so the split goes to `/board`, not `/decide`.

## IP: keep Alt. Ego whole (board verdict, STAGED, awaiting ratification)

Per `decisions/2026-10-07-hult-venture-equity-and-brotherhood-ip.md`: **no license, no
assignment.** The December activity uses off-the-shelf group tools and no Alt. Ego code.
Any software is a **clean-room build**: a new repo, written from a mechanics spec by a
listed team member who isn't Kenneth and has never seen the Alt. Ego code. Separate
Neon project, credentials and deploys. First, Alt. Ego's `LICENSE` (currently the
Unlicense, a public-domain dedication) gets replaced before anyone new sees the repo.

Equity: Kenneth holds below 50%, personally. No number is promised before an entity
exists; only a non-binding founder memo. Vesting, an IP assignment and an 83(b) come
at formation. Hult requires at least 51% to be held by listed eligible members.

## Timeline

| By | What |
|---|---|
| 2026-10-31 | Confirm 2026-27 Hult terms; ask CIE whether the Feb 2027 SHU campus round runs; name co-founder candidates |
| 2026-11-30 | Co-founder(s) committed; equity and IP license through `/board`; sponsoring office and faculty PI at SHU identified; IRB submission started (spring pilot needs approval before January) |
| 2026-12-15 | **Kill check** (below) |
| 2026-12 | Fall micro-pilot, n~30, 4 weeks, on off-the-shelf tools: usability and engagement only, **no outcome surveys** (that would be human-subjects research before IRB approval) |
| 2027-01 to 02 | Register (campus round or Open Application); spring pilot launches with spring term |
| 2027-02 | Campus/qualifier pitch on micro-pilot engagement plus a running spring pilot |
| 2027-03 to 04 | Spring pilot week-8 readout: loneliness, wellbeing, engagement, re-enrollment intent |
| 2027-04 to 05 | Nationals |
| 2027-09 | Fall census gives actual re-enrollment for the spring cohort, landing just before Global Finals |

**Kill condition (board, 2026-10-07; supersedes the earlier draft line):** by the check date,
either no enrolled co-founder has signed the founder memo OR no IRB protocol has been
submitted with a named SHU faculty PI → drop Hult for the 2026-27 cycle. Pirates Pitch stays live for Alt. Ego.
**Kill check:** 2026-12-15
Tripwires: YC W27 not submitted by 2026-11-02 because of this venture → drop it;
2027-03-31 not past the qualifier with no sponsoring-office letter → dissolve before vesting.

## Open questions (Kenneth)

- ~~The name~~ Resolved: **Holdfast** (Kenneth, 2026-10-07).
- Co-founder candidates: anyone in psych / public health / nursing at SHU?
- Which SHU office would sponsor: Student Success, Dean of Students, first-year
  experience, or CIE as a bridge?
