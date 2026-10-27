# Auctus email: kill condition tripped, 71% hard bounce (2026-10-27)

**Found by:** `bin/outbound/auctus_mail_triage.py`, the first read ever of kenneth@auctussystemsops.com (30 days, 16 inbound threads), at 16:31 ET.
**Action taken (TORQUE):** `bin/outbound/KILLSWITCH` written per decisions/2026-09-28: "hard-bounce rate above 3% ... puts KILLSWITCH down and the lane goes back to drafts." The 5 addresses went to suppression.txt with 5 `note` rows in lambo's log.csv. The second-touch paste sheet is marked STOP.

## The numbers
7 emails have ever gone out (10-20). 5 bounced. 0 replies.

| Lead | Address | Gmail said | Role box? |
|---|---|---|---|
| Hauss & Dwell | info@haussdwell.com | Address not found (10-20) | yes |
| Engel & Volkers Hoboken/JC | lisa.troyano@evrealestate.com | Address not found (10-20) | no |
| Hudson Digs | hiring@hudsondigsrealty.com | Address not found (10-20) | yes |
| Costanza | info@costanzarealtors.com | Address not found (10-20) | yes |
| EXIT Urban Living | success@joinexitrealtyurbanliving.com | Message not delivered (10-23, delayed) | yes |
| DeFino | adamdefino201@gmail.com | delivered | no |
| Mid-Realty | jarlynnhyde@midrealty.com | delivered | no |

Nobody saw this for a week for two reasons. Reconcile only checks the Sent folder, and Sent shows a bounced message as sent. And until today nothing read the inbox.

## Root cause
The gate's "verified" means **provenance**, not **deliverability**:
- `send_gate.load_verified_recipients` accepts an address when dyno's routing record (areas/auctus/bmw/outbound.json) says `checks.email == "pass"` and the address is the lead's `channels.email`.
- All 5 dead addresses carry `email: pass` with **no evidence field**.
- dyno's own spec (.claude/agents/dyno.md) says the email check is "valid MX, not catch-all-only, not a role/abuse address, not a known bounce". Yet 4 of the 5 dead addresses are role mailboxes and passed.
- Nothing anywhere tests whether the mailbox exists (an SMTP RCPT check or a verifier API). MX only proves the domain takes mail.

**What's exposed:** 29 of the 68 queued follow-ups are role mailboxes, and 43 more sit in w43-fresh. Run the same pipeline over 61 more sends and expect dozens of hard bounces. On a 3-week-old Workspace domain, that's how Google throttles or suspends the sender, and it takes kenneth@auctussystemsops.com down with it.

## What un-kills the lane (Kenneth decides)
1. **Mailbox-level verification of every queued address before any send.** A verifier API (ZeroBounce, NeverBounce, Hunter Verify, MillionVerifier) costs about $1–5 for ~110 addresses. Lead emails leaving the box to a third party is a Class A egress, so it needs Kenneth's yes and an Ultron check of the vendor. Don't do raw SMTP probing from this box: residential IPs get blacklisted for it, and port 25 is likely blocked anyway.
2. **Drop role mailboxes from cold email by default** (match dyno's own spec). Either route them to phone, or keep a role box only if the verifier returns "valid" AND it's the only path.
3. **Fix the dyno check so it can't pass without evidence**: the record must carry the verifier result and a date. That touches dyno's routing writer and the gate's provenance read, so it's TORQUE's to build after Kenneth picks the verifier.
4. Then remove KILLSWITCH (Kenneth's call). Re-run the 10-27 go-live (Ultron audit + install) only after the verified queue exists.

## What it changes elsewhere
- The go-live brief to ANVIL (os/auctus/routed/2026-10-27-anvil-autosend-golive.md) is ON HOLD until 1–3 land. Installing a scheduler that sends to unverified addresses is the failure mode.
- `autosend_daily.py` would have caught this itself: its kill check reads the bounce-tagged suppression lines, now 5 of 7.
- The north star needs a channel that works now. Email has produced 0 conversations from 7 sends, and only 2 even arrived. The phone (Fri dial block) and LinkedIn (89/213 opened) are where this week's calls come from.
