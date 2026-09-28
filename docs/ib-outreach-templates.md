# IB / S&T cold outreach — the template library

Source: `JARVIS/wiki/raw/agents/ford/2026-09-15-banking-st-cold-email-craft.md`
(17 sources; Mergers & Inquisitions, Financial Edge, Wall Street Oasis practitioner
testimony, Backlinko×Pitchbox N=12M, Woodpecker N>20M, SEG vendor docs).
Consumed by `bin/network/st_line.py`. Every draft in the `s-and-t` lane records
which template it used in `template:` so the learning layer can attribute replies.

---

## The five rules that decide it

1. **Five sentences. 60–110 words of body, hard ceiling 125.** Nothing that
   requires scrolling on a phone. Convergent across every credible source,
   including one practitioner stating it from the receiving end: *"3ish
   sentences… much longer and I won't read it."*
2. **Subject 36–50 characters, carrying one personalized element.** Measured:
   +30.5% response for a personalized subject (N=12M). Spam filters weight the
   subject 2–3× heavier than body text.
3. **Exactly one hook, and it must fail the find-and-replace test.** If swapping
   the firm name leaves the sentence true, it is not a hook. *"I'm impressed by
   your leading Markets franchise"* is true of nine banks and is worth zero.
4. **One ask, time-boxed, phrased as a question they can answer.** No proposed
   dates in touch #1 — that presumes a yes. No calendar link. **Never a referral
   ask in touch #1.**
5. **Three touches, then stop.** T+0, T+7–10 (reply inside the original thread),
   T+21–28 with an off-ramp. Then nothing for six months. One follow-up is worth
   +65.8% response; 42% of all replies come from follow-ups and 48% of senders
   never send one.

## S&T-specific, and this is where generic IB advice stops applying

- **Never send during market hours.** Send **Tue / Wed / Thu, after 4:30pm ET** —
  1–2 hours after the close. A WSO S&T practitioner's own result: replies
  clustered 6–7pm. The market-hours constraint is the only timing advice with a
  real mechanism behind it, and obeying it is itself a competence signal.
- **Talk markets, not career.** Traders enjoy talking about products and the
  tape. Generic enthusiasm fails — the expected specificity is "equity
  derivatives," not "I like tech stocks." This belongs in the *subject line*, not
  just on the call.
- Cold outreach is structurally harder in S&T than IB: the large banks dominate
  and decision-makers are harder to reach directly. Kenneth's target — BB,
  Markets, cold — is the hardest cell in the matrix. That raises the craft bar;
  it does not change the structure.

---

## Template 1 — `analyst` / `associate` (0–6 years out)

**70–85 words. Highest-volume tier. The one that actually produces advocates.**

```
Subject: Seton Hall '29 — question on your [DESK] desk

[FIRST] —

Sophomore at Seton Hall (Stillman), Math Finance '29, aiming at Markets for
Summer 2028.

I found you because [HOOK — 8–14 words, verifiable, true of almost nobody
else at the firm]. I cover [SECTOR] on our student fund and intern in M&A
deal sourcing, so I've seen the banking side — I want to understand the desk
before I apply.

Any chance you'd have 15 minutes in the next few weeks? Happy to take it
after the close.

Kenneth
```

**Why.** The filter at this tier is profile-fit plus evidence of effort: school,
year, relevant internship, connection. Sentence 1 delivers the whole profile in
fourteen words so the reader can classify him in under two seconds.
**No founder mention at this tier** — an analyst two years out is checking
whether you look like the last person who got hired, and an unrelated startup
credential reads as flex, not fit. *"After the close"* is four words that prove
he knows what the job is and cost nothing.

## Template 2 — `vp` (VP / ED / Director)

**90–110 words. Where the vouch actually converts.**

```
Subject: Question on [PRODUCT] — Seton Hall '29

[MR./MS. LAST] —

I'm a Math Finance sophomore at Seton Hall (Stillman), class of '29, targeting
a Markets seat for Summer 2028.

I'm writing to you specifically because [SPECIFIC: you built out the [PRODUCT]
franchise / your team is the one that [OBSERVABLE FACT]]. [ONE SENTENCE — a
market or desk observation tied to that fact, in Kenneth's own words. This is
the sentence that earns the reply.]

Background: [SECTOR] coverage on Seton Hall's Hall Street Fund, an M&A
deal-sourcing internship at Acquisition Network, and two companies I built and
still run.

I'm not asking for a referral — I'd like 20 minutes to hear how you'd tell a
sophomore to spend the next 18 months.

Kenneth Lionel
```

