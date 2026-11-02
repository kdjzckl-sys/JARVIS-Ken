A ransomware crew can encrypt every server you own and never start your 30-day clock with the FTC. A bookkeeper who emails one unencrypted spreadsheet of 500 customers to the wrong address starts it that afternoon.

16 CFR 314.4(j)(1) is the clock, and the 30 days is a cap, not the deadline: you must notify "as soon as possible, and no later than 30 days after discovery of the event."

First, whether it is your clock at all. 314.2(h)(2) lists by example a tax preparation service, a property appraiser, an entity providing real estate settlement services, and a dealership that leases cars on a nonoperating basis for longer than 90 days. Each one is a financial institution under this rule, whatever the sign out front says.

What trips the clock is narrower and stranger than "we got breached." A notification event under 314.2(m) is "acquisition of unencrypted customer information without the authorization of the individual to which the information pertains," and encrypted data counts as unencrypted only "if the encryption key was accessed by an unauthorized person." That is why the ransomware case can miss entirely and the misdirected email lands.

The same definition flips the burden your incident process assumes. "Unauthorized acquisition will be presumed to include unauthorized access to unencrypted customer information unless you have reliable evidence showing that there has not been, or could not reasonably have been, unauthorized acquisition." Your security review asks whether data left the building. The rule asks whether you can prove it did not.

The clock may also have started before your incident team was called. Under (j)(2), the event is discovered "as of the first day on which such event is known to you," and you are deemed to know it when it is "known to any person, other than the person committing the breach, who is your employee, officer, or other agent." Thursday night's help-desk ticket is knowledge. Monday's kickoff call is not the start.

Your system ranks severity and confirmed exfiltration. The rule keys on encryption state and the hour one employee first knew. Two different objects.

This is the kind of check we build agents to run: read every security ticket, vendor notice and access log against 314.2(m), open a candidate 30-day clock when the record describes access to customer information that was not encrypted or whose key was touched, and timestamp it from the first employee who knew rather than from the day the incident got escalated.

Illustrative: say the check reads a quarter of tickets and opens two candidate clocks. It stays silent on the stolen laptop with full-disk encryption and no sign the key was reached, because the rule treats that data as unencrypted only if the key was accessed.

One more line before you decide this is not your problem. 314.6 does carve out small firms, and it names exactly what it carves: "Section 314.4(b)(1), (d)(2), (h), and (i) do not apply to financial institutions that maintain customer information concerning fewer than five thousand consumers." (j) is not on that list. Under five thousand consumers buys you out of the written risk assessment, the continuous monitoring, the incident response plan and the annual report to your board. It does not buy you out of the 30-day notice.

Reply UNENCRYPTED and I will send the trigger map: the two definitions that decide whether an event is reportable, the notice rule that starts the clock, and the four sections the small-firm exception actually covers. One page, no call.
