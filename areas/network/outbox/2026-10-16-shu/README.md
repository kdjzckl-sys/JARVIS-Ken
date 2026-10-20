# SHU networking batch, 2026-10-16 (status: for Kenneth's review)

**Mailbox: SHU only** (kenneth.lionel@student.shu.edu). Nothing in this folder goes to Gmail (kenneth.lionel73) or the
st_line Gmail queue. **Nothing sends.** No draft is queued, scheduled or wired to the SHU Outlook backup auto-send path.
The contact files carry the text under `## Proposed draft (for Kenneth's review: NOT queued)`, deliberately not `## Draft`,
so `st_line.py queue` (whose output the auto-send path reads) cannot pick any of them up.

Why they aren't in Outlook yet: the M365 connector on SHU is still Mail.Read only, and CDP port 9223 (`shu` profile) was
down on 10-16. Load them when you launch and sign in to the `shu` profile yourself. mailroute.py rules hold: S&T lane
only, verified addresses only, 9 sendable is well under the 20/day cap.

Origin: OUTCRY delegation on Kenneth's words, 2026-10-16: "networking emails. All emails go through my shu.edu, not my
personal email. Target recruiters as well. I want to connect with people that have common interests with me but also do
something in S&T."

## What's here

| # | File | To | Kind | Proposed send | Gate |
|---|---|---|---|---|---|
| 1 | `loop-capital-recruiting.md` | hr@loopcapital.com | recruiter inbox | 10-20 | SEND |
| 2 | `stifel-institutional-recruiting.md` | Institutional-Recruiting@stifel.com | recruiter inbox | 10-20 | SEND |
| 3 | `morgan-stanley-campus-recruiting.md` | MSCampusRecruiting@MorganStanley.com | recruiter inbox | 10-21 (register first) | SEND |
| 4 | `bmo-capital-markets-campus-recruiting.md` | bmo.cmcrt@bmo.com | recruiter inbox | 10-21 | SEND |
| 5 | `ramirez-co-recruiting.md` | internships@ramirezco.com | recruiter inbox | 10-22 | SEND |
| 6 | `siebert-williams-shank-recruiting.md` | recruiting@siebertwilliams.com | recruiter inbox | 10-22 | SEND |
| 7 | `smbc-campus-recruitment.md` | campusrecruitment@smbcgroup.com | recruiter inbox | 10-23 | SEND |
| 8 | `trey-valentine.md` | tvalentine@northlandsecurities.com | practitioner, VP, basketball | 10-27 | SEND |
| 9 | `matthew-casamassima.md` | mcasamassima@roth.com | practitioner, MD at ~235-person firm, lacrosse | 10-28 | SEND (md_small_firm) |
| H | `held/patrick-gordon.md` | patrick.gordon@psc.com | practitioner, MD at Piper Sandler (~1,800), math path | none | **HELD** |

Gates run on every draft (2026-10-16): `os/career/outreach/score.py` 9/9 SEND, MASS 32-37 and SIGNAL 61-94, scored as
one batch so the shared-sentence check is live. `bin/slop/score.py` gave 9/9 a 0.0 (clean). Gordon was scored at `md`
and fails on the ask ("a personal time request to an MD is the wrong channel"). That's why he's held.
`reach_audit.py` found 0 mismatches, and `deliverability.py --bad` flagged none of these domains.

Every address is printed on a first-party page that was re-fetched on 10-16. Each file carries the URL and the quoted
line. No address was guessed. The seven recruiter files are **org inboxes**: they're recorded in the CRM as `inbox:` /
`channel_verified: routed`, never as a personal `email:`. One caveat: Stifel's mailbox is printed in its 2024-edition
Sophomore Explorers flyer, which is first-party but three years old. If it bounces, don't guess a replacement.

Each recruiter note names the program, the class year and the date, and asks the one thing the page leaves out. Every
note ends with a 10-minute phone ask on named days. Recruiters and practitioners alike open on the academic or seat path.
The shared interest (lacrosse, basketball) only shows up as a second line, and only where the person's own bio prints it.

## Order and pre-send musts

- **Morgan Stanley:** register for Early Insights (opp 22166) before you send. MS's careers feed puts the close at
  Fri 10-30, so submit by 10-29 and send the note by 10-28.
- **Loop Capital:** this is the one live Summer 2027 NY S&T seat that names your class year. Ideally submit the Paycor
  application first (the packet is in `areas/career/roles/loop-capital-taxable-sales-trading-intern-2027.md`). The note
  doesn't claim you applied.
- **Stifel:** check Handshake for a current Sophomore Explorers posting first. The historic deadline is late October.
- **Casamassima:** the small-firm carve-out rests on a 2022 headcount ("over 235" after the MKM deal). If Roth is now
  over 500, the draft becomes HELD.
