# Auctus post draft

**Platform:** LinkedIn
**Date:** 2026-11-15
**CTA keyword:** SERVICE

---

An employee who never works a single 30-hour week can be a full-time employee you owe coverage to for the month. A 31-hour-a-week employee can finish the same month not full-time at all. Neither answer is in your timekeeping system.

26 CFR 54.4980H-1(a)(21) and (a)(24). The hours your payroll system counts and the hours the rule counts are two different objects.

Start with which way the rule points. The famous number is 30 hours a week. The rule does not measure weeks. 54.4980H-1(a)(21): "Full-time employee means, with respect to a calendar month, an employee who is employed on average at least 30 hours of service per week with an employer," and the same paragraph fixes the unit of measurement: "130 hours of service in a calendar month is treated as the monthly equivalent of at least 30 hours of service per week."

A month is not four weeks. Take an employee at 31 hours a week across four weekly pay periods in one calendar month. That is 124 hours. Under 130. A system holding the 30-hour rule flags her as full-time for that month and the regulation does not, because the test is 130 hours in the month and not 30 hours in any week of it.

Now run one fact pattern through the definition twice, changing only the thing the rule actually measures.

Same employee. Same calendar month, four weekly pay periods. Hours at the clock: 29 a week, 116 for the month, in both rounds. One employer, one schedule, no overtime.

Round one: she is paid for 16 hours of jury duty and an 8-hour paid holiday. Your timekeeping report still reads 116 hours worked.

Round two: identical 116 hours worked, and the same 24 hours of absence are unpaid personal leave.

Round one is 140 hours of service and she is a full-time employee for that month. Round two is 116 and she is not. 54.4980H-1(a)(24): "Hours of service means each hour for which an employee is paid, or entitled to payment, for the performance of duties for the employer, and each hour for which an employee is paid, or entitled to payment by the employer for a period of time during which no duties are performed due to vacation, holiday, illness, incapacity (including disability), layoff, jury duty, military duty or leave of absence."

The hours worked are identical. What the employer paid for is the rule.

Round one clears 130 by 10 hours. Round two misses it by 14. The 24 hours that decide it sit in an absence-management module, not in the hours-worked field the coverage logic reads.

The regulation also carries its own self-exclusion, which is what keeps a blunt hours report from over-flagging. The same definition in (a)(24) excludes hours of service as a bona fide volunteer, hours in a Federal Work-Study Program position, and hours of service to the extent the compensation is income from sources outside the United States. Those hours are paid and they are not hours of service here. A check that counts every paid hour is wrong in the other direction.

Next, whether the rule reaches you at all, because that threshold runs on a different arithmetic than the one it gates.

4980H(c)(2)(A) defines an applicable large employer as "an employer who employed an average of at least 50 full-time employees on business days during the preceding calendar year." The part most headcounts miss is the next subparagraph. 4980H(c)(2)(E) says that solely for the threshold, an employer counts, in addition to its full-time employees, "a number of full-time employees determined by dividing the aggregate number of hours of service of employees who are not full-time employees for the month by 120," and 54.4980H-2(b)(3) caps each one of them at "not more than 120 hours of service for any employee" in that aggregate.

Illustrative, so the arithmetic is checkable: 44 full-time employees and 26 part-timers at 128 hours each. Not one of those 26 is a full-time employee, because 128 is under 130. Each is capped at 120 in the aggregate, so they contribute 3,120 divided by 120, which is 26. The count for the threshold is 70.

An employee at 128 hours is not a full-time employee under (a)(21) and counts as a whole full-time employee under (c)(2)(E). Both sentences are in the same statute, and a headcount report cannot be right about both.

Then the case where the same rule produces zero. 4980H(c)(2)(B) takes the employer out entirely where "the employer's workforce exceeds 50 full-time employees for 120 days or fewer during the preceding calendar year" and "the employees in excess of 50 employed during such 120-day period were seasonal workers." Illustrative: 42 year-round employees plus 30 seasonal workers for 118 days peaks the workforce at 72, and the employer is not an applicable large employer. The assessable payment for that year is zero no matter how many months coverage was never offered. Run the same 30 seasonal workers 121 days and the exception is gone. The headcount is identical. The spacing is the rule.

That is also where the exposure stops being abstract. 4980H(a) is not priced on the people who went to the exchange. It triggers when at least one full-time employee "has been certified to the employer as having received an applicable premium tax credit or cost-sharing reduction," and then 4980H(c)(2)(D)(i) says the number of full-time employees "shall be reduced by 30" and the payment is computed on the rest.

Illustrative, on the statutory base amounts in 4980H(c)(1) and 4980H(b)(1) before the annual indexing the IRS publishes, which is what a real calculation has to use: at 70 full-time employees, the subsection (a) payment runs on 70 minus 30, so 40 employees at the $2,000 statutory figure is $80,000 for a full year, assessed at one twelfth a month. Three employees on subsidies at the $3,000 statutory figure under subsection (b) is $9,000. The intuition that the cost scales with the number of people who went to the exchange is off by a factor of about nine in that direction, and one certification is what opens it.

One more sentence most systems have filed wrong. Full-time status for a measurement period locks into the stability period that follows it under 54.4980H-3. Cutting an employee's hours in March does not change what is owed for the stability period already determined. The lever your operators reach for first moves a number that has already been measured.

Illustrative, not a client result: the check Auctus builds reads hours of service rather than hours worked, pulling paid leave, holiday, jury and military duty out of the absence system and adding them to the clock hours, tests each employee against 130 per calendar month instead of 30 per week, runs the (c)(2)(E) aggregate with the 120-hour cap every month rather than once at setup, and separates the threshold count from the coverage-owed count because the statute does.

It also stays quiet where the regulation says nothing is owed. An employee landing at 128 hours of service in the month never reaches the list, because (a)(21) measures 130 and not "close to full-time." Hours logged as a bona fide volunteer or in a work-study position never reach it either, since (a)(24) excludes them by name. And an employer inside the (c)(2)(B) seasonal exception produces no flags at all, because flagging unoffered months against a threshold that does not apply would be the error, not the catch.

Two registers a setup tuned to the active hourly schedule never opens.

First, the employees with no hours recorded. Commission-only, piece-rate and salaried exempt staff still have hours of service, and 54.4980H-3 requires the employer to credit them by a reasonable method, including a days-worked or weeks-worked equivalency. A coverage test that reads the timekeeping export sees a blank where the regulation sees 40 hours a week.

Second, the paid-but-not-working hours that live outside payroll entirely. Military leave, long-term illness and layoff weeks are named in (a)(24), and they are usually administered in a benefits or leave system on a different calendar than the payroll cycle the coverage logic was wired into.

Illustrative arithmetic off that same method, not a client figure: at 40 full-time employees past the reduction in 4980H(c)(2)(D)(i), the $2,000 statutory base is about $166 per employee per month, so a single month in which coverage was not offered carries roughly $6,666 before indexing, on a population your own hours report shows as part-time.

Comment SERVICE and I will send the one-pager: the (a)(21) full-time-employee sentence with the 130-hour monthly-equivalent line, the (a)(24) hours-of-service sentence in full with its vacation, holiday, illness, jury-duty and military-duty list, the 116-hour month worked both ways at 140 and 116, the 31-hour week that comes to 124, the 44-plus-26 threshold count that reaches 70, the (c)(2)(B) 120-day seasonal sentence, and the (c)(2)(D)(i) "reduced by 30" sentence.
