$27,500 left this company's account for a vendor that never asked to change its bank information. The request came by email, got entered into the system, and nobody called the number already on file to confirm it before the payment ran.

That number, the vendor's real one, was sitting on the W-9 since the relationship started, the same number used for every call before the fraud and every call since. It never got harder to dial the week of the change than any other week. Nobody called it because confirming a banking change isn't anyone's job, it's an email that gets actioned along with the rest of the accounts-payable queue.

We built an agent that checks every incoming vendor banking-change request against the number already on file and holds the payment until a callback to that number, never the number in the email, confirms it.

Since the agent went live: $0 lost to a redirected payment. One change it held turned out legitimate, a vendor that had genuinely switched banks, confirmed on the callback within the hour and released the same day.

If your AP process updates vendor banking details straight from an email, reply BANKING and I'll send the callback-verification check and the hold logic that stops the payment before it runs.
