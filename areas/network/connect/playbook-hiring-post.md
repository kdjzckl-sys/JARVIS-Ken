---
owner: extro (for OUTCRY, career OS)
lane: s-and-t
status: staged; the 2-week test has not started
written: 2026-10-12
brief: inbox/routed/2026-10-12-ig-saves-outcry.md, item 3
source_claim: "@davidatpgp (Instagram). A creator's claim, not evidence: comment on a 'we're hiring' post, then DM the poster; one student, 2 interviews in 2 days."
sends: by Kenneth, by hand. Nothing here sends, schedules or touches LinkedIn.
---

# The hiring-post opening

When someone on a Markets or AM team posts "my team is hiring", Kenneth leaves a comment that adds something, then sends one short DM about the seat. This file covers who counts, how to find the posts in under 10 minutes a day, the comment rule, the DM, how each touch gets recorded so the ledger can learn from it, and a 2-week test with a kill condition.

**Rule zero:** Kenneth finds, comments and sends by hand. The post search runs in his logged-in browser and nowhere else (CLAUDE.md §6). No agent searches, scrolls, scrapes, comments or DMs on LinkedIn.

---

## 1. Where this sits on the ladder

**Verdict: a hiring post makes a rung 5/6 touch better timed. It does not lift the poster to a warmer rung. Record it as a hook that sorts people within their rung.**

The case that it should count as more:

- **Permission.** The poster asked the public for candidates. A message about the seat answers their post; it doesn't intrude on them.
- **Asking inside the seat.** They have named the seat themselves, so a question about it is on their agenda today.
- **Giving before asking.** A comment that adds a fact or a sharp question gives the poster something in LinkedIn's own currency: engagement on a post they want seen.
- **Mechanics.** If they accept the connection request, they are rung 2 (`connected`) by the README's own definition.

Why that falls short:

1. **Rungs are evidence about the relationship, and a hiring post is not.** A rung records something true between Kenneth and this person: an exchange (0), someone known in common (1), a connection (2), an institution in their record (3), or a shared thing in their record (4). A hiring post shows the poster's intent toward *everyone* and adds nothing to either person's record.
2. **Every student who sees the post gets the same opening.** The comment section is the crowd, out in the open. The post gives a reason to write now, but no anchor that is true only of Kenneth. Its value is timing, not exclusivity.
3. **The give is what makes it rung 5, and the post doesn't supply it.** Without a `profile.json` give that fits the seat (the FOMC engine, the HSF pitch, the Merck thesis), the poster is rung 6, and a clever comment doesn't change that.
4. **The tape is too thin to argue a move.** The closest prior is LinkedIn threads Kenneth opened with people he wasn't connected to: **5/9 replied (56%, 95% CI 27–81%)**, from `connect.py learn` run 2026-10-12. That is n=9, self-selected, of unknown composition, and below the n ≥ 20 the README requires before any rung can be compared.
5. **"Ask inside the seat" is about what the seat can do, not what the poster wants this week** (`levels.json`). An analyst who posts a hiring note still can't refer a stranger. A founder-trader at a 40-person shop who posts his own intern role really does own the decision, but the small-firm premise (`os/career/small-firm-2027/README.md`) already covers that through the level, not the rung.

**What would change this verdict:** the README's rule and nothing else. If hiring-post-hooked sends on rungs 5–6 produce a reply-rate *lower* bound above the *upper* bound of a warmer rung, with n ≥ 20 on both sides, the ladder moves. This file doesn't move it.

### How it's recorded

The goal is that `mark_sent.py`, `paths.jsonl` and `outcomes.jsonl` can tell, after the fact, whether the hook converted.

Each DM'd poster gets a contact file. Four frontmatter fields carry the hook:

```yaml
hook: hiring-post
hook_url: https://www.linkedin.com/posts/...   # the post, pasted by Kenneth
hook_date: 2026-10-14                          # the post's date as LinkedIn shows it
template: hiring-post-t1                       # existing field
```

- **`template:` works today with no code change.** `mark_sent.py register_outcome()` already copies `template` into `areas/network/learning/outcomes.jsonl`, and `connect.freeze()` writes the rung into `paths.jsonl` in the same command. Joining on `id` gives rung × template. That is enough for the 2-week test.
- **`hook:` needs three lines in `os/career/connect/bridges.py detect()`** before `paths.jsonl` will carry it. *Proposed, not applied (see §8):*

  ```python
  if (fm.get("hook") or "").strip() == "hiring-post" and _fresh(fm.get("hook_date"), days=7):
      hooks.append({"id": "hiring_post", "evidence": fm.get("hook_url") or "hook: hiring-post"})
  ```

  Hooks never touch `ev[...]`, so the rung can't change. The existing within-rung weight (`1.15 if d["hooks"]`, `bridges.py` scan) then sorts these people up *inside* rung 5/6, which is exactly the behaviour wanted. The 7-day freshness gate matters: a two-week-old hiring post is not a reason to move anyone up.
