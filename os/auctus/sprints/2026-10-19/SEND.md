# Auctus email: how to send this week's 32

Every address below was checked against a live first-party page on 10-19 and passes the human-voice gate. Nothing has sent. The daily cap is 10 (your warm-up rule), so it runs one file per day.

**Re-slotted 10-19 on Kenneth's ruling: cold takes Monday, warm goes Tuesday, and the rest slide a day.**

| Day | File | Count |
|---|---|---|
| Mon 10-19 | `outbox.json` | 10 (today's sprint, RE + high finance) |
| Tue 10-20 | `os/auctus/csuite/2026-10-19-hour/cro-warm-outbox.json` | 6 by runner, plus 3 by hand from `cro-warm-handsend.md` (ATL, Veno, The Agency Rutherford: gatekeeper-given, so the gate won't take them) |
| Wed 10-21 | `queue-tue.json` | 10 (10-17 batch, pricing line fixed). Hudson Heritage is in it, so send in the morning before the 1:30 call. |
| Thu 10-22 | `queue-wed.json` | 10 |
| next week | `queue-thu.json` | 2 (no slot left this week) |

Zona gets Monday's cold email only, and the warm duplicate is removed. ATL's warm email goes Tuesday, so move its dial to after the send.

Every email asks for the free 20-minute call, Fri 10-23 or Sat 10-24, with named times. **On 10-19, 30 of the named times weren't open on Calendly** (e.g. "Friday at 2", "Saturday at 9"). Every one was moved to a real open slot. Open slots: Fri 8:00-10:00, 12:00-12:30, 5:30-6:30; Sat 10:30-4:30. If you change Calendly availability, re-run the slot check before sending.

## One-time setup (about 10 minutes, only you can do it)

1. ~~**Business address**~~ **DONE 10-19:** "Auctus Systems & Ops, 923 Garden St, Apt 2, Hoboken, NJ 07030" is set in `bin/outbound/gate.config.json`. The runner adds it to every footer. It's residential, so swap in a PO box / virtual mailbox whenever you want it off the emails.
2. **DMARC.** SPF and Google DKIM are already live. In Cloudflare DNS for auctussystemsops.com, add a TXT record:
   - Name: `_dmarc`
   - Content: `v=DMARC1; p=none; rua=mailto:kenneth@auctussystemsops.com; adkim=r; aspf=r`
3. **Sign in the sending profile** as kenneth@auctussystemsops.com: from `C:\Users\lionelke\browser-use-agent`, run `python run.py --login kenneth-auctus`.

## Each day (you run it; loops are blocked from live sends by design)

```
py -3 bin/outbound/auctus_autosend.py run --outbox os/auctus/sprints/2026-10-19/<file> --live
```
Then `py -3 bin/outbound/auctus_autosend.py replies --live` to log replies, and `... status` for counts.

## Held (not sending)
- `held.json`: 10 from today's sprint. 1 has left the firm (Natalie Miniard, now at Corcoran; call-list row 21 flagged), and 9 addresses aren't published or aren't tied to the person.
- `held-w43.json`: 9 from the 10-17 batch, same reasons. Metro Title and Camassa sites didn't load, so recheck those two.
- Don't send `areas/auctus/cruise/2026-10-17-csuite-w43-first-touch/outbox*.json`; it carries the false "paid on results" line.

Evidence for every verdict: `verify/address-check-{a,b,c,d}.json`.
