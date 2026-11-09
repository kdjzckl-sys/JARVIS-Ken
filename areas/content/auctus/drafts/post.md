# Auctus post draft

**Platform:** LinkedIn
**Date:** 2026-11-09
**CTA keyword:** LATER

---

A twenty-year employee walks out on a Friday and you can legally shred their I-9 twelve months later. A seasonal hire who lasted nine days puts a file in your cabinet until 2029.

8 CFR 274a.2(b)(2)(i)(A). One sentence, and it is not about tenure.

The text: an employer must retain the form "three years after the date of the hire or one year after the date the individual's employment is terminated, whichever is later." Everyone remembers "three years." Three years is the floor, not the answer. The answer is a max() over two dates, computed per person.

Run it twice with identical inputs, changing only the variable the rule measures.

Two warehouse workers, both hired February 2, 2026. Same job, same packet, same signature on the same day. Worker A quits March 13, 2026 - six weeks in. Worker B stays and leaves March 13, 2031 - five years in.

Worker A: one year after termination is March 13, 2027. Three years after hire is February 2, 2029. Later wins. You hold a file on a six-week employee until February 2029, which is twenty-two months after the date most retention schedules would have purged it.

Worker B: three years after hire was February 2, 2029, two years before they left. One year after termination is March 13, 2032. Later wins.

Same hire date. Same form. Destruction dates three years and five weeks apart. The exit date is the rule.

Now the other clock, and its exclusion. Under (b)(1)(ii) an employer "must within three business days of the hire" physically examine the documents and complete section 2. The paragraph opens by excluding itself: "Except as provided in paragraph (b)(1)(viii) of this section."

Run one fact pattern through that exclusion twice. Same employee, same badge going live again, same payroll reactivation. Round one: laid off in July, called back in November with nothing promised in between. That is a hire - documents examined and section 2 completed inside three business days. Round two: a seasonal employee on a scheduled winter furlough with a return date on the calendar. No clock at all, because (b)(1)(viii) says "an employer will not be deemed to have hired an individual for employment if the individual is continuing in his or her employment and has a reasonable expectation of employment at all times." The rehire event in your HRIS is identical. The expectation of employment is the rule.

And the three days are not always three days. Paragraph (b)(1)(iii): an employer who hires someone "for a duration of less than three business days must comply ... at the time of the hire." The same paragraph removes the workaround your onboarding flow leans on: "An employer may not accept a receipt ... in lieu of the required document if the employment is for less than three business days." A two-day temp has zero days of grace and no receipt path.

Your system is watching a different object. It watches a status field flipping to terminated, and a tenure number. The rule computes two dates per person and keeps the later one, and before that it asks whether a hire legally occurred at all.

Illustrative, not a client result: the check Auctus builds reads hire, furlough, rehire and termination events as they post, computes both retention dates per person and holds the file until the later one, and stays silent where the regulation says there is no trigger - a furloughed seasonal worker with a scheduled return is not a new hire under (b)(1)(viii), so no new form and no three-day clock. It flags the receipt as unusable only on engagements under three business days, per (b)(1)(iii).

Then the one most calendars miss, because it is not a filing deadline. Rehires: under (c)(2), retention for a previously employed individual runs "three years commencing from the date of the initial execution of the Form I-9 or one year after the individual's employment is terminated, whichever is later." Re-paper a returning employee and the new form is not the clock. The original execution date still is.

And the deadline that is handed to you instead of scheduled by you. Paragraph (b)(2)(ii): you "shall be provided with at least three business days notice prior to an inspection of Forms I-9." That is the whole runway. The same paragraph makes the runway itself the exposure: "Any refusal or delay in presentation of the Forms I-9 for inspection is a violation of the retention requirements as set forth in section 274A(b)(3) of the Act." Not a finding about a form. A violation for being slow.

Comment LATER and I'll send the one-pager: both retention clocks with the February 2029 and March 2032 cases worked each way, the continuing-employment exclusion that cancels a rehire clock, the under-three-day rule that cancels the receipt, and the inspection-notice language in full.
