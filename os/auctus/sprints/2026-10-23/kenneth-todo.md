# Kenneth: 6 tabs, about 15 minutes (Fri 10-23)

Each tab is already open. Paste exactly what's below.

## 1. Instagram: Edit profile (instagram.com/accounts/edit)
Website / link field, replacing the Linktree:
```
https://auctussystemsops.com/?utm_source=instagram&utm_medium=bio&utm_campaign=ig-bio-free-call-w43
```
Then tell TORQUE "bio done" (it runs `inbound.py posted ig-bio-free-call-w43`).

## 2. Linktree admin (linktr.ee/admin)
Keep it for anyone who already has the link, but fix two tiles:
- "Auctus Systems & Ops Website" → `https://auctussystemsops.com/?utm_source=linktree&utm_medium=bio&utm_campaign=linktree-site`
- "Calendly" → rename to "Book a free 20-minute call" → `https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=linktree&utm_medium=bio&utm_campaign=linktree-call`
- Optional: delete the "Real Estate Deal Pipeline Tool" form tile (RE is no longer the priority) and hide the shop/affiliate tiles. Discount codes next to a B2B offer read as noise.

## 3. Calendly: event types
**ANVIL measured 10-23: the event has NO qualifying questions** (only Calendly's default optional free-text box). Open "Free 20-minute call" → Booking questions and ADD these 3 as **required** (verbatim from os/auctus/inbound/market/2026-10-07-free-call-rollout.md):
1. What made you book? *(one answer)*: LinkedIn post · Instagram · The Bottleneck newsletter · Someone referred me · Google search · Other
2. What kind of firm, and roughly how many people? *(one line)*
3. What's the one workflow that eats the most hours on your team? *(paragraph)*
Also check: Fri + Sat only, 12 h minimum notice, reminders 24 h + 1 h to the invitee.

## 4. Calendly: API & webhooks
Generate a new Personal Access Token. **Paste it yourself** into the Calendly MCP config (TORQUE never handles tokens). After that, "check Calendly" in TORQUE reads real bookings instead of inferring them from open slots.

## 5. Auctus inbox (kenneth@auctussystemsops.com)
Search: `newer_than:4d -from:me`. Look for replies from: E&V Hoboken/JC (lisa.troyano@), Hauss & Dwell, DeFino, Hudson Digs, EXIT Urban Living, Costanza, Mid-Realty. Any reply: tell TORQUE the firm and it goes to lambo.
If the tab opens on your personal Gmail, use the account switcher (top right) to switch to kenneth@auctussystemsops.com.

## 6. LinkedIn: sent invitations
Of the 24 Mon-batch invites (list: areas/auctus/apex/2026-10-19-send-order.md), anyone no longer under "Sent" has accepted. Tell TORQUE who accepted, plus which Tue/Wed/Thu batches you sent, and it logs them and lines up each first DM.
