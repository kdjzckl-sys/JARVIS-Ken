# The free 20-minute call: script

Goal: by minute 20, either a **dated Diagnostic kickoff** or an honest "not a fit". Kill condition: fewer than 2 of 10 held calls buy the Diagnostic → the free door gets reverted (2026-12-01).

This is a structure, not a monologue to read out. The prospect should talk about 70% of the time. Your old tape had 53 connects and 0 meetings, because no call ended on a named day and time. Every call here does.

Before the call, read the `qualify.py` draft in `areas/auctus/lambo/qualify/`. You already have their workflow in their own words, so start there.

## 0:00 to 2:00. Frame

"Thanks for booking. Here's how I'd use the 20 minutes: you tell me how [the workflow they wrote] runs today, I tell you honestly whether it's worth fixing, and if it is, what the next step looks like. If it isn't, I'll say so. Sound fair?"

## 2:00 to 10:00. Their workflow, in numbers

Ask, and let them answer:
1. "Walk me through the last file where [workflow] went sideways."
2. "How many files a month go through that?"
3. "Who owns it? How many hours a week does it take them?"
4. "What happens when it slips? A delayed close, a re-sign, an unhappy agent?"
5. "What have you already tried?" (expect ChatGPT. Answer: "What did you try it on?" Don't defend AI.)

Write down **files/month × hours/file**. That's the closing-leak number. Say it back: "So roughly X hours a month, about $Y at your cost. Did I get that right?"

## 10:00 to 15:00. Is it worth fixing (be honest)

- **Worth it:** name the one piece you'd automate first and what it would take off their desk. Don't promise a percentage; the Diagnostic measures that.
- **Not worth it:** "Honestly, at that volume I wouldn't spend $2,499 on this. Here's what I'd do by hand instead…" Then offer the newsletter. Ending this way counts as a good call.

## 15:00 to 20:00. The ask

"The next step is the Diagnostic. One week, $2,499, credited in full to the build if you go ahead. You get the measured version of what we just estimated, plus the instrumentation, whether or not we work together after. I've got [day] at [time] or [day] at [time] to kick it off. Which works?"

Always offer two dated slots. Never "let me know". **Slots must sit inside the Calendly window: Mon–Fri 12–5pm or Sat 3–5pm ET, at least 12 hours out** (Kenneth 2026-11-12; the 10-07 Fri/Sat-only rule is superseded). Default pair: the next two weekday afternoons at least 12 hours out, for example tomorrow at 1pm or the day after at 3pm.

## The four objections (drill these with maverick first)

| They say | Don't | Do |
|---|---|---|
| "Send me a proposal." | "Sure, I'll send it over." (fold) | "Happy to, but so I send the right one: is it [workflow A] or [B] you'd want fixed first?" Then put a 15-min review on the calendar to walk them through it. |
| "Why pay for a diagnostic?" | Drop the price or give it away. | "Because the week produces the measured number and the instrumentation, and it's credited to the build. And my first three clients get it at half: $1,250 instead of $2,499." (50% off for the first three clients, Kenneth 2026-10-18; replaces the 10-17 day-7 refund.) |
| "We tried ChatGPT." | Defend AI. | "What did you try it on?" The answer is usually a chat window with no hook into their systems, which is exactly the gap. |
| "Let me think about it / run it by my partner." | "No worries, get back to me." | "Makes sense. What would your partner need to see? Can we put 15 minutes on the calendar with both of you, say [day] at [time] this week?" (any slot inside Mon–Fri 12–5 / Sat 3–5 ET, 12h out) |

## Free work, pilots and testimonials (policy, 2026-10-16)

If they ask "can you do it free and we'll give you a testimonial":
- **A free pilot only as a disclosed pilot with a written scope.** That means one workflow, an end date, what they provide and what you deliver, all agreed by email before any work starts. Never start a build unscoped, and never "throw together a demo" for them.
- **A testimonial only with their written permission, and only for work that actually happened.** Quote them as they said it, with no edits that change the meaning. An unpaid demo or a pilot that never shipped is never "we worked together".
- Say it plainly: "I can do a scoped pilot on one workflow, in writing, so we both know what done looks like. If it works and you want to say so publicly, that's your call."

## After the call (within the hour)

- `python os/auctus/inbound/inbound.py update --firm "<firm>" --qualified yes|no` (and `--won 2499` when the Diagnostic is paid).
- lambo drafts the recap, and you send it.

## Rehearse first

Ask maverick for `rep title__free-call-warm-skeptic`, then `rep mortgage__free-call-busy-owner`. These are designed personas, not mined from tape. The scorer now picks up the four inbound objections and scores engage vs fold, and next-step still carries 25% of the weight. Aim for 2 clean reps on each before the first real call.
