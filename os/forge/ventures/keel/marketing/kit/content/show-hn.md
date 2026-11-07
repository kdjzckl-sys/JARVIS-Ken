# Hacker News (Show HN) draft

**NOT BEFORE THE BETA IS LIVE.** Strategy: not before Google verification + CASA lifts the 100-tester cap.

- **Slop score (body):** 0.0 clean, 185 words
- **File:** `content/show-hn.txt`

- **Title** (73 of 80 characters): Show HN: Keel, drafts Gmail replies from a read-only grant and can't send

## Body

> Keel reads Gmail and Google Calendar, drafts the replies and shows the loops you left open. It can't send. You press send, in Gmail.
>
> The Google grant is openid, email, gmail.readonly and calendar.readonly. If a token comes back with any other scope, Keel revokes it and refuses it, so it can't send, forward, label or delete. The address for a reply comes from the thread's own headers, and Keel never picks who a reply goes to.
>
> It keeps one page of what it learned about you, each fact with its source, and you can delete any line. Mail bodies are gone within 24 hours.
>
> Read-only has costs. Nothing shows up in your Gmail drafts on its own, a long draft becomes a Copy button, and it works with Gmail and Google Calendar only.
>
> [[fill: access status: how many named testers Google allows, and whether connections still end after 7 days]]
>
> I'm a college freshman building this alongside an AI ops consultancy. I'd like to hear where you think the read-only line is wrong, and what you check before you connect any tool to your inbox.

- Grant, refusal, recipient and retention: BRAND.md claims table rows 1, 2, 4, 5.
- Costs: ANGLE-2026-11-06.md sections 0 and 2.
- HN asks that Show HN be something people can try: https://news.ycombinator.com/showhn.html (undated page). UNSOURCED for this run: not fetched today, so re-read the rules before posting.
