# LinkedIn (personal profile): "Write your Tuesday down"

DRAFT ONLY. Kenneth posts by hand from his personal profile, or JARVIS posts it through Chrome on Kenneth's session **only after Kenneth says go that morning**. Nothing schedules or publishes.

- **Asset id:** `li-op-write-your-day`
- **Post day:** **Fri 2026-10-23, 07:30 ET.** Re-dated 10-22 by TORQUE (was Tue 10-20; originally Sat 10-31, and the filename keeps that old date so existing references still resolve). It goes out the morning after the free-calls post (`li-op-free-calls-fri-sat`, live 10-22). That makes it the second call-CTA post in two days, so the copy sells the exercise and the call is only the last line.
- **CTA: call only.** The "Comment TUESDAY" keyword close is RETIRED for this run. `/tuesday-test` still 404s on production (rechecked 2026-10-22 16:36 ET; the page exists only on the unpushed site branch `feat/grey-blue-landing`). The draft's own rule says that on a 404 it falls back to the call-only close. The call link sits **in the post body**, because the browser path can't pin a first comment.
- **Audience:** owners and ops leads at small firms, any industry
- **Source:** os/auctus/course/APPLY-TO-AUCTUS.md §3 and course lessons 01/04. No client claims, no numbers that need a source.
- **Slots behind the link (Calendly, read 10-22):** Fri 10-23 shows 8:00-10:00, 12:00, 12:30 and 5:30-6:30, but anything inside the minimum-notice window won't be bookable by the time the post is read. Sat 10-24 shows 10:30-4:30. The copy says "today and tomorrow", so it doesn't promise a time Calendly might hide.
- **Attribution:** `utm_campaign=li-op-write-your-day`, unchanged.

### POST (paste this)

Try this before you buy any AI tool.

Write down last Tuesday, step by step. Not "handled admin". The actual steps. Opened the inbox. Copied the new inquiry into the spreadsheet. Looked up whether they'd called before. Sent the same three-paragraph reply you sent on Monday.

Keep going until you can see the pattern.

Put a mark next to every step where you moved information from one place to another without deciding anything. Those are the ones software can take. The steps where you made a judgment call stay with you.

Then count the marks and multiply by how often they happen in a week. That number is what you are actually shopping for. Not "AI". Hours back, on steps you can name.

If you'd rather do it out loud, bring last Tuesday to a free 20-minute call. I have slots today and tomorrow: https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=linkedin-personal&utm_medium=post&utm_campaign=li-op-write-your-day

### NO FIRST COMMENT, NO KEYWORD DMs

The link is in the body. If `/tuesday-test` goes live later, the keyword version (comment TUESDAY → DM the one-pager with `utm_campaign=course-tuesday-test`) can run as a separate post. Don't edit this one after it's live.

Anyone who comments or DMs about it is a lead. Log it (`inbound.py log --channel linkedin-personal --firm "<firm>" --asset li-op-write-your-day --how "<what they said>"`) and lambo owns the thread from there.

### LOG RIGHT AFTER POSTING (one command; the post is pre-queued in os/auctus/inbound/queue.jsonl)

```
python os/auctus/inbound/inbound.py posted li-op-write-your-day
```
