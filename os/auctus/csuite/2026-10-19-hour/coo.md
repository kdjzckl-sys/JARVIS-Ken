Booked-call impact: 1 (floor) / 3 (target), because 9 new first-party-verified addresses (7 on today's call-list) turn "send me an email" asks into sendable follow-ups, but 0 of 53 connects have booked and none of these has been sent.

# COO seat: verified-address enrichment (Mon 2026-10-19)

Method: fetched firm and person profile pages directly (mailto links, decoded Cloudflare emails, page data). Each address below is on a live first-party page and the person is listed there. Written to `areas/auctus/enrich/channels.json` (confidence + sources + method). deals.json untouched. Nothing sent.

## New verified (9)

| Lead | Address | URL |
|---|---|---|
| Clarion Capital (Jonathan Haas) | jhaas@clarion-capital.com | https://www.clarion-capital.com/team/jonathan-haas/ |
| CSG Partners (Patrick Fallon) | pfallon@csgpartners.com | https://www.csgpartners.com/esop-advisory-team/patrick-fallon |
| Christina Gibbons Group | christina@christinagibbonsgroup.com | https://christinagibbonsgroup.com/agents/christina-gibbons |
| Blue Wolf (Vanessa Generelli, CFO) | vanessa@bluewolfcapital.com | https://www.bluewolfcapital.com/team/vanessa-generelli/ |
| DBD Investment Bank (Iliya Zogovic) | iliya@dbdinvestmentbank.com | https://dbdinvestmentbank.com/team-members/iliya-p-zogovic |
| VSS Capital (Jackie Jacobs) | jacobsj@vss.com | https://vss.com/team/jackie-jacobs |
| Mid Realty (Jarlynn Hyde) | JarlynnHyde@midrealty.com | https://midrealty.com/agent/jarlynn-hyde/ |
| Douglas Elliman NJ (Lisa Poggi) [held-w43] | lisa.poggi@elliman.com | https://www.elliman.com/agent/lisa-poggi/1028551 |
| KZA Realty (Kathy Zamechansky) [held.json] | kzama@aol.com | https://kzarealty.com/contact/ |

The first 7 are on the call-list. CSG's held.json "PATTERN-ONLY" verdict was wrong: Fallon's own bio page carries the mailto. KZA is an AOL address, but the firm publishes it for the President. Poggi's email is in the official profile data, not visible text.

## Pattern / guessed (not sendable): 4
- CFO Consulting Partners ddemuth@ : pattern-matched. Only a site-wide "Email" menu mailto on the firm site, not a named bio listing.
- All Ways Lending ryan@, Harborview dk@hvp.com, Exit Urban Living sunil@ : guessed. Exact address is the firm's published contact line, but the site never names the person.

## Not found
Call-list: Garnett Station, Siebert Williams Shank, OceanSound (only info@/bizdev@), Bohemia (office inboxes only), Graycliff, Hudson Hill, InTandem, Conversant, Modera, NexPhase, CMA (the last three are bot-blocked, 403), A Neumann, Realty Exec Elite Homes, Hauss Dwell, D'Amario. Held, not rechecked deeply: Boyne, Coccia, Power Realty, REM, Gebroe-Hammer (info@ only), Netter (front desk only), Meadowbrook, Lynx, Metro Title, Camassa, Pavlis, Matthew Adam. JCity (Miniard) is stale (moved to Corcoran).
ATL: ldibartolomeo@ is GK-given only, not on any firm page. It stays gk-given, not first-party.

Counts: verified 9 / pattern-matched 1 / guessed 3 / not-found ~28 leads.

## Call-list sendable-email status (30)
12 of 30 have a verified, first-party-checked address: 7 new plus MidCap, Hoboken CB, Harper and Salmon (already staged in outbox/queues) plus Rosa (earlier bosch gmail). ATL adds a 13th on a GK-given address. 17 remain phone-only.

## Flags
- `coldwell-banker-realty-hoboken`: channels.json holds verified jill.biggs@coldwellbankermoves.com (another seat), but the staged outbox uses jill.biggs@cbrealty.com. Check which one is live before Tuesday's send.
- bot-walled sites (Modera, NexPhase, CMA/thecmagroup.com) need a browser pass; I did not try one.

## What Kenneth must do
1. Hand the 7 new call-list addresses to whoever builds next week's queue (cruise/dyno reads channels.json). (3 min)
2. Resolve the Hoboken CB address mismatch above. (2 min)