**Why.** VP/ED is the rung that gets enough student mail to pattern-match a
find-and-replace instantly, and also the rung with both a formed view and enough
calendar control to give twenty minutes. The extra sentence over Template 1 goes
entirely to a **market observation**, not more credentials. **"I'm not asking for
a referral" belongs here and nowhere below it** — at analyst level it draws
attention to the thing it disclaims; at VP level the default assumption *is* that
you want a referral, and naming it removes the reason not to reply.

## Template 3 — `md` (MD / desk head / Global Head)

**75–90 words. Observation FIRST, credentials second, ask last. ~1 per firm per quarter.**

```
Subject: [PRODUCT] question — Seton Hall Math Finance '29

[MR./MS. LAST] —

[ONE SENTENCE: a specific, non-obvious observation about the desk, the
business, or something they said publicly. An observation, not a compliment.
If you can't write this sentence, don't send this email.]

I'm a sophomore at Seton Hall (Stillman), Math Finance '29 — [SECTOR] on our
student fund, M&A deal sourcing at Acquisition Network, and two companies I
built. Summer 2028 Markets is the target.

I'm not asking for a referral or a résumé read. I'd like 15 minutes to hear how
you think [SPECIFIC THING] plays out.

If you'd rather point me to someone on the desk, that works too.

Kenneth Lionel
```

**Why.** An elite-boutique MD reportedly answers **3–4 student emails a year**.
Credentials clear nothing, because every one of the hundreds has credentials.
What clears it is being *worth reading* — hence observation in position one and
the identity block compressed to a single line in position two. This inverts the
standard student email, and **the inversion is the differentiation**: the MD's
volume filter is tuned against the standard shape.

**The last line is the highest-EV sentence in the entire library.** MDs forward.
"Point me to someone on the desk" turns a delete into a one-second forward, and
it is *not* a referral ask — the thing requested is a conversation partner, not a
candidacy.

## Template 4 — `alumni` (any tier) — the warmest variant

**75–95 words. The only tier with a documented multiple: 30–40% vs 5–10% cold.**

```
Subject: Fellow Seton Hall grad — Stillman '29 reaching out

[FIRST] —

Seton Hall to [FIRM] is a path I'd like to understand — I'm a Math Finance
sophomore at Stillman, class of '29, and you're [the only / one of the few]
Hall alum I've found on a [PRODUCT] desk.

[ONE SENTENCE of overlap beyond the school: same major, same professor, same
club, same hometown, same student fund, same first internship.]

Right now I cover [SECTOR] on the Hall Street Fund and intern in M&A deal
sourcing. Summer 2028 Markets is where I'm aiming.

Would you have 15–20 minutes? I'll work around your calendar, including after
the close.

Kenneth
```

