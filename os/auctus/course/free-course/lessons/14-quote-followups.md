# 14 · Quote follow-ups that get sent

**Module 5. Revenue workflows** · 10 min · Build: `drafts/followups-YYYY-MM-DD.md` · Metric: R, follow-ups sent per week

## Cold open
"A quote with no reply isn't a no. Usually nobody followed up. Here's every open quote that's gone quiet, with the dollar total at the top and a follow-up drafted for each."

## Talk track
- The prompt finds open quotes with no contact for three or more days, sorts them by dollar value and drafts a short follow-up for each.
- Every draft mentions one real detail from your notes on that job. That's what makes it read like a person and not a sequence.
- Banned: "just checking in", discounts and pressure lines. You decide on discounts. The agent doesn't.
- If the customer asked something you haven't answered, and the answer isn't in `AGENTS.md`, the draft says [ANSWER NEEDED]. That's the system working: it shows you the gap instead of inventing an answer.
- The number to track is how many follow-ups you actually send each week. Drafts that sit in a folder move nothing.

## On screen
1. Open `data/sample-quotes.csv` and point at Q-103: "asked about response SLA".
2. Run the prompt.
3. Show the dollar total at the top.
4. Show Q-103's draft with [ANSWER NEEDED] in it, then fill it in live.

## The prompt
```
Follow the instructions in prompts/quote-followups.md
```

## What you should see
Line 1 names the file used. Then a total, and drafts sorted largest first. Which quotes appear depends on today's date; the sample dates are early October.

## When it goes wrong
- **Every draft starts the same way.** Add two of your own real follow-ups to "How we write" as examples.
- **It answers the SLA question with something you never promised.** Hard rule 2. Put your actual answer in `AGENTS.md` or keep the bracket.
- **It includes lost or won quotes.** Your status values differ from "open". Edit the prompt to use your CRM's words.

## Close
Count what you send this week. Newsletter: The Bottleneck at auctussystemsops.com/newsletter. Free 20-minute call: auctussystemsops.com. Next: same-day quotes from call notes.