- **Freeze at the first message, never later.** Run `mark_sent.py <slug>` on the day the DM or connection note goes out, while `status:` is still `cold`. If Kenneth waits until after they accept, the freeze records rung 2 and the hook's effect is lost inside the `connected` rung.
- **A reply to the comment is not a DM reply.** Log it in the test log (`comment_reply`), add a touchpoint, and leave `status:` alone. Only a reply to the DM moves `status` to `warm` (rung 0). Otherwise public comment replies would inflate rung 0 and contaminate the freeze.

---

## 2. Scope: who counts

S&T, markets and asset management only. The targets are JPM Markets and JPM AM (Summer 2028 SA, sophomore programs) and a Summer 2027 trading internship at a firm with 500 or fewer employees (`os/career/small-firm-2027/firms.md`). The 10-11 S&T-only insight precedent applies: no IB-only roles.

| In scope | Skip, and log the reason |
|---|---|
| **Seat in or next to the desk:** trader, salesperson, structurer, strategist, desk head, PM, research analyst on a Markets or AM team | **Company-page posts**, and HR or talent-acquisition reposts of a careers link with no team context |
| **Campus recruiter whose post names** Markets, S&T, or an AM or sophomore program | **Agency recruiters and headhunters.** They place experienced hires; their pipeline has no sophomore seat |
| **Role:** internship, summer analyst, sophomore or early-insight program, or an analyst seat, in the 2027 or 2028 cycle | **IB, coverage, ops or tech roles.** The insight filter applies |
| **Experienced hire on a target desk:** comment only. DM only if they reply to the comment | **Posts older than 7 days.** The poster has stopped reading comments |
| **Firm:** JPM (CIB Markets, AM), any bank's Markets division, an asset manager, or a shop in the small-firm universe | **"Apply via the link only" or "no DMs".** Respect it: comment only, no DM |
| | **The poster is already in the CRM with an unsent draft.** That draft wins. Append the post to their file as evidence, and add no second message |
| | **A second door at a house already open** (one door per house). Mark them `blocked_by` the existing file. **Exception, Kenneth's call:** if the existing door is unsent and the poster is the actual hiring manager, he may swap. The poster becomes the door, the old file gets `blocked_by`, and both files record the swap |

**MD or desk head at a bulge bracket:** comment only by default. If he DMs, it is a reply-level question with no call ask. If there is an HSF invitation angle, it goes to `pirate`, not here.

---

## 3. Finding posts by hand in 10 minutes a day

**What I couldn't do from here, and why the search is Kenneth's.** On 2026-10-12 I ran three `site:linkedin.com/posts` queries ("trading intern" 2027; "my team is hiring" trading desk; "we're hiring" "summer 2027" options). **None returned a LinkedIn post.** Public search engines don't reliably index the post feed, so the feed only exists inside Kenneth's logged-in session. That is the reason this is a by-hand lane, not a gap in the tooling. Handshake sits behind Seton Hall SSO, and unauthenticated fetches get 404/410 (les-00039).

### The routine

Run it Tuesday to Friday. On Monday, set the date filter to the past week.

| min | step |
|---|---|
| 0–4 | **Desk search** (S1, then S2 if S1 is thin). Posts tab, *Past 24 hours*, sort by *Latest*. Scan about 20 results; keep only posts whose author headline names a desk or seat at a target firm. |
| 4–6 | **Program search** (S3). Same filters. Add *Author company* = JPMorgan Chase & Co. / J.P. Morgan Asset Management for the 2028 lane. |
| 6–8 | **Handshake feed.** Open Jobs, sorted newest first. Any new Markets, trading or AM posting at a target firm: take the firm name and role title, run `"<firm>" AND hiring` in LinkedIn Posts (*Past week*), and open the same role in **LinkedIn Jobs**. Many job posts carry a **"Meet the hiring team"** card naming the person who posted it, and that person *is* the hiring poster. Hand the posting itself to hunter (`/roles`). Extro doesn't track postings. |
| 8–10 | **Log every post screened** in `hiring-posts.md`, skips included with the reason. For at most **one** in-scope post a day, write the comment now (§4), or leave the row marked `log` and extro drafts the comment and DM. |

