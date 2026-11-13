# Auctus post draft

**Platform:** LinkedIn
**Date:** 2026-11-13
**CTA keyword:** DISPOSABLE

---

A $50,000 consumer judgment against your warehouse lead reaches 25% of her paycheck and not a dollar more. A $400 support order against the person beside her reaches 65% of his.

15 U.S.C. 1673. The size of the debt is not the variable.

Start with which way the rule points. The cap is not on the debt. It is on the week's paycheck, and it is a lesser-of test — two numbers, take the smaller. 1673(a): "the maximum part of the aggregate disposable earnings of an individual for any workweek which is subjected to garnishment may not exceed (1) 25 per centum of his disposable earnings for that week, or (2) the amount by which his disposable earnings for that week exceed thirty times the Federal minimum hourly wage prescribed by section 206(a)(1) of title 29 in effect at the time the earnings are payable, whichever is less."

The famous number is 25%. The second clause is the one that decides most low-wage weeks, and it runs the other direction. The minimum wage in 206(a)(1)(C) is "$7.25 an hour", so thirty times it is $217.50 a week.

Take a week with $260 of disposable earnings. Clause (1) gives $65. Clause (2) gives $260 minus $217.50, or $42.50. Whichever is less. The answer is $42.50, and a system holding the 25% rule withheld $22.50 too much. Drop the same week to $217.50 and clause (2) produces $0 — against a $50,000 judgment, zero is the correct withholding, because the rule measures the paycheck and not the claim.

Now run one fact pattern through the definition twice.

$1,000 of gross earnings for the week. One garnishment order. Hold the amounts required by law to be withheld at $200 in both rounds, so the only thing moving is the kind of deduction.

Round one: she also defers $150 into the 401(k) and pays a $100 health premium. Payroll's net pay field reads $550. Twenty-five percent of that is $137.50.

Round two: identical gross, identical order, no voluntary deductions. Net pay reads $800. Twenty-five percent is $200.

Both rounds are the same under the statute, and neither equals $137.50. 1672(b): "The term 'disposable earnings' means that part of the earnings of any individual remaining after the deduction from those earnings of any amounts required by law to be withheld." A 401(k) deferral is not required by law to be withheld. Neither is a health premium. Disposable earnings are $800 in round one and $800 in round two. Clause (1) gives $200; clause (2) gives $582.50; the lesser is $200.

Same gross. Same order. Same week. The deduction's legal status is the rule.

Round one under-withheld by $62.50. A system that garnishes off gross instead makes the mirror error and withholds $250, over the cap — and 1673(c) is the sentence that keeps the order from curing it: "No court of the United States or any State, and no State (or officer or agency thereof), may make, execute, or enforce any order or process in violation of this section."

Your payroll system garnishes off net pay. The statute garnishes off a number your payroll system does not compute.

Next, the rule's own self-exclusion, because a single 25% rule is the wrong instrument more often than it is the right one. 1673(a) opens "Except as provided in subsection (b) and in section 1675 of this title". Then 1673(b)(1) says the restrictions of subsection (a) "do not apply in the case of" (A) "any order for the support of any person issued by a court of competent jurisdiction or in accordance with an administrative procedure, which is established by State law, which affords substantial due process, and which is subject to judicial review," (B) "any order of any court of the United States having jurisdiction over cases under chapter 13 of title 11," and (C) "any debt due for any State or Federal tax."

Support orders get their own ceiling in (b)(2): "50 per centum of such individual's disposable earnings for that week" where the employee supports another spouse or dependent child, "60 per centum" where he does not — and then the window that moves both: "the 50 per centum specified in clause (A) shall be deemed to be 55 per centum and the 60 per centum specified in clause (B) shall be deemed to be 65 per centum, if and to the extent that such earnings are subject to garnishment to enforce a support order with respect to a period which is prior to the twelve-week period which ends with the beginning of such workweek." That twelve-week line is the whole hook. The $400 order takes 65% because of arrears older than twelve weeks, not because of its size.

The usual workaround is to make the employee the problem and let them go. 1674(a) removes it in one sentence: "No employer may discharge any employee by reason of the fact that his earnings have been subjected to garnishment for any one indebtedness." Read the last three words. The sentence protects one indebtedness, not the employee — federal protection under this section does not reach the second creditor. Most people have it filed as a flat prohibition, and it is not one. 1674(b) prices the first: "Whoever willfully violates subsection (a) of this section shall be fined not more than $1,000, or imprisoned not more than one year, or both." Federal law stops there; whatever your state adds sits on top of this, not inside it.

Illustrative, not a client result: the check Auctus builds reads the active orders against the payroll register, rebuilds disposable earnings from gross minus only the withholding the law requires per 1672(b), runs the lesser-of test in 1673(a) against the $217.50 floor every week rather than once at setup, and switches instrument when the order is one 1673(b)(1) names.

It also stays quiet where the regulation says nothing is owed. A week where disposable earnings land at or below $217.50 produces no garnishable amount under clause (2) however large the judgment, so that week never reaches the list. A state tax levy never reaches it either, because 1673(b)(1)(C) takes that debt out of this cap entirely — flagging it against the 25% rule would be the error, not the catch.

Two things a garnishment setup tuned to the active hourly payroll drops.

First, the register it never opens. 1672(a): "The term 'earnings' means compensation paid or payable for personal services, whether denominated as wages, salary, commission, bonus, or otherwise, and includes periodic payments pursuant to a pension or retirement program." A retiree's periodic pension payment is earnings under this subchapter. The garnishment configuration lives in the active-employee payroll cycle, and the pension register is a different file on a different calendar.

Second, the same sentence catches the commission and bonus runs — "whether denominated as wages, salary, commission, bonus, or otherwise" — which is usually a separate off-cycle payroll that was set up to pay a figure, not to apply a withholding order against it.

Illustrative arithmetic off that same method, not a client figure: 40 people carrying active orders at the $62.50 weekly gap worked above is $2,500 a week, or $32,500 across a thirteen-week quarter, on orders your register already shows as satisfied.

Comment DISPOSABLE and I'll send the one-pager: the 1672(b) disposable-earnings sentence in full, the 1673(a) lesser-of text with both clauses and the "whichever is less" phrase, the $1,000 gross week worked both ways at $137.50 and $200, the $260 week where $42.50 beats 25%, the 1673(b)(2) twelve-week sentence, and the 1674(a) "any one indebtedness" sentence.
