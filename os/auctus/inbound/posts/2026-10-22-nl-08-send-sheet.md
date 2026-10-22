# Issue 08: tonight's send sheet (14 people, Kenneth sends)

Body: `2026-10-22-nl-08-september-rci-email.md`, the COLD EMAIL section, from "Hi {{first_name}}" through the source line. Subject: **One file in six settles late**. Send from **kenneth@auctussystemsops.com**, one email per person (not BCC), and swap in the first name each time.

## Why 14 and not 176

- **The list has never received a single newsletter.** The first Auctus emails ever went out on 10-20 (7 of them). The README's own rule: "A domain with no send history that opens with 176 cold messages gets filtered before anyone reads a word." That mailbox is also the cold-outbound lane, so a spam-folder hit here hurts every follow-up after it.
- **80 of the 176 already have a cold email queued or sent this week** (the w43 follow-up/fresh outboxes). Sending them the newsletter too means two emails from you in the same week. They're skipped.
- 2 are lost/red. Skipped.
- That leaves 94. The 14 below are every remaining HOT/WARM person-addressed contact. Role inboxes (info@, leads@) and the 39 COLD people go in later batches of about 25, a few days apart.

## The 14

| # | First name | Email | Firm |
|---|---|---|---|
| 1 | Kathy | kzama@aol.com | KZA Realty Group |
| 2 | Brian | brianchung@primemtgusa.com | Prime Mortgage Company |
| 3 | Jill | jill.biggs@cbrealty.com | Coldwell Banker Realty, Hoboken |
| 4 | Bob | bob@harpermgt.com | Harper Management |
| 5 | Carole | carole@hudsonheritagerealty.com | Hudson Heritage Realty |
| 6 | Joseph | joseph.pinto@wardellrealty.com | Wardell Realty |
| 7 | Natalie | natalie@jcityrealty.com | JCity Realty |
| 8 | Christine | christine@salmonrealestate.com | Salmon Real Estate |
| 9 | Brian | brian@boynerealtyjc.com | Boyne Realty |
| 10 | Jan | jan@cocciarealty.com | Coccia Realty (BHGRE) |
| 11 | Richard | dick.zona@zonaproperties.com | Zona Properties (his address says "Dick"; your call) |
| 12 | Brian | bmorgenweck@gmail.com | Power Realty Group |
| 13 | John | meechanbroker@gmail.com | The Gallery Residential Brokerage |
| 14 | (use "Hi there") | ruizrealtynj@gmail.com | Ruiz Realty (no DM name on file) |

Overlap with tomorrow's call block: Jill Biggs, Bob Harper, Natalie Miniard, Brian Henry and Jan Kwapniewski are B rows in `call-block.md`. If you reach one of them by phone tomorrow, the email is the warm-up for the call, not a duplicate ask.

## After sending

```
python os/auctus/inbound/inbound.py posted nl-08-the-12-percent-email
```

Every reply goes to lambo and gets your honest read on their two causes within 48 hours (by Saturday). Unsubscribes come off the list the same day.
