# LinkedIn (personal profile): "Write your Tuesday down"

DRAFT ONLY. Kenneth posts by hand from his personal profile. Nothing schedules or publishes.

- **Asset id:** `li-op-write-your-day`
- **Post day:** Tue 2026-10-20, 07:30-08:30 ET (moved up from Sat 10-31 by the CMO seat on 10-17 for the Fri/Sat booking push; the filename keeps its old date so existing references still resolve). Slot 11 on 10-31 now needs a new fallback; see os/auctus/csuite/2026-10-17-cmo.md.
- **CTA:** comment keyword TUESDAY. Kenneth DMs each commenter the one-page "Tuesday Test" (the lead magnet, from lessons 01 and 04 of The Operator's Stack) plus the call link. The call link also sits in the first comment for anyone who skips the worksheet.
- **Audience:** owners and ops leads at small firms, any industry
- **Source:** os/auctus/course/APPLY-TO-AUCTUS.md §3 and course lessons 01/04. No client claims, no numbers that need a source.
- **Precondition:** the Tuesday Test lives on the site at https://auctussystemsops.com/tuesday-test (ungated, printable; built 10-17 on the site branch `feat/grey-blue-landing`). Before posting, check it is live: `curl -s -o /dev/null -w "%{http_code}" https://auctussystemsops.com/tuesday-test` must print 200. A 404 means the branch isn't published yet: no keyword CTA, fall back to the call-only close in the comment. No Google Doc needed.
- **Attribution:** the DM link carries `utm_campaign=course-tuesday-test`, and the page copies those UTMs onto its own call button, so worksheet bookings stay separate from bookings straight off the post.

### POST (paste this)

Try this before you buy any AI tool.

Write down last Tuesday, step by step. Not "handled admin". The actual steps. Opened the inbox. Copied the new inquiry into the spreadsheet. Looked up whether they'd called before. Sent the same three-paragraph reply you sent on Monday.

Keep going until you can see the pattern.

Put a mark next to every step where you moved information from one place to another without deciding anything. Those are the ones software can take. The steps where you made a judgment call stay with you.

Then count the marks and multiply by how often they happen in a week. That number is what you are actually shopping for. Not "AI". Hours back, on steps you can name.

I wrote the whole exercise up as one page, with the four questions to ask about each step. Comment TUESDAY and I'll send it to you.

### FIRST COMMENT (post immediately, then pin)

Want to go through your list together? I'm doing free 20-minute calls this Friday and Saturday: https://calendly.com/kenneth-lionel73/strategy-call?utm_source=linkedin-personal&utm_medium=post&utm_campaign=li-op-write-your-day

### DM TO EACH "TUESDAY" COMMENTER (Kenneth sends by hand, same day)

Edit the first line for each person. A copy-pasted DM to forty people reads like a bot.

> Thanks for the comment, {first name}. Here's the one-pager: https://auctussystemsops.com/tuesday-test?utm_source=linkedin-personal&utm_medium=dm&utm_campaign=course-tuesday-test
>
> If you run it and the count surprises you, bring it to a 20-minute call. I have slots this Friday and Saturday: https://calendly.com/kenneth-lionel73/strategy-call?utm_source=linkedin-personal&utm_medium=post&utm_campaign=li-op-write-your-day

Anyone who replies to the DM is a lead: log it (`inbound.py log --channel linkedin-personal --firm "<firm>" --asset li-op-write-your-day --how "TUESDAY comment"`) and lambo owns the thread from there.

### LOG RIGHT AFTER POSTING (one command; the post is pre-queued in os/auctus/inbound/queue.jsonl)

```
python os/auctus/inbound/inbound.py posted li-op-write-your-day
```
