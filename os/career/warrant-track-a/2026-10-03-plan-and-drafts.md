---
owner: career (OUTCRY), network-outreach lane
date: 2026-10-03
source: os/forge/routed/2026-10-03-warrant-underwriter-validation.md (ANVIL, on Kenneth's word)
kit: os/forge/research/cyber-2026-10/05-validation-kit.md (Track A)
status: DRAFT ONLY. Nothing sent. Kenneth sends every message by hand on LinkedIn.
---

# WARRANT Track A: who Kenneth can actually reach, and the asks

## The honest count first

The brief assumes the CRM has warm insurance paths. **It has none.** A full search of
`areas/network/contacts/` for broker, underwriter, MGA, cyber, E&O and carrier names
returned no Track A person. Every hit was a false positive: wholesale *equities*,
municipal *underwriting* and real-estate *brokerage*.

The LinkedIn export (09-06, 1,128 connections) holds **7 insurance-adjacent first-degree
connections**. Six were never messaged and one has history. None of them sits on a
cyber or tech E&O desk by title, and **none of them is a wholesale broker or an AI MGA**.
So warm paths can cover roughly 4 to 6 of the 10 calls. That works only if each call
produces a referral (kit Q7). The rest is cold, and on Kenneth's own tape cold email went
0 calls for 66 delivered.

| # | Person (1st-degree) | Seat at export (09-06) | Track A fit | Move |
|---|---|---|---|---|
| 1 | Eric Rush | SVP, Tokio Marine HCC | **Best.** HCC writes cyber, tech E&O and marine, so one person could cover A and C | LinkedIn note, the call ask |
| 2 | Marc McCabe, CIC | SVP, Alliant Insurance Services | **Strong.** A large retail broker that writes commercial and SMB lines; the CIC credential means he's a practitioner | LinkedIn note, the call ask |
| 3 | Peter Bosco | National Property Underwriting Exec, MSIG USA | Weak direct fit (property), good referral to MSIG's cyber desk | Referral ask |
| 4 | Nicollette Romeo | Senior Underwriter, MSIG USA | Same as Bosco. **Send only one of the two MSIG notes**, Bosco first | Hold |
| 5 | Matthew Gupta | E&S Casualty UW Intern, Arch (summer) | Peer. Referral to Arch's cyber or E&O team. **History caveat below** | Referral ask |
| 6 | Jake Waldow | Financial Analyst, AIG | Peer, far from the desk. Referral at best | Hold (send only if 1-5 stall) |
| 7 | Hina Poobalan | Associate Claims Examiner, Markel | Claims, not UW, but kit Q3 (claims files) is her lane | Optional, the Q3 angle |

Juliana Macias (EY Digital Risk & Cyber) is adjacent. She advises clients and doesn't
price risk, so she's useful for a referral only. Not drafted.

**Cold gap (calls 6-10):** AIUC, Armilla and Testudo, plus a wholesale cyber desk (Amwins,
RSG/RT Specialty, CRC-type). No path in the graph. The right door is a referral out of
calls 1-2, not a cold note. If Kenneth wants cold anyway, that's a separate pass:
named people, verified via extro, through `/pitch`.

## Verify before any send (the 30-second check)

- **Seats are from a 09-06 export.** Open each profile and confirm the person still holds
  that seat before sending. A wrong firm in line one kills the note.
- **No ISO form numbers in any message.** The kit flags CG 40 47/48 as trade-sourced and
  unverified. The drafts say "AI exclusions showing up on renewals" and nothing more
  specific.
- **The framing has to stay true.** Kenneth *is* a student researching this, and he's also
  weighing whether to build something. Every draft says both in one clause. If someone
  later finds out it was product discovery after being told "just research", the
  relationship is gone, and these people are career network too. Kit rule still holds:
  no pitch until the last 5 minutes.

## Drafts (LinkedIn messages, all under 100 words)

### 1. Eric Rush (Tokio Marine HCC)
> Eric, Kenneth Lionel, Math Finance at Seton Hall. We connected in May. I'm researching
> how carriers are handling AI on small-business cyber and E&O, now that AI exclusions are
> showing up on renewals, and I'm weighing whether there's something worth building. HCC
> writes cyber, E&O and marine, so you'd see it from more angles than almost anyone. Would
> you give me 20 minutes for a few questions about what underwriters actually ask today?
> No pitch, I'm trying to learn how it really works.

### 2. Marc McCabe (Alliant)
> Marc, Kenneth Lionel, Seton Hall student, Math Finance. I'm researching what happens
> to small-business cyber and E&O placements when the client runs AI tools that can act on
> their own, like sending emails or moving data. I'm also weighing whether there's something
> worth building there. You place this business, so you'd know what the renewal applications
> actually ask now and whether anyone gets credit for controls. Could I have 20 minutes
> for a few questions? Happy to work around your calendar.

### 3. Peter Bosco (MSIG USA), the referral ask
> Peter, Kenneth Lionel, Math Finance at Seton Hall. Quick one: I'm researching how
> carriers handle AI risk on small-business cyber policies. I know that's not your
> property book. Is there someone on MSIG's cyber or professional lines side who'd be
> open to 20 minutes with a student? If not, no worries at all, and thanks for reading.

### 5. Matthew Gupta (Arch), the referral ask, history caveat
**Caveat:** the last thread (2026-08-15) was Kenneth's Primerica seminar invite, and
Matthew declined it. Open by naming that, or he'll read this as round two.
> Matthew, not a Primerica ask this time, promise. I'm researching how insurers handle AI
> on small-business cyber and E&O policies. Since you were on Arch's E&S casualty desk this
> summer, did you come across anyone on the cyber or professional lines side who'd talk to
> a student for 20 minutes? Also happy to just hear what you saw there. Hope the semester's
> going well.

### 7. Hina Poobalan (Markel), optional, the claims angle
> Hina, Kenneth Lionel, Math Finance at Seton Hall. I'm researching claims where an AI tool
> took an action on its own, like a payment, an email or a data export, and what the file looked
> like afterward. I know that's specific. Have you seen one, or know who on the
> cyber/E&O claims side would have? 15 minutes would be a big help.

## Send order and pacing
1. Rush and McCabe this week (the two real Track A seats).
2. Bosco and Gupta at the same time (referral asks, cheap).
3. Romeo, Waldow and Poobalan only if 1-2 produce no call within ~10 days.
4. Every call ends on kit Q7: "who else should I talk to?" That's the only realistic road
   to AIUC, Armilla, Testudo or a wholesale desk.

## After each call: the logging hand-back
OUTCRY doesn't write `os/forge/research/cyber-2026-10/learning/calls.jsonl` (that's ANVIL's
wall). After a call, Kenneth tells OUTCRY (or ANVIL directly) one line in the kit schema,
**with no names or firms**:
```
{"date":"YYYY-MM-DD","track":"A","role":"carrier SVP, specialty","size_band":"n/a","vertical":"cyber/E&O","pass":false,"evidence":"...","m365_bp":null,"referral_given":true}
```
OUTCRY routes it to ANVIL. The person themselves goes into the CRM through extro as a
career contact, which is where the relationship lives after the call.

## Track C (maritime), not drafted
Eric Rush is the only marine-adjacent warm path. Ask him about Track C *inside* the
Track A call (kit: "warm intros only"). Don't send a second cold-ish note.