### Search strings

Paste these into the LinkedIn search bar, then open the **Posts** tab:

```
S1  ("my team is hiring" OR "our desk is hiring" OR "we're hiring" OR "join our desk") AND (trading OR trader OR "sales and trading" OR rates OR credit OR "fixed income" OR derivatives OR "market making")

S2  ("summer 2027" OR "2027 summer") AND ("trading intern" OR "trader intern" OR "trading internship" OR "quant trader")

S3  (sophomore OR "early insight" OR "summer analyst") AND (Markets OR "sales and trading" OR "sales & trading") AND (applications OR "now open" OR deadline)

S4  ("we're hiring" OR "we are hiring" OR "my team is hiring") AND ("investment analyst" OR portfolio OR "asset management") AND (intern OR analyst)
```

**Filters:** *Date posted* = Past 24 hours (Past week on Mondays). *Sort by* = Latest. *Author company* (optional) = JPM entities, or the names in `small-firm-2027/firms.md`. Once the filters are set, bookmark the results page so tomorrow costs one click.

### What I can't verify

- **Boolean operators.** LinkedIn documents Boolean search for people search. I can't confirm that post search honours parentheses and `OR` the same way. If a string returns nothing, run the quoted phrase alone.
- **Filter names and the "Meet the hiring team" card** are as I understand the UI. LinkedIn renames these.
- **Handshake's sort label.** Whether it's called "Newest" or something else, and whether postings name a contact, I can't see from here.
- **Handshake supply.** This lane's own finding is that SHU sits on no bulge-bracket target list (`project_st_recruiting_lane`). Expect Handshake to surface regional and small firms, which is the 2027 lane, and almost no JPM Markets postings.

---

## 4. The comment rule

**A comment must add something: a fact about their desk or product, or a real question that the post doesn't answer.** It is public, permanent, and readable by the poster's colleagues and compliance team, so it should hold nothing Kenneth wouldn't say in the interview.

- Never "Interested!", "DM'd you", "Applied!", "Great opportunity", an emoji, a tag of a friend, or a pasted résumé line.
- Include at most one Kenneth fact, and only when it's the reason the question exists. Every Kenneth fact comes from `os/career/connect/profile.json`. Nothing else qualifies.
- Comment within **48 hours** of the post, while the poster is still reading.
- One question. The DM asks a *different* one.
- Never ask for a referral or "do you take sophomores?" in public. If the post answers it, don't ask it. If it doesn't, the question belongs to the recruiter, not the trader.

Three shapes follow. The bracketed parts are filled from the post and from the named source on the day. **These aren't messages to real people.**

**A. Rates or macro desk posts a summer analyst opening** → `profile.json` give `fomc`

> Futures have [X]% on a [cut / hold] for [the next meeting]. The reaction-function model I built, tested walk-forward over 36 years of Fed meetings, has [Y]%. Does the desk trade a gap like that this close to the meeting, or treat it as noise?

*Fill X and Y from `/fed` on the day of the comment. Never from memory, never stale.*

**B. A PM or AM team posts an analyst or intern role** → give `hsf_pitch`, fact `merck_thesis`

> Writing our student fund's Merck thesis (Hall Street Fund, 200 shares), the input that moved the value most was [the one input]. For the analyst you hire, does the team want that built bottom-up from day one, or inherited from the existing model?

*Nothing on disk holds the thesis text. Only Kenneth can fill [the one input]. Don't use this shape until he does.*

**C. A Markets campus recruiter posts that a program is open** → fact `hsf_covp`

> Co-VP of the Hall Street Fund at Seton Hall here. In [PROGRAM], does Markets interview as its own track, or do candidates pick a division after the first round?

*Check the post and the program page first. If either answers the question, ask the part they don't cover.*

---

## 5. The DM

**When:** about 24 hours after the comment. Sending in the same minute reads as a script.
**How:** if Kenneth isn't connected, the DM text *is* the connection note. Every filled fixture below is under 300 characters, so it fits as a note. If LinkedIn refuses a note (free accounts have a note allowance whose current number I can't verify), **don't send a blank request.** Hold the DM, log `note-blocked`, and let the comment be the only touch.

### Template `hiring-post-t1`: desk seat (analyst, associate, VP, MD)

