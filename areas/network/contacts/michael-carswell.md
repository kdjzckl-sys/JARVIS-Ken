---
name: Michael Carswell
network: s-and-t
tier: analyst
tier_basis: "Export title 'Corporate Treasury Analyst' at Morgan Stanley (Connections.csv, 2026-09-06), matching Seton Hall's Class of 2026 feature ('full-time corporate treasury analyst'). Corporate treasury is not a markets seat; filed s-and-t because CRM-SPEC has no `finance` lane."
entry: sourced
role: Corporate Treasury Analyst, Morgan Stanley (New York)
firm: Morgan Stanley
how_met: mutual
how_kenneth_knows: "LinkedIn 1st-degree since 2026-05-06 (Kenneth sent the invitation 2026-05-05). One message from Kenneth (2026-08-15), no reply."
status: connected-no-reply
sourced: 2026-10-04
first_touch: 2026-08-15
planned_first_touch: ""
last_touch: 2026-08-15
next_touch: 2026-11-18
priority: medium
pirate_overlap: false
email: ""
linkedin: "https://www.linkedin.com/in/michael-carswell"
channel: linkedin
channel_verified: verified
channel_source: "Kenneth's own LinkedIn data export, Connections.csv + Invitations.csv + messages (Complete_LinkedInDataExport_09-06-2026)"
source_urls:
  - https://www.linkedin.com/in/michael-carswell
  - https://www.shu.edu/news/celebrating-the-seton-hall-university-class-of-2026.html
queued_at: "2026-10-04"
crm: st
---

# Michael Carswell

## Gate fields

| Field | Value | Source |
|---|---|---|
| Full name | Michael Carswell (BrokerCheck: Michael J Carswell, CRD 8054112) | Connections.csv; alumni/pipeline.md row |
| Current firm | Morgan Stanley (MS & Co. LLC, New York; registered 2026-08-20) | Connections.csv; BrokerCheck per pirate's row |
| Current seat | Corporate Treasury Analyst | Connections.csv; SHU feature: "set to join Morgan Stanley's New York City office this July as a full-time corporate treasury analyst" |
| Why-them | Seton Hall Stillman '26 (Finance, minor in legal studies of business) who got into Morgan Stanley through SHU alumni. He's the nearest Pirate to Kenneth's own path and one year into the firm. | SHU Class of 2026 feature, retrieved 2026-10-04 |
| Source URL | https://www.shu.edu/news/celebrating-the-seton-hall-university-class-of-2026.html | retrieved 2026-10-04 |

## Why this person matters
He's a Seton Hall '26 grad at Morgan Stanley in NYC who says SHU alumni walked him into the firm ("They always take time out of their day to introduce me to their colleagues"). He's the closest-in-age Pirate at a bulge bracket on file. The trade Kenneth can offer is the FOMC model: treasury cares about the rate path.

## Touchpoints
- 2026-05-05: Kenneth sent the connection request. Accepted 05-06.
- 2026-08-15: Kenneth's only message, a pitch: "I started something new with a company ... Could you jump on a Zoom call with my trainer and me". No reply. **This is the thread's last word, and the new draft owns it.**
- 2026-10-04: Entered from the connect queue (move: linkedin_note, give: fomc). Draft below, send 2026-10-14. Nothing sent.
- 2026-10-15 — Call-push rewrite (OUTCRY dispatch): the reset now ends in a 10-minute call ask (Tue 10/27 or Thu 10/29). Old draft retired, not deleted. Send 10-14 -> 10-20 (MS: Adeel follow-up 10-15 first). Gate analyst: SEND. Nothing sent.
- 2026-11-02 — Queue re-served `linkedin_note`. The 10-15 call-ask (send 10-20, call Tue 10/27 or Thu 10/29) was never sent and its days had passed. Superseded by the text in `connect/drafts/2026-11-02.md`: send Tue 11-10 (after daniel-hoffman's MS touch on 11-04), call Wed 11/11 or Thu 11/12. michelle-tong (MS) follows on 11-16. next_touch 10-20 -> 11-10. Nothing sent.
- 2026-11-14 — follow-up drafted 2026-11-14, NOT sent. Text: `outbox/2026-11-14-li-followups/FOLLOWUPS.md`, send Wed 2026-11-18.

## Draft (retired 2026-10-15, superseded by the call-ask draft below): LinkedIn message (existing thread, send Wed 2026-10-14)

> Hey Michael,
>
> My August note pitched you a side venture. Wrong first message to send another Pirate, so I'm starting over.
>
> You went from running transport for the 2025 East Regional to corporate treasury at Morgan Stanley. How closely does treasury track the Fed path? I built a 36-year walk-forward FOMC model and can send it.
>
> Kenneth

- 57 words, 331 chars. Gate analyst: MASS 5 / SIGNAL 69, SEND (2026-10-04).
- Date: Morgan Stanley's only other send on the sheet is Daniel Hoffman (11-04), three weeks later.
- Follow-up trigger: if no reply by 2026-10-28, one more note with something new, then stop. If he replies: thank him, send the model link, and only after a real exchange ask whether one colleague of his in a markets seat would take a 10-minute call. **Do not ask him for D'Alessandro or Glory.** pirate routes D'Alessandro through Advancement only, and Glory is pirate's open row in `alumni/unverified.md`.

## Notes
- Also in pirate's `alumni/pipeline.md` (row 829, `lane: recruiting-2027`, "extro drafts, not pirate"). No Hall Street Fund ask attached.
- Georgia native, came to SHU to play baseball, worked in Athletics; Transportation Manager for the 2025 NCAA Men's Basketball East Regional; Pirate Recognition Award (SHU feature).

## Draft - call ask, LinkedIn message, 2026-10-15 (send 2026-10-20)

**Channel:** LinkedIn, existing thread. Kenneth sends by hand.
**Last real exchange on file:** 2026-08-15, Kenneth's only message: a side-venture Zoom pitch. No reply. The draft names it first.

```
Hey Michael,

My August note pitched you a side venture. Wrong first message to send another Pirate, so I'm starting over.

You went from running transport for the 2025 East Regional to corporate treasury at Morgan Stanley. I built a 36-year FOMC model and I'm curious how closely treasury tracks the Fed path. Could I call you for 10 minutes Tue 10/27 or Thu 10/29?

Kenneth
```

*Length (len(), 2026-10-15):* 375 characters, 66 words.
*Gate, 2026-10-15 (score.py --level analyst): MASS 31 / SIGNAL 94 / boilerplate 0% / SEND.*
Call days are tied to send date 2026-10-20. If it goes out later, swap in the next Tue/Wed/Thu pair at least 4 days out before sending.
**Follow-up:** If no reply 7 business days after it actually goes out, one note with something new, then stop. Do not ask him for D'Alessandro or Glory (pirate's rows).
After sending: `py -3 bin/network/mark_sent.py michael-carswell` (if the file already carries a `first_touch`, mark_sent reports SKIPPED; log the send as a touchpoint instead).
