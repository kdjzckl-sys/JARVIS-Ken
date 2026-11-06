# Auctus post draft

**Platform:** LinkedIn
**Date:** 2026-11-06
**CTA keyword:** WINDOW

---

A covered employer can shut a facility down, send 45 full-time people home in one week, and owe no federal WARN notice at all. The same employer can trim 18 people three times at one site inside eleven weeks and find the 60-day notice was already due before the first round went out.

Same headcount logic. 20 CFR 639.

The rule does not measure a layoff. It measures a window. Paragraph 639.5(a)(1)(ii) tells an employer to "Look ahead 90 days and behind 90 days to determine whether employment actions both taken and planned each of which separately is not of sufficient size to trigger WARN coverage will, in the aggregate for any 90-day period, reach the minimum numbers for a plant closing or a mass layoff and thus trigger the notice requirement."

Run the same 54 people through a 150-person site two ways. Three rounds of 18, four months apart: no notice owed, even though 54 clears the 50-employee line and clears 33 percent of the site. Three rounds of 18 inside eleven weeks: covered, because one 90-day window holds all 54. The headcount is identical. The spacing is the rule.

And the clock does not start when the math gets obvious. It starts earlier: "the date of the first individual termination within the statutory 30-day or 90-day period triggers the 60-day notice requirement." By the time round three reaches the minimum, notice was due about two months before round one. The famous 60 days is intact. The date it counts back from moved into the past.

Your HRIS is watching a different object. It watches one reduction-in-force event and the headcount inside it. The rule watches every employment loss at a single site across a rolling 90 days, and an employment loss is not only a termination. Under 639.3(f)(1)(iii) it includes "a reduction in hours of work of individual employees of more than 50% during each month of any 6-month period." A schedule change nobody filed as a layoff counts toward the threshold. One is an event. The other is a rolling window.

This is the check Auctus builds: an agent that reads headcount and hours changes as they post, carries the running total per site across both windows, and flags the day a window reaches the minimum. Illustrative, not a client result.

It also has to know when to stay quiet. The same paragraph says an employer "is not, however, required under section 3(d) to give notice if the employer demonstrates that the separate employment losses are the result of separate and distinct actions and causes, and are not an attempt to evade the requirements of WARN." When three rounds trace to three unrelated causes, the agent does not flag them. It files the contemporaneous reason, because that burden sits with the employer.

Then there is the deadline no tracker carries, and it is three weeks, not sixty days. Under 29 USC 2104(a)(3) the penalty of not more than $500 per day of violation, owed to the local government, "shall not apply if the employer pays to each aggrieved employee the amount for which the employer is liable to that employee within 3 weeks from the date the employer orders the shutdown or layoff." Back pay under 2104(a)(1) is capped at 60 days. The per-day penalty is the uncapped piece, and the only thing that closes it runs from the order date, not the notice date.

Comment WINDOW and I'll send the one-pager: both aggregation windows with the 54-person case worked each way, the definitions that decide whether an hours change is an employment loss, the rolling-window check an agent runs against your HRIS, and the 3-week cure line in full.
