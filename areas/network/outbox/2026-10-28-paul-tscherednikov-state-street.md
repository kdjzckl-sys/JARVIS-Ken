---
id: paul-tscherednikov
contact: areas/network/contacts/paul-tscherednikov.md
role: areas/career/roles/state-street-markets-rising-junior-summer-2027.md
channel: linkedin (DM to an existing 1st-degree connection; not a connection note)
status: draft-not-sent
auto_send: never
send_on: 2026-10-29
send_by: 2026-10-30
role_closes: 2026-11-06
lane: s-and-t (crm: st)
ask: 10-minute phone call about his seat. NOT a referral ask (kenneth-t1: never a referral ask in a first message).
gates: "bin/slop/score.py 0.0 clean; os/career/outreach/cli.py score --level associate: MASS 35 / SIGNAL 84 / SEND (2026-10-28)"
---

# Paul Tscherednikov (State Street, AVP Derivatives): the join for the Markets Rising Junior app

## Why this one, and why now

State Street Markets Rising Junior closes **2026-11-06**. Paul is the only State Street
Corporation person in the CRM. He has been a LinkedIn 1st-degree connection since
2025-12-11 (Connections.csv, per his contact file) and has never been messaged.
`kimberly-russell.md` is at State Street Investment Management, a different business
with its own conference-dated draft, so she is not the door for this application.

The 2026-10-10 withdrawal held his old draft because the only hook was his job title
(kenneth-t1 rung 5). This draft does not lean on the title. The reason to write is
Kenneth's own and true: he is applying to State Street's program, and Paul is a
connection he already has there.

## Body

```
Hey Paul,

We connected last December but haven't talked yet. I'm applying to State Street's Markets Rising Junior internship, which closes November 6.

I'm a sophomore at Seton Hall majoring in Mathematical Finance. I'd love to hear what derivatives work at State Street looks like from your seat, and how close it sits to the Markets side. Would Tuesday 11/3 or Wednesday 11/4 work for 10 minutes by phone?

Best regards,
Kenneth Lionel
```

67 body words, 438 characters (counted 2026-10-28). The `--fix` checklist was empty.

## Before sending (each one is a hard condition)

1. **Only send this if you are actually submitting the Boston application.** The first line
   says you are applying. If you skip the seat, don't send this.
2. Open his profile by hand and confirm he still shows State Street, Derivatives. If he
   has moved, don't send this.
3. "How close it sits to the Markets side" is a question, not a claim. His file notes he is
   not on BrokerCheck, which fits a derivatives-servicing seat outside Markets. Don't edit it
   into "your Markets desk".
4. If it goes out after 10-30, change the call days to Wed 11/4 alone, or drop the call line.
   Don't ask for a call after the app closes.
5. **Submit the application whether or not he replies.** This message is not a gate on the app.

## After sending

- `py -3 bin/network/mark_sent.py paul-tscherednikov`
- If he replies: `py -3 bin/network/mark_reply.py paul-tscherednikov`. If he offers to flag
  your application, accept it in one line. Don't ask him for that yourself.

## Follow-up

If there's no reply 7 days after send, don't chase him before the close. After the app is in,
send one line at most, no sooner than 14 days after send:

```
Paul - my State Street application is in. If you ever have 10 minutes, I'd still like to hear how derivatives works from your seat.
```

Then stop. The s-and-t lane allows one touch every 4 to 8 weeks.
