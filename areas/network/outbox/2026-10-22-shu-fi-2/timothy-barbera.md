---
id: timothy-barbera
mailbox: shu
channel: email
from: kenneth.lionel@student.shu.edu
to: ""
subject: "A Stillman student on the muni desk"
lane: s-and-t
level: md_small_firm
kind: alumni-practitioner
email_status: unverified-held
email_evidence_url: ""
hook_source: "https://ricefinancialproducts.com/leadership/"
contact_file: areas/network/contacts/timothy-barbera.md
proposed_send: 2026-10-26
campaign: small-firm-2027-fi
batch: 2026-10-22-shu-fi-2
style: alumni opener (OUTCRY MEMORY 55) + short-about-them (Kenneth 2026-10-20) + MWF call ask (2026-10-20)
signature: in body once; append nothing
status: draft-not-sent
auto_send: never
hold: "no verified address; resolve from the SHU Outlook GAL by hand (see Pre-send checks)"
---

# timothy-barbera

**To:** HELD: no verified address yet (see Pre-send checks)
**Subject:** A Stillman student on the muni desk
**Proposed send:** 2026-10-26 (Kenneth sends by hand; never scheduled)

## Body

```
Hi Professor Barbera,

I'm Ken, a sophomore at Seton Hall in Math Finance. I see you earned your BS and MBA here, teach finance at Stillman and run fixed income sales, trading and underwriting at Rice Financial. What should a student learn to be useful on a muni desk?

Would you have time for a call on a Monday, Wednesday or Friday? I'll fit around your classes. If this isn't a good term for it, a pointer to your course helps too.

Best regards,
Kenneth Lionel

Seton Hall University | Stillman School of Business
B.S. Mathematical Finance, Class of 2029
```

## LinkedIn fallback (only if the SHU address cannot be found; never both channels)

To: https://www.linkedin.com/in/tim-barbera-0810265/ (search-index match ("tim barbera - rice financial products", Wayne NJ, Seton Hall, ~30 connections, older VP title). Looks dormant; fallback only.). 266 characters by len().

```
Hi Tim, I'm Ken, a Math Finance sophomore at Seton Hall. I see you did your BS and MBA here, teach finance at Stillman and run fixed income at Rice Financial. Would you have time for a call on a Mon, Wed or Fri? I'll fit around your classes. If not, no reply needed.
```

## Evidence (retrieved 2026-10-22)

Seat: "Timothy Barbera Managing Director, Head of Fixed Income Sales and Trading" (ricefinancialproducts.com/leadership/, 2026-10-22). The bio on the same page says "As Head of Fixed Income Underwriting, Sales and Trading at Rice Financial"; the Oct 2026 deal flyer says "Managing Director and Head of Underwriting, Sales and Trading".

Hook (first-party): "Mr. Barbera received an MBA and a bachelor's degree from Seton Hall University, where he currently serves as an Adjunct Professor of Finance." and "Mr. Barbera manages all of Rice Financial's fixed income sales, trading and underwriting activity and serves as the firm's senior underwriter." (ricefinancialproducts.com/leadership/, first-party, 2026-10-22)

Channel: NONE VERIFIED. No address is printed anywhere first-party. Checked 2026-10-22: Rice leadership, careers and contact pages (curl, no mailto, no cfemail); Rice's 10-20-26 and 2021 deal flyers (phone only: "contact Tim Barbera at 888-740-RICE or 212-908-9260"); shu.edu finance faculty page and /profiles/adjunct-faculty.html (he is not listed; a "Barbera" would sit between Arai and Bottary); M365 search_people (FORBIDDEN, the connector lacks People.Read); SHU mailbox search for "Barbera" (0 hits). Not pattern-guessed.

Title check: Three first-party strings differ slightly: "Head of Fixed Income Sales and Trading" (leadership list), "Head of Fixed Income Underwriting, Sales and Trading" (bio), "Head of Underwriting, Sales and Trading" (10-20-26 flyer). The draft uses the bio's scope ("fixed income sales, trading and underwriting") and asserts no exact title.

Omission decisions: Omitted: "26 years of municipal bond trading experience" and "$220 billion" (numbers about him that read as flattery), the Drexel PhD in progress (personal), FINRA licences. The current California Public Works Board deal (co-manager, priced 10-19/10-20, flyer at ricefinancialproducts.com/wp-content/uploads/2026/10/) was left out: it is dated and will be stale by any send date.

## Score

MASS 5.0 single (--stdin), 12.3 in the 15-draft batch (boilerplate 20.8% across the batch); SIGNAL 63.8; level md_small_firm; no FATAL. Single verdict SEND; any REWRITE comes only from ANCHOR (cannot judge on stdin), ignored per OUTCRY MEMORY 61.

## Follow-up (5 business days after the real send, once; then stop)

```
Hi Professor Barbera,

Following up once. If a call doesn't fit this term, the name of the course you teach at Stillman would be just as useful.

Best regards,
Kenneth Lionel
```

## Pre-send checks

- HELD for an address. Release: Kenneth types "Barbera" into the To: line in SHU Outlook (OWA). The SHU Global Address List is the university's own directory, so the address it resolves is first-party. Put it in `to:` here and in the contact file, set `email_status: verified` and `email_source: SHU Outlook GAL, Kenneth, <date>`. If the GAL has no entry, ask the Stillman finance department office, or catch him after class. Never build a first.last@shu.edu guess.
- Better than any message: if Kenneth can find his course on the SHU schedule, showing up at office hours beats the email. If he does that, log it and do not send this.
- LinkedIn fallback (only if the GAL and department both fail): the profile looks dormant, so confirm it is him (Rice Financial, Seton Hall) first. Use the fallback note below, never both channels.
- If he is not teaching this term, the "pointer to your course" line still works. Do not change it to claim he is.

