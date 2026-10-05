# 2026-10-05: The S&T Outlook backup may auto-send

**Decided by:** Kenneth, directly (2026-10-05, in session). He didn't convene `/board`; it's his call to make, and this file records it. Same form as `2026-09-28-auctus-email-auto-send.md`.
**Supersedes:** the "drafts only, Kenneth sends by hand" rule, **for the S&T lane's SHU Outlook backup only.** Everything else is unchanged: Gmail stays draft-only for S&T, Auctus keeps its own 09-28 path, and E-Club and every other lane stay manual.

## The call

When kenneth.lionel73@gmail.com can't send an S&T email, the email fails over to the SHU Outlook mailbox and **sends from there with no click from Kenneth.** That covers a sending-limit error as well as a transport fault. The backup mailbox is kenneth.lionel@student.shu.edu (UPN lionelke@shu.edu).

Kenneth's words, in order: *"let gpt handle emails, it should be able to route emails to my outlook account and send them if a limit has been hit on my account"* → *"I want the outlook back up for S&T outreach only"* → *"lets change the rule where we can automate it, no this is only for the S&T back up."* Given three options, he picked "Outlook backup auto-sends" over "both mailboxes auto-send" and "Outlook backup drafts only."

## Why

On 2026-10-05, about 60 scheduled S&T and E-Club emails went out from Gmail in hourly waves. 31 hit "You have reached a limit for sending mail" and 9 were rejected by Google. The account was throttled for everything, including a personal email. With S&T recruiting in season, Kenneth wants a second mailbox that keeps outreach moving when the first one stalls.

## The risk he accepted, stated so it isn't lost

JARVIS argued against failing over on a *limit* error specifically. The 10-05 limit was Google's anti-spam throttle, not a quota. Sending the same pattern (cold, templated, partly guessed addresses, in bursts) from SHU puts it in front of Exchange Online Protection. EOP restricts accounts it judges to be sending outbound spam, and a restricted SHU account can't send to recruiters or career services either. SHU's acceptable-use policy also applies to a student account. Kenneth heard this and decided to proceed. The guardrails below exist because of that risk; they aren't style.

## What still binds

- **S&T lane only.** `mailroute.py` fails closed on any other lane. Auctus can never send from a university account.
- **Verified addresses only.** A pattern-tier (guessed) address never reaches the Outlook lane. On 10-05, all 9 Google rejections and the 1 "address not found" were pattern addresses, and so were 23 of that day's S&T sends.
- **A daily cap of 15 on SHU sends**, counted from the receipts, separate from Gmail.
- **Human pacing:** weekdays 09:00–16:00 ET, at least 20 minutes between sends, at irregular minutes. Never a burst.
- **The gate still runs:** `os/career/outreach/gate.py`, the same as the Gmail path. A message that doesn't clear the gate doesn't send from either mailbox.
- **One ledger, no double first touch.** A contact that Gmail already emailed is never cold-emailed again from SHU. Every send writes a CLICKING-style receipt before the click and reconciles against the Sent folder afterward (the 09-28 send_cdp pattern).
- **Hard stop:** any NDR, or any Microsoft notice about restricted sending, drops a KILLSWITCH and stops the lane until Kenneth clears it.
- **No third-party model** drafts or reads these messages. Contact data is Class A (§8).
- **Ultron audits the send path before the first live send** (§6), as with send_cdp on 09-28. The permission rule that lets the fleet run it is added only after that audit, and it names the one script.

## Kill condition

Any Microsoft or SHU restriction or warning on the account; or a bounce rate above 5% over the first 40 SHU sends; or 0 replies after 60 SHU sends to verified addresses. Any of these reverts the lane to drafts only.

**Kill check:** 2026-11-05