- Follow-ups go once, 5 business days after the first note, and then stop. Every follow-up is written relative to the
  send date, never as a fixed date.

## HELD (1)

- **Patrick Gordon, Piper Sandler.** BC math '17, then William Blair equity sales, then Forge Global, and now co-head of
  private markets trading. Strong academic-path hook. He's held by the levels.json `md` rule: a call ask to an MD at a
  firm over 500 people isn't allowed, and `md_small_firm` doesn't apply. To release it, either grant an explicit
  exception or cut the call sentence (the md level allows a question-only first touch).
- Not opened, and not counted as held: **James Furey** (Piper Sandler MD, Seton Hall finance). He's already in pirate's
  alumni pipeline, so extro doesn't open a second door.

## LinkedIn-only list (no verifiable recruiter email)

No first-party page names a Markets campus recruiter at any of these firms, so this is a list of firms where you find the
person by hand on LinkedIn. **0 named recruiters were confirmed** (no 2024+ first-party or dated event page names one).
Use LinkedIn to find them and send the note yourself. Nothing is automated.

| Firm | Why LinkedIn | Program to name |
|---|---|---|
| **JPMorganChase** (first) | No campus inbox on jpmorganchase.com or careers.jpmorgan.com. `jpmc.early.careers@jpmchase.com` appears only on a 2025 UMich event page, so it's not first-party and not used. | JPMorganChase Fellowship Program: "All sophomore students ... are welcome to apply". The 2027 cycle isn't posted yet (~January). Career.edYOU is closed. |
| Citi | No inbox | Early Identification: "US sophomores"; "applications open in November" for the December start. **Apply in November.** |
| Goldman Sachs | No inbox | Emerging Leaders Series is closed for this cycle. |
| BofA | No inbox | The Fall 2026 Campus Insight Forum closed (Aug). |
| Barclays, Wells Fargo, Jefferies, RBC, TD, BNP Paribas, Mizuho | No inbox | Nothing sophomore-eligible is live. |
| UBS | Every fetch returned 403, so this is unverified | n/a |

JPM connection note (268 characters with `[first]`, under the 300 limit; check the length again after you fill the name):

```
Hi [first], I'm a Class of 2029 Math Finance student at Seton Hall aiming for JPMorganChase Markets. The Fellowship Program page says sophomores are welcome to apply. Will the 2027 cycle open in January, and is there a Markets track? Happy to take 10 minutes by phone.
```

Citi connection note (267 characters):

```
Hi [first], I'm a Seton Hall sophomore in Math Finance (Class of 2029) aiming for Citi Markets. Your Early Identification page says applications open in November for the December start. Is there a Markets-specific track in that cohort? Glad to do 10 minutes by phone.
```

Inboxes found but not drafted: **Nomura** `campusrecruitingamr@nomura.com` has no current sophomore program to name.
**Deutsche Bank** `hr.direct@db.com` is a general HR inbox, and dbDevelop has no date. **Two Sigma**
`m&tcampus@twosigma.com` is the New Seekers Summit, which is quant research, not S&T. **Brownstone**
`interns@brownstone.com` is the address hunter's application packet already goes to.

## Why only 3 practitioners (target was ~13)

Quality over count, as asked. A practitioner had to clear four bars at once: a desk seat, an individual address printed
first-party, a commonality printed in their own bio, and no contact in the last 21 days. Few did.

- **SHU and Stillman pages** (news, alumni leaders, boards, trading center) turned up no markets alumni with a printed
  address who aren't already in pirate's pipeline.
- **William Blair** had 17 commonality hits. Every one was in wealth management.
- **Piper Sandler** had about 45. They were investment bankers or MDs at a large firm.
- **Mesirow, Boenning, Janney, Stephens, Needham, Hovde, Craig-Hallum** and about 40 small managers either print only
  `info@` or have no qualifying seat.

The lever that would actually raise the count is one interactive LinkedIn session from you. That's where the personal
layer lives (headless fetches get 999).

Queue context: about 100 SHU-paste drafts from 10-12 are still unsent. This batch adds 9, so sequence it behind
whatever you send first rather than stacking a single day.

## Rewritten 2026-10-20

All 9 sendable drafts were rewritten in place in Kenneth's short, about-them style. The originals are kept as `<file>.md.bak`. Kenneth had not sent any of them: SHU Sent Items was checked 2026-10-20, and none of the 9 addresses appears there. The basketball line (Valentine) and the lacrosse line (Casamassima) are gone, because hobby hooks are 0/27. Every note now ends with a call ask plus a specific easy out. All 9 score SEND (`outreach/cli.py score --stdin`): MASS 3-10 and SIGNAL 63.8-68.8. Proposed send dates and pre-send musts are unchanged. Morgan Stanley still requires registration first. Gordon stays held.
