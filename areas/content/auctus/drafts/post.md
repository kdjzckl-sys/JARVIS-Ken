# Auctus post draft

**Platform:** LinkedIn
**Date:** 2026-11-10
**CTA keyword:** BOXES

---

A $240,000 rent payment to your landlord's LLC is not due to the IRS until March 31. An $800 check to the freelancer who rebuilt your website is due January 31. Fifty-nine extra days for the payment three hundred times the size.

26 CFR 1.6041-6. Two sentences, and neither one looks at the amount.

Paragraph (a) excludes itself in its first four words - "Except as provided in paragraph (b) of this section" - and then sets the date everyone has in their head: these returns "shall be filed on or before February 28 (March 31 if filed electronically) of the following year." Paragraph (b) is one sentence long. "Returns made on Form 1099 reporting nonemployee compensation shall be filed on or before January 31 of the year following the calendar year to which such returns relate."

Your AP system sorts by vendor and by dollar amount. The rule sorts by what the money was for.

Run the same inputs through it twice and change only that.

$9,500, paid in the same calendar year, to a payee that is a corporation either way.

Round one: $9,500 to a supply company that happens to be an Inc., for materials. No information return at all. Section 1.6041-3 exempts "payments of bills for merchandise" under (c), and (p)(1) exempts a corporate payee outright.

Round two: $9,500 to a law firm that is also a P.C., for legal work. Reportable - because (p)(1) carves a hole in its own exemption: "except with respect to payments made to a corporation after December 31, 1997 for attorneys' fees, and except a corporation engaged in providing medical and health care services." That payment is nonemployee compensation, so paragraph (b) governs, and the date is January 31.

Same entity type. Same amount. One generates nothing; the other is due two months earlier than the date your tracker is tuned to. "We don't 1099 corporations" is a rule with two named holes in the text.

Then the workaround gets removed. Form 8809 buys an automatic 30-day extension, and 1.6081-8(a)(1) lists what it covers. Read the table entry: "Form 1099 series (except forms reporting nonemployee compensation)." The one form with the earliest deadline is the one cut out of the automatic path. Under (b), a filer of a form reporting nonemployee compensation "may only request one non-automatic 30-day extension," which under (c)(2) means indicating "at least one of the criteria set forth in the forms, instructions, or other guidance" and signing the application "under penalties of perjury." No button. A request, on the record, that can be denied.

Now the threshold, which moved the other way from how most people remember it. The number in everyone's memory is 250. The text of 301.6011-2(c)(1): "No person is required to file information returns electronically in a calendar year unless the person is required to file at least 10 returns during that calendar year." And (c)(4)(i) aggregates: all the covered returns "required to be filed during the calendar year are counted in the aggregate."

Worked: six Forms 1099-NEC and three Forms 1099-MISC is nine. Paper is still legal. Hire one part-time employee in December and the Form W-2 is the tenth return, and now all ten must be filed electronically - the NECs and the MISCs included. The W-2 is not a 1099 and it still counts, because (c)(4)(i) aggregates the returns in (b)(1) and (b)(2), and (b)(2) is the W-2 series. One hire, nine returns that were compliant on paper, and a filing-medium violation under (f), where a paper return filed when electronic was required means "the person is deemed to have failed to file the return."

Illustrative, not a client result: the check Auctus builds reads the AP ledger by what each payment was for rather than by payee type, assigns the due date paragraph (a) or (b) actually produces, counts the aggregate covered-return volume against ten before the year closes, and stays silent where the regulation says no return exists - a merchandise invoice from a corporate supplier is exempt under 1.6041-3(c) and (p)(1), so it never reaches the list at all.

Two more obligations that a calendar tuned to the famous dates loses.

First, the extension you did get does nothing downstream. 1.6081-8(e): "An extension of time to file an information return under this section does not extend the time for furnishing a statement to the person with respect to whom the information is required to be reported." Filing and furnishing are two deadlines, and only one of them moved.

Second, a deadline that moves later, which is the kind no tracker is built to expect. Payments to attorneys run under 1.6045-5, and (a)(3)(ii)(B) says "any statement that otherwise must be furnished on or before January 31 must be furnished on or before February 15 if it is furnished in the consolidated reporting statement." A system hard-coded to January 31 flags the compliant case as late. And the trigger itself is wider than the invoice file: (a)(1) reaches payments "aggregating $600 or more during a calendar year to an attorney in connection with legal services (whether or not the services are performed for the payor)." The lawyer on the other side of a settlement is in scope, and (a)(1)(ii) says that holds "whether or not ... other information returns are required with respect to some or all of a payment."

Comment BOXES and I'll send the one-pager: both due dates with the (a)/(b) self-exclusion quoted, the $9,500 corporate-payee case worked each way, the Form 8809 table language that cuts nonemployee compensation out of the automatic extension, the nine-to-ten aggregation worked with a single W-2, and the February 15 consolidated-statement sentence in full.
