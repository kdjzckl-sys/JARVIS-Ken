---
id: rob-fine
mailbox: shu
channel: email
from: kenneth.lionel@student.shu.edu
to: RFine@breancapital.com
subject: "Descap, 1991"
lane: s-and-t
level: md_small_firm
kind: practitioner
email_status: verified
email_evidence_url: "Brean"
hook_source: "https://www.breancapital.com/AboutUs"
contact_file: areas/network/contacts/rob-fine.md
proposed_send: 2026-10-27
campaign: small-firm-2027-fi
style: short-about-them (Kenneth 2026-10-20) + MWF call ask (2026-10-20)
signature: in body once; append nothing
status: draft-not-sent
auto_send: never
---

# rob-fine

**To:** RFine@breancapital.com
**Subject:** Descap, 1991
**Proposed send:** 2026-10-27 (Kenneth sends by hand; never scheduled)

## Body

```
Hi Rob,

Brean's own timeline starts in 1991, when you and Robert Tirschwell founded Descap as a specified pool trading house. He still runs trading at Brean, so that partnership is now 35 years old. I'd like to ask what you look for in someone you would trust on a trading desk for that long.

I'm a sophomore at Seton Hall studying Mathematical Finance and want to start my career on a bond desk.

Is there a Monday, Wednesday or Friday when a call would suit you? I can work around your calendar.

Best regards,
Kenneth Lionel

Seton Hall University | Stillman School of Business
B.S. Mathematical Finance, Class of 2029
```

## Evidence (retrieved 2026-10-22)

Seat: "Robert Fine, Chief Executive Officer and a principal owner of Brean Capital" (newsroom release 2025-12-12, re-read 2026-10-22)

Hook (first-party firm timeline + leadership bios): AboutUs timeline: "1991 / Descap Securities founded by Robert Fine and Robert Tirschwell." Leadership page: "Mr. Robert Tirschwell is the Head of Trading at Brean Capital ... Under his leadership, Descap, which began as a specified pool trading house, became a diversified mortgage and asset backed securities operation." (both first-party, re-read 2026-10-22)

Channel: RFine@breancapital.com, from Brean newsroom release contact block "CEO (212) 702-6500 RFine@breancapital.com", re-read 2026-10-22 from the WordPress API: https://newsroom.breancapital.com/wp-json/wp/v2/posts?slug=brean-capital-engages-municipal-bond-team

Title check: none.

Omission decisions: Omitted: the Gleacher/Broadpoint years and the 2004 sale (true, cut for length).

## Score

MASS 0 single (--stdin), 2.6 in the 9-draft batch (boilerplate counted across the batch); SIGNAL 58.8; level md_small_firm; no FATAL. Verdict REWRITE comes only from ANCHOR (cannot judge on stdin), ignored per OUTCRY.

## Follow-up (5 business days after the real send, once; then stop)

```
Hi Rob,

Resending this once. Even a sentence on what you look for in someone you would trust on a desk would be useful.

Best regards,
Kenneth Lionel
```

## Pre-send checks

- "35 years old" is computed 1991 -> 2026. It stays true through 2026; re-count if this sends in 2027.
- rob-fine.md still carries `headline: "Descap, 1991"` from the 09/10 pipeline, so st_line.py queue could load the OLD body (Wed 11/4 or Thu 11/5 call days). Send this SHU draft by hand, not through the queue.