**Why.** One banker states his filter outright: *"I only respond to people from
my schools — that's the filter."* Because the shared institution does the opening
work, the freed-up words go to a **second, non-obvious overlap** — that is the
entire design. A school-only alumni email is still find-and-replaceable; the
second overlap is what makes it not one. The scarcity framing ("the only Hall
alum I've found on a [PRODUCT] desk") converts the non-target disadvantage into
the reason this person specifically is worth fifteen minutes — and it is true.

---

## Subject lines — 13 patterns

| # | Pattern | Example | Chars |
|---|---|---|---|
| 1 | School + class year + specific desk | `Seton Hall '29 — question on your rates desk` | 44 |
| 2 | Alumni, doubled | `Fellow Seton Hall grad — Stillman '29 reaching out` | 49 |
| 3 | Event / panel reference | `Following your Sept 9 panel — Seton Hall '29` | 44 |
| 4 | Their published work | `Your Q3 rates note — question from a student` | 44 |
| 5 | Their career path | `Math Finance '29 — how you moved desk to desk` | 45 |
| 6 | Geography / hometown | `Fellow NJ native — Seton Hall '29 on markets` | 44 |
| 7 | Student fund + question | `Hall Street Fund — 15 min on your FX desk?` | 42 |
| 8 | Explicit timeline | `Seton Hall '29 — Summer 2028 Markets, early ask` | 47 |
| 9 | Prior-firm overlap | `Acquisition Network intern — Stillman '29, S&T` | 46 |
| 10 | Product-level specificity | `Question on EM local markets — Seton Hall '29` | 45 |
| 11 | Club / org overlap | `Fellow [Club] alum — Seton Hall Math Finance '29` | 48 |
| 12 | Real mutual contact | `[Name] suggested I reach out — Seton Hall '29` | 45 |
| 13 | Generic fallback | `Seton Hall sophomore — reaching out` | 35 |

**Pattern 13 is a tripwire, not an option.** It is the documented baseline that
"always gave a decent response rate" — and it is identical across recipients, so
it fails Kenneth's own requirement. **If the only honest subject is #13, the
target wasn't researched enough to email yet.** Go find a hook or drop them.

### Anti-patterns

**Gets deleted (human filter):** `Informational interview` (explicitly the wrong
frame) · `Quick question` / `Following up` / `Touching base` / `Networking` ·
`Opportunity` / `Exploring synergies` / `Passionate about markets` · the
recipient's full name alone (reads as an unrendered merge field) · anything
implying a job ask when the body asks for a call · anything mentioning
compensation · anything true of 200 other students.

**Gets quarantined (gateway filter):** a fake `Re:` or `Fwd:` on a message with
no real prior thread · ALL-CAPS words · two or more exclamation marks ·
urgency/security/compliance vocabulary (`URGENT`, `Action required`, `Your
account` — this is impostor/BEC territory and financial-services gateways are
tuned hardest against exactly it) · emoji · broken merge fields (`{FirstName}`) ·
over ~60 characters.

---

## Deliverability — the finding that reframes the metrics

Financial-services firms run secure email gateways with the strictest posture of
any vertical, and **their default action is quarantine, not reject.** The gateway
answers `250 OK`, files the message in an admin queue, and generates no bounce.

Three consequences, and they are not optional:

1. **A non-reply is uninterpretable.** Quarantine, wrong address, full inbox, or
   a no — indistinguishable. Never read silence as a signal about the message.
2. **No bounce ≠ delivered.** This is the one that quietly breaks any measurement
   built on top of it. A constructed address that "didn't bounce" tells you
   nothing.
3. **No tracking pixels, no link shorteners, no Calendly, no LinkedIn URL in
   touch #1.** Each is a scored reputation surface — and gateways rewrite and
   auto-click links, so the resulting open/click data is corrupted anyway.
   **Reply rate is the only number in this lane that isn't noise.**

Also: **no attachment on touch #1.** Attachments are sandboxed by gateways, and
the résumé question is a genuine unresolved split among practitioners. It is
resolved here on the grounds that Kenneth's ask is a *call*, not a job — an
attachment re-frames it as a job ask and contradicts the body. Attach on the
reply, when asked.

**Sending domain: settled 2026-09-15 — `kenneth.lionel73@gmail.com`.** See
`decisions/2026-09-15-st-outreach-sending-domain.md`. The competing `.edu` advice
rests on an unsourced vendor claim; the mechanism it appeals to (authenticated
domain, low volume, no bulk pattern) is already satisfied by a single hand-sent
Gmail message.

**Do not score this on the first batch.** At the documented 5–10% cold reply
rate, zero replies from 8 sends is a coin flip (P ≈ 54% at 7.5%) and says nothing
about the domain. The kill condition is **zero replies across the first 40
sends** (P ≈ 4.4%); it settles GREEN early on the first reply from any bank
domain, since one reply proves delivery — which is the only thing in question.

Still applies regardless of domain: **plaintext, one recipient at a time, no BCC,
no mail-merge tool.**

## Volume

**150–200 targets spread over 15 months ≈ 10–13 a month, each individually
written.** Campaigns under 50 contacts reply at 5.8% vs 2.1% at 500–1,000+.
Volume across time, not volume per batch.

**Never two people on the same desk on the same day.** *"The analysts talk to
each other."* (Was "same week"; relaxed 2026-09-28 for volume — see
`decisions/2026-09-28-st-outreach-volume-cadence.md`.) Contacting multiple people at one organization does lift response
(+93%) — but across *teams*, spaced in *time*. Same desk, same week, same opening
sentence is the one failure mode that is actively detected by humans rather than
passively ignored.

## What the numbers are and are not

Reply rates for this exact genre — undergraduate → bulge-bracket S&T cold email —
**do not exist in published form.** Every number above is either exact-genre but
self-reported and anonymous, or rigorously measured (N=12M, N>20M) but from SEO
outreach and B2B sales. Direction transfers; magnitudes should not be quoted as
banking numbers. The documented band for this genre is **5–10% cold, 30–40%
alumni**, from two independent sources that arrived at it separately.

The highest-value open question, and the one worth A/B testing on the first 60
sends: **whether naming "Summer 2028" explicitly in a 2026 email helps or hurts.**
The case for is that it converts "why are you emailing me two years early" into
"he knows the calendar." One practitioner's stated position is the opposite:
"I don't need someone to build a relationship with me years prior."
