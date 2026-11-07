# Keel use cases: chair's draft, at Kenneth's request (2026-11-07)

Kenneth asked the chair to "think of all possible use cases". This is that list. It is a draft and no founder has validated any of it. Seats should treat it as part of the pitch, not as evidence.

## The rule Kenneth set (2026-11-07)

- The assistants **"run on [their] own for certain tasks"**.
- **"For writing it should draft"**, and the founder sends.

The chair turned that into a line that can be tested:
- **Acts alone:** anything that stays inside the founder's own accounts and Keel's memory, and reaches no other person.
- **Drafts:** anything that reaches another person, under the founder's name.

**Never, whatever the charter says:** move money, sign or accept terms, delete mail, share a file outside the founder's accounts, or speak for the founder without a tap.

**Open for Kenneth:** a calendar invite reaches the other person. The chair counts it as writing (drafted, one tap to book). If Kenneth wants the assistant to book by itself, this is the line that moves.

## Assistants a founder might build (several at once, each with its own charter)

| Assistant | Acts alone | Drafts for one tap | Needs |
|---|---|---|---|
| **Pipeline** (Kenneth's example: the founder does cold outreach, Keel does the rest) | Remembers every lead: who they are, the last touch, what was promised. Flags threads gone quiet past N days. Moves a lead when they reply. Sets follow-up dates and ranks who's warm. Pulls context before a call. | Follow-ups, check-ins, post-call recaps, the last-try email, the "here's a time" reply | Gmail read; CRM read/write (HubSpot, Pipedrive, Attio) or Keel's own lead memory |
| **Calendar** | Finds open slots. Holds tentative time on the founder's own calendar. Guards focus blocks. Flags double-bookings. Writes the brief for each meeting. | Replies proposing times, the invite to the other person, declines | Calendar write for holds (no attendees); Gmail read |
| **Investors** | Tracks the round's pipeline and every ask ("send the deck", "metrics next month"). Reminds the founder of the monthly update. Pulls numbers from connected tools. | The investor update, post-meeting follow-ups, intro requests | Gmail read; Stripe/analytics read |
| **Inbox chief of staff** | Sorts what matters by the charter and summarizes long threads. Catches promises the founder made ("I'll send it Friday") and reminds him. | Replies | Gmail read |
| **Customers** | Watches #support and groups issues. Flags churn signals (a failed payment plus an angry thread). Tracks open issues. | Customer replies, apology or credit notes (the credit itself is never issued) | Slack read; Stripe read |
| **Money** | Watches unpaid invoices, failed payments, renewals, odd spend and missing receipts. | Invoice nudges, dunning emails, vendor questions | Stripe read; bank or accounting read |
| **Hiring** | Tracks candidates and their stage. Notices a candidate waiting too long. Builds the interview brief. | Outreach, scheduling replies, rejections, offers (the offer is never sent alone) | Gmail read; ATS read |
| **Meetings** | Writes the brief before each call (who, last thread, open asks) and the action list after it. Tracks whether each action got done. | The recap email | Calendar read; Gmail read; notes or transcript read |
| **Relationships** | Notices who has gone quiet among people the founder names, and logs every touch. | Check-in notes | Gmail read. LinkedIn has no API, so it is never automated. |
| **Admin** | Tracks renewals, deadlines, travel confirmations and filings due. | Replies to vendors and the accountant | Gmail read |

## What this changes against the current build (facts)

- v1.3 holds `gmail.readonly` and `calendar.readonly`. It has no lead memory, no multi-assistant roster and no connectors beyond Google.
- "Acts alone" inside Keel's own memory needs no new Google permission. Holding time on the calendar needs a calendar write scope. Labelling or archiving in Gmail needs `gmail.modify`, which Google's scope table counts as able to send (marketing/research/voice-of-customer.md §0 item 3). Under this rule, Keel would do that work inside Keel, not in Gmail.
- The brand line can survive in a narrower form: "Keel never writes to anyone without your tap." That is the chair's wording, for Kenneth to accept or change.