```
Hey [FIRST NAME], I asked under your [ANCHOR: seat] post [ANCHOR: the comment's question]. Seton Hall sophomore, Math Finance; [ANCHOR: the artifact that fits the seat]. Does your [ANCHOR: seat] own [ANCHOR: option A] or [ANCHOR: option B]? One line is plenty.
```

### Template `hiring-post-t1-recruiter`: campus recruiter (program, class year and date are required)

```
Hey [FIRST NAME], I asked under your [ANCHOR: PROGRAM] post [ANCHOR: the comment's question]. Class of 2029, Math Finance at Seton Hall, Co-VP of our student fund. Does the [ANCHOR: DATE] deadline govern Markets too, or does Markets open on its own cycle? If someone else owns that, a name is enough.
```

### The ask at each level

| Level (`levels.json`) | Ask in the DM | Never in the DM |
|---|---|---|
| analyst / associate | one-line answer to a mechanism question about the seat | referral, résumé, a call, anything about openings |
| VP / ED | the same; may open on a claim rather than a question. A call only after they reply | referral, a call in the first message |
| MD or desk head at a bank | comment only by default. A DM is a reply-level question. An invitation goes to pirate | a call, a referral |
| founder or MD at a shop of 500 or fewer who posted his own role | a reply-level question. The call comes after the reply | a referral, a résumé |
| campus recruiter | the recruiter template: program, class year, date | a markets opinion, an advice ask |

**Nobody gets a referral ask from a stranger.** Also avoid the phrases the scorer reads as a job ask: "any openings / roles / opportunities", "are you hiring", "consider me for", "put in a good word", "look over my résumé". **On the application itself:** if Kenneth applied through the link, the DM doesn't mention it. If the post says "DM me your résumé", it is an application, not this lane. Hand it to hunter and follow the poster's instruction.

### The gate

Scored 2026-10-12 with `os/career/outreach/score.py score_batch`, using the same call `cli.py templates` makes, with slots standing in for anchors. The harness was a session scratch file and is gone. To keep these under the standing gate, copy both templates into `os/career/outreach/templates/` (open item 5, §8), and `cli.py templates` / `cli.py check` will re-score them on every run. Thresholds: MASS ≤ 40, SIGNAL ≥ 60, boilerplate < 25%, under the word cap.

| template | level | words | MASS | SIGNAL | verdict |
|---|---|---|---|---|---|
| hiring-post-t1 | analyst / associate / vp / md | 42 | **3** | **74** | SEND |
| hiring-post-t1-recruiter | recruiter | 52 | **5** | **84** | SEND |

**Filled fixtures, scored as one batch so boilerplate is measured across them** (fictional names; gate fixtures, not drafts):

| fixture | level | words | chars | MASS | SIGNAL | boilerplate | verdict |
|---|---|---|---|---|---|---|---|
| rates summer analyst (FOMC) | analyst | 49 | 272 | 7 | 94 | 4.4% | SEND |
| healthcare analyst (Merck) | vp | 49 | 287 | 7 | 94 | 4.4% | SEND |
| options trading intern (FOMC, reworded) | md | 54 | 291 | 6 | 84 | 2.0% | SEND |
| Markets sophomore program | recruiter | 52 | 293 | 5 | 84 | 0.0% | SEND |

**What the gate caught on the first pass:** two DMs that carried the FOMC sentence word for word ("I built a Fed model over 233 meetings on futures pricing") scored **31.1% and 29.2% boilerplate, a hard fail.** In a 15-DM test the artifact sentence repeats, so **write it fresh for each person.** The only fixed lines are "Seton Hall sophomore, Math Finance" and the closer. Before sending a batch, run the batch through the gate; one-off scoring can't see this failure.

---

## 6. Hard rules

- **Sending is draft-only and done by hand.** Kenneth comments and sends. LinkedIn is never automated or scraped (CLAUDE.md §6, FROZEN).
- **The compliance tension, stated plainly.** `levels.json` says LinkedIn DMs are often the most restricted channel at a bank: "use LinkedIn to IDENTIFY, corporate email to REACH." Kenneth's tape disagrees on reach (bank-markets threads 4/10, all opened threads 89/213), and the poster chose LinkedIn for this post. So silence from a bank employee here is weak evidence, and the test counts it as no-reply without reading anything into it. **Never ask a markets professional to move to text, WhatsApp, a personal email or a cell number.** That is the fatal rule.
- **Titles.** The DM asserts no title; it names the seat *being hired*, taken from the post. In the contact file, a seat taken only from the LinkedIn headline is marked UNVERIFIED until an employer page confirms it (les-00041, les-00048).
- **Cadence.** At most 2 hiring-post DMs a day. They count *inside* the connect daily cap of 8, not on top of it. Sends are the constraint, not drafts: 37 small-firm first touches dated 10-13 → 11-17 are already queued and unsent.

