# Privacy: what Keel reads, keeps and deletes

Keel is a pilot. This page describes what its code does, as of version 1.1 (November 1, 2026). If the code changes, this page changes with it.

## Keel never sends anything

Keel has read-only access to your Google account. It asks Google for exactly four permissions: `openid`, `email`, `https://www.googleapis.com/auth/gmail.readonly` and `https://www.googleapis.com/auth/calendar.readonly`. With those, Keel can't send, delete, label or change a message, and can't create, change or move an event. If, at sign-in, Google hands Keel a token with any other permission (left over from an earlier sign-in, for example), Keel revokes it at once and keeps nothing.

When you approve a draft, Keel opens a Gmail compose window filled in with the draft, and you press send there. For a calendar move, Keel opens the event in Google Calendar for you to move, plus a Gmail window with the note to the other attendees. A draft can only be addressed to someone already in that email thread (its From, To and Cc lines) or on that event's guest list.

## What Keel reads

- **Your inbox:** about every 15 minutes, up to 50 new messages, oldest first; if more arrived, the rest wait for the next pass. Each pass can list up to 2,000 new messages. If more than that piled up while Keel couldn't read (for example after Google ended its access), Keel skips the mail older than three days, or older than the 2,000 newest if those span less, and the console tells you from when it skipped, so you can check Gmail yourself. Keel first reads only each message's headers (sender, recipients, subject, date and mailing-list markers). It opens a message's text only if a person may be waiting on you: newsletters, mailing lists, promotions, social and update notifications, and mail from automated senders are left unopened.
- **Your sent mail:** messages you sent in the last 14 days, to find threads nobody has answered, and up to five of your recent sent messages once a day, to learn your greeting, sign-off and usual length. Quoted replies are cut off first, so only your own words are used.
- **Your main calendar:** events from now to two days ahead.
- **Never:** attachments, other calendars, contacts, or any account other than the one you connected. Keel uses no other source about you: no web search, no data brokers, nothing about people you didn't connect.

## What Keel keeps

- **Your account:** your email address, your Google account ID, a display name and your time zone.
- **Your Google tokens,** encrypted with AES-256-GCM before they are stored.
- **For each message or event it read:** its Gmail or Calendar ID, the sender's address and name, the subject, the addresses on its From, To and Cc lines, a Reply-To address if it differs from the sender (shown to you, never used as a recipient), the time, and for events the title, times, guest list and Google's link to it. **Message text is deleted as soon as Keel has drafted from it, and within 24 hours of being read either way.** After that Keel keeps nothing of the text, not even a hash of it.
- **Your queue:** each draft, who it's addressed to, why Keel raised it, and an excerpt of up to 600 characters of the message it answers. These stay until you use Delete everything.
- **What Keel knows about you:** short facts derived from your own mail and calendar: the people you write to most and how they seem to relate to you, the areas your mail is about, your greeting, sign-off, usual length and tone, and your recurring meetings. Each fact records which messages or events it came from and when. Keel never stores message text here. You can see, edit and delete every fact on the "What Keel knows about you" page; a deleted fact is not learned again (Keel keeps only a keyed fingerprint (an HMAC under a key only the server holds) of its key so it can skip it).
- **Push subscriptions** for the devices where you turned on notifications, with when each last worked or failed, so dead ones are removed. A notification says only how many drafts are waiting, never what they say.
- **Notification settings:** which kinds of push you want, your quiet hours, and a record of which scheduled pushes (morning brief, follow-ups, weekly receipt, Google access ending) already went out, with the date and the number of devices it reached. No content.
- **On your device,** the installed app keeps only Keel's own program files and icons so it opens offline. It never stores your mail, your queue or your drafts there.
- **Costs:** for each day and for each pass, the number of model calls, the tokens used and the dollar cost. No content.
- **Sign-in sessions:** a fingerprint of each session cookie, the browser's user-agent string, and when it expires (30 days).

## Who processes your data

- **Anthropic (Claude)** drafts the replies and notes and sorts which messages need you. Keel sends Anthropic one item at a time: a message's sender, subject and text, or a calendar event's title, description and guest names, plus your profile facts. A separate daily call sends the names, addresses and subject lines of your key contacts so Claude can describe how they relate to you; it never includes message text. Anthropic's commercial API terms govern how Anthropic handles these requests; Keel doesn't control that. Keel itself trains no model on your data.
- **Google** provides your mail and calendar, under the permissions above.
- **Web push services** (Apple, Google, Mozilla or Microsoft, depending on your device) carry the notification count.
- In the pilot, Keel's server runs on Vercel and its database is Postgres on Neon, both in the US East region. Every database connection is encrypted and checks the server's certificate.
- **Cloudflare** runs the 15-minute timer that starts each read. It sees no mail, no calendar and no account data: it only calls Keel and gets back a status code.

Keel doesn't sell your data, doesn't use it for advertising, and has no feature that shows your data to anyone but you.

## Spending limits

By default, Keel stops calling the model for you once it has spent $5 in a calendar month (UTC), and stops for everyone once the pilot as a whole has spent $25 that month. The operator can change both limits.

## Deleting everything

On "What Keel knows about you", **Delete everything** does three things, in this order:

1. Revokes Keel's access at Google, so it can't read your mail or calendar again unless you sign in again.
2. Deletes your profile, your queue (drafts, approvals and hand-offs), every message and event record, your push subscriptions and notification settings, your pass history and your encrypted Google tokens.
3. Signs you out on every device.

**Disconnect** on the Connections screen is the smaller step: it revokes Keel's Google access, deletes the encrypted tokens and any message text Keel still holds, and keeps your queue and profile so you can reconnect later.

Keel keeps your account record (your email address, Google account ID, display name and time zone, so you can sign in again later) and the daily cost counts (no content), so the pilot's cost per user stays measurable. If Google doesn't confirm the revoke, Keel still deletes everything and tells you; you can also remove Keel yourself at myaccount.google.com/permissions.

If Google ends Keel's access on its own (test sign-ins expire after seven days), Keel stops reading and asks you to reconnect. It doesn't retry.
