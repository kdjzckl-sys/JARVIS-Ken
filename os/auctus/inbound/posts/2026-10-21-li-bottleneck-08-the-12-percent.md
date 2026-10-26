# LinkedIn (personal profile): Bottleneck 08, "The 12%"

DRAFT ONLY. Kenneth posts by hand from his personal profile. Nothing schedules or publishes.

- **Asset id:** `li-bottleneck-08-the-12-percent`
- **Post day:** Wed 2026-10-21, 07:30-08:30 ET. The day after Issue 08 goes live (Tue 10-20 via ship-tuesday) and the email goes to the list.
- **CTA:** free 20-min call (first comment). The closing question invites comments; the comment link is the one action.
- **Audience:** anyone running a business where work passes between two people. The data is real estate (NAR); the argument (a step between two roles belongs to neither) is any industry, which is why it runs on the personal profile under the pivot.
- **Source:** the LinkedIn post in areas/auctus/newsletter/2026-10-20-issue-08-the-twelve-percent.md, cut by about a third. Only the close and the generalising paragraph are new. Every figure is NAR, July 2026 REALTORS Confidence Index, published 2026-08-11, read from the PDF (see the issue's Sources).
- **Gate before posting:** (1) the issue page must be live and indexable: `curl -s https://auctussystemsops.com/newsletter/the-12-percent | grep robots` shows `index, follow`. On 10-17 it was still a `noindex` preview, which is correct before Tuesday. (2) If NAR's August or September RCI is out by then, the issue's own "Before sending" rule applies: the three figures here must match whatever the issue says on the day.

**2026-10-26 refresh (TORQUE):** the post now uses the **September 2026 RCI** (published 2026-10-13: 16% / 14% / 14%, appraisal 5% of delayed contracts, 1,701 responses, fielded Oct 1-9), the same figures as the send-ready email `2026-10-22-nl-08-september-rci-email.md`. The live issue page still shows the July reading (12%), so the first comment says so. Re-dated to **Tue 10-27, 07:30-08:30 ET**.

### POST (paste this)

NAR asks its members the same question every month: what share of your contracts settled late?

September 2026: 16%. The month before, 14%. A year ago, 14%. One file in six.

Now read the next row of the table, because almost everyone gets it wrong.

"Percent of contracts with a delayed settlement that had appraisal issues: 5%."

That's not 5% of all contracts. It's 5% of the ones that were already late. Of every hundred files that slip, appraisals explain five. NAR doesn't publish a cause for the other ninety-five.

That ninety-five isn't the market. It's the handoff. The payoff letter requested Thursday instead of Monday. The lender condition that got read and never got assigned to anyone.

Same signature every time: two people each assumed the other had it.

It isn't only real estate. Any step that sits between two roles belongs to neither of them, in a title shop, a contractor's office or a clinic front desk.

The test: pull last year's late ones and write the actual cause next to each. Not the category. The specific thing that was missing, and who was waiting on whom. Then group them. A cause that repeats isn't luck. It's a defect, and a defect has an owner and a fix.

What are your two? If you'd rather work through them out loud, I'm keeping 20-minute slots open this Friday and Saturday. Link in the comments.

### FIRST COMMENT (post immediately, then pin)

The full issue, with NAR's table and sources (written on the July reading, 12%; September moved it to 16%, and the argument held): https://auctussystemsops.com/newsletter/the-12-percent?utm_source=linkedin-personal&utm_medium=post&utm_campaign=li-bottleneck-08-the-12-percent

Free 20-minute call, Friday or Saturday: https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=linkedin-personal&utm_medium=post&utm_campaign=li-bottleneck-08-the-12-percent

### LOG RIGHT AFTER POSTING

```
python os/auctus/inbound/inbound.py posted li-bottleneck-08-the-12-percent
```
