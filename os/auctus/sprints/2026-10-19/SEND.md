# Auctus email: how to send this week's 32

Every address below was checked against a live first-party page on 10-19 and passes the human-voice gate. Nothing has sent. The daily cap is 10 (your warm-up rule), so it runs one file per day.

| Day | File | Count |
|---|---|---|
| Mon 10-19 | `outbox.json` | 10 (today's sprint, RE + high finance) |
| Tue 10-20 | `queue-tue.json` | 10 (10-17 batch, pricing line fixed) |
| Wed 10-21 | `queue-wed.json` | 10 |
| Thu 10-22 | `queue-thu.json` | 2 |

Every email asks for the free 20-minute call, Fri 10-23 or Sat 10-24, with named times.

## One-time setup (about 10 minutes, only you can do it)

1. **Business address** (CAN-SPAM; the gate refuses every send without it). A PO box or registered-agent address, never your dorm. Put it in `bin/outbound/gate.config.json` as `"physical_address": "..."`, or tell JARVIS the exact string and it'll set it.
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