---

## 7. The 2-week test

| | |
|---|---|
| **Window** | Tue 2026-10-13 → Mon 2026-10-26 (10 working days) |
| **Volume** | **15 DMs** sent by hand (1–2 a day), each after a comment on an in-scope post. Comment-only posts are logged, not counted |
| **Log, every post screened** | `areas/network/connect/hiring-posts.md`, one row per post, skips included with the reason. The skip column measures supply |
| **Log, every DM sent** | contact file in `areas/network/contacts/<slug>.md` with `hook: hiring-post`, `hook_url`, `hook_date`, `template: hiring-post-t1`, `channel: linkedin`, `channel_source: <post URL>`. Then `py -3 bin/network/mark_sent.py <slug>` **the same day** |
| **Primary measure** | DM reply within **10 days** of the DM. **No follow-ups inside the window**, so the opening is measured clean |
| **Secondary** | connection accepted; comment replied to; a call or interview within 21 days (the IG claim) |
| **Baseline** | not-a-connection LinkedIn threads 5/9 (95% CI 27–81%); all opened LinkedIn threads 89/213 (35–48%) |

**Kill condition:** **0 replies from 15 hand-sent DMs.** By the rule of three, 0/15 caps the true reply rate at 20%. That sits below the lower bound of both baselines (27% and 35%), so the hook would be doing worse than LinkedIn already does for Kenneth without it. Kill the lane and remove `hiring-post-t1`.
**Supply kill:** **fewer than 10 in-scope posts found** across the 10 days at 10 minutes a day. The search doesn't produce enough for this scope. Drop the post search and keep only the LinkedIn Jobs "Meet the hiring team" route.
**Not run (a failed send, not a failed method):** fewer than 10 DMs sent by 10-26. Record `NOT RUN`, extend the window once by two weeks, and don't read the result as evidence about the method.
**Continue:** 3 or more replies in 15 (20%), or any call or interview. Run to n = 20 so `connect.py learn` can compare against a rung under the README's rule.
**Kill check:** 2026-11-05 (the last DM's 10-day reply window closes then).

The "2 interviews in 2 days" anecdote has n = 1 and plays no part in any threshold.

---

## 8. Open items for OUTCRY and Kenneth

**Code, proposed and not applied.** All of it is Class C and in OUTCRY's files.

1. `bridges.py detect()`: read `hook: hiring-post` with a 7-day freshness gate (§1). The test runs without it, because `template:` already reaches `outcomes.jsonl`.
2. `connect.py learn`: split rungs 5–6 by the `hiring_post` hook once rows exist.
3. `mark_sent.py`: add `--mailbox linkedin`. Today a LinkedIn send is written as `First touch SENT by Kenneth (email)` and `mailbox: gmail`. The `template: hiring-post-t1` value disambiguates for now.
4. `bin/agents/prompts/extro-daily.md` part 0: have the 10:00 pass draft the comment and DM for rows marked `log` in `hiring-posts.md`.
5. Add `hiring-post-t1.md` and `hiring-post-t1-recruiter.md` to `os/career/outreach/templates/`. I left that folder alone because `test_outreach.py` may count its files.

**Kenneth.**

- Run the 10-minute search each day from 10-13 to 10-26. Only his session can see the post feed.
- Fill in the one input the Merck thesis turned on before using comment shape B.
- Check the note allowance on his LinkedIn account.
- Make the swap-or-block call whenever a hiring poster lands at a house that already has an unsent door.

**CRM check, 2026-10-12.** No CRM contact has a live hiring post on file. Seven files mention hiring: Wood, Gaevoy, Nur, Davies, Cameron, Quan, McDevitt. None of them is a post by the person. Three are firm requisitions on careers pages: Garda's Summer 2027 Rates desk intern on Greenhouse (in `gary-cameron.md`, door dated 10-13), Santander, and Wintermute. Nur and Quan are notes about funding rounds. Wood and McDevitt are extro's own inferences. So this pass drafted to nobody. Third-party job boards surfaced Maven Securities' Summer 2027 trader internship, with a London deadline of 21 Oct 2026; that is unverified first-party and goes to hunter, not here.
