# The Bottleneck, Issue 08 "The 12%": email CTA swap for Tue 2026-10-20

> **SUPERSEDED 2026-10-22. Don't send from this file.** NAR's September 2026 RCI (published 10-13) moved the figures to 16% delayed, 5% of delayed = appraisal, and one in six. The send-ready version is `os/auctus/inbound/posts/2026-10-22-nl-08-september-rci-email.md`.

DRAFT ONLY. The email to the 176-address list stays a manual send by Kenneth (areas/auctus/newsletter/README.md). Nothing here touches a mailbox.

- **Asset id:** `nl-08-the-12-percent-email`
- **Send:** Tue 2026-10-20, 07:00 ET, after ship-tuesday has made the issue page live (check: `curl -s https://auctussystemsops.com/newsletter/the-12-percent | grep robots` shows `index, follow`).
- **What changes:** only the closing block of the COLD email, and the price line in the WARM/HOT swap. The body, subject lines and sources in `areas/auctus/newsletter/2026-10-20-issue-08-the-twelve-percent.md` stay exactly as written. That file is outside TORQUE's walls, so paste this over the old close at send time rather than editing the source.
- **Why:** the old close says "No call, no pitch." This week the only KPI is free calls booked for Fri 10-23 / Sat 10-24. The new close keeps the reply (the lowest-friction door, and the issue's promise) and adds the call as the same ask said out loud. It's one ask with two ways to answer it, not two offers. The newsletter README's "one CTA" rule is bent on purpose here; say so if the rule matters more to you than the week.
- **Price rule (Kenneth 10-17):** no price in public copy. The warm swap's "$2,500 fixed" line is cut below.
- **Also before sending (the issue's own rule):** re-pull the RCI. On 10-17 a search found no August or September 2026 edition indexed; check nar.realtor's RCI page once more Monday night. If a newer edition is out, the issue, the LinkedIn post and this email all move together.

### COLD EMAIL: replace everything from "**Reply with your two.**" through the signature with this

**Reply with your two.** Just the two most common causes, one line each. I read every reply, and I'll tell you honestly which of the two is worth building a process around and which to leave alone. Usually one of them isn't worth touching.

If you'd rather go through them out loud, I'm keeping this Friday and Saturday open for 20-minute calls. Bring the two and we'll sort them on the call: https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=newsletter&utm_medium=email&utm_campaign=nl-08-the-12-percent-email

Kenneth Lionel
Auctus Systems & Ops · (917) 703-1115
auctussystemsops.com

P.S. The full issue, with NAR's table: https://auctussystemsops.com/newsletter/the-12-percent?utm_source=newsletter&utm_medium=email&utm_campaign=nl-08-the-12-percent-email

### WARM / HOT SWAP: replace the closing block with this (price removed)

> You know your two already. Send them back, a line apiece, and you'll get my straight read on which deserves a process and which you can ignore.
>
> Or take 20 minutes with me this Friday or Saturday and we'll go through them together: https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=newsletter&utm_medium=email&utm_campaign=nl-08-the-12-percent-email
>
> Kenneth

### REPLIES

Every reply is a lead and lambo owns it (charter rule 3). Kenneth answers each one personally within 48 hours, which means by Thu 10-22, so a reply can still turn into a Fri/Sat slot. The issue promises an honest read on each pair. Give the read first and offer the slot second, never instead of the read.

### LOG RIGHT AFTER SENDING

```
python os/auctus/inbound/inbound.py posted nl-08-the-12-percent-email
```
