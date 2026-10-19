Booked-call impact: 1 (floor) / 4 (target), because only 6 owner conversations and 4 gatekeeper-given addresses on this tape have someone who already agreed to a next touch, and 53 connects so far have booked 0.

# CRO seat: warm leads into booked Fri/Sat calls (Mon 2026-10-19)

## What I found

There are **35 warm rows** on `areas/auctus/lambo/dial-sheet-2026-10-19.csv`: 6 DM conversations, 23 gatekeeper hand-offs and 6 callback asks.

**Not one warm email was ever sent.** `log.csv` has 650 `drafted` events and 0 `sent` events, and `bin/outbound/audit.jsonl` has 0 live sends. Each email a gatekeeper or prospect asked for was drafted 1 to 3 times and then stopped there. That includes All Island (drafted 09-01 and 10-18), Veno (07-16) and Zona (07-14). I couldn't check Kenneth's own Gmail Sent folder, because the connector is astanwa@, not the Auctus account. If he hand-sent any of these, he should drop that row.

Three warm leads are already in other seats' staged sends:
- **Zona** is in today's `os/auctus/sprints/2026-10-19/outbox.json` as a cold email. My warm version replaces it. Send one, not both.
- **MidCap** is in today's `outbox.json`.
- **Hudson Heritage** is in `queue-tue.json`.

MidCap and Hudson Heritage stay as staged. They only get call lines from me.

Two leads are worse than the sheet says:
- **Atlantic Westchester:** the gatekeeper said Bud Hammer no longer works there. That's a re-source, not a warm lead. Ask for Thomas J. McCarthy, VP of Business Operations.
- **Lette:** the sheet's `leads@lettegrp.com` is not on lettegrp.com. The site lists `leasing@` instead. Lette gets a call only.

## What I made

**`os/auctus/csuite/2026-10-19-hour/cro-warm-outbox.json`** holds 10 email drafts.
- Each is 79 to 90 words and quotes the actual prior call from the log or the deals notes.
- Each offers two real open slots from the brief, and no two emails share a pair.
- Gate result: `py -3 bin/outbound/human_voice.py` passed **10/10**, batch-sameness included.
- Each message carries `address_source` and `address_evidence`:

| Source | Count | Leads |
|---|---|---|
| gk-given | 4 | All Island, ATL, Veno, The Agency Rutherford |
| first-party URL | 6 | Mission, Wardell, Gallery, Prime, Zona, Hometown Title |
| prospect-given | 0 | none on the record |

I fetched each first-party address live on 10-19 and matched it on the page:
- missionrealestatenj.com
- wardellrealty.com/our-agents
- thegallerynj.com/agents
- primemtgusa.com
- zonaproperties.com
- hometowntitlenj.com

HomeQuest (pattern-only, and its site failed SSL) and Tarvin (no address on the site) **get no email**. Both get a call.

I didn't run the send gate's dry run (`auctus_autosend.py run` without `--live`). The permission layer blocked it. Kenneth runs it first.

## Ranked by booking odds (all 35)

Tier A is an owner who already talked to Kenneth. Tier B is an address or callback a human handed over. Tier C is a gatekeeper who only "took info". Tier D is cold-band rows or a DM who has left. These are judgment ranks, not calibrated probabilities. The tape has no warm-to-booked conversions to calibrate from.

Times are ET and sit inside lambo's dial windows (09:30-11:30, 13:30-16:00). "Email" means the email in the outbox goes first.

| # | Lead | Next touch | Why this rank |
|---|---|---|---|
| 1 | Mission Realty, Amy Werner | **Email** (info@, asks to route to Amy), then **call Tue 10/20 10:00** at 201-359-5843 | DM conversation 8/19, logged "Really good connect". She types everything by hand. |
| 2 | Wardell Realty, Joseph Pinto | **Email**, then **call Tue 10/20 2:30 PM** at 201-657-9467 | DM conversation. He named a want himself (Claude for video). Owner since 1969. Verified address. |
| 3 | HomeQuest, Rachele Jeanlouis | **Call Mon 10/19 1:45 PM** at 908-392-4644. Line: "We spoke in August. You said ChatGPT, Claude and Lovable save you 30-plus hours a week, all by hand, and you wanted Perplexity. Twenty minutes Friday at 9:00 or Saturday at 3:30?" Ask for her email. | DM conversation, the most engaged AI user on the sheet. No verified email. |
| 4 | All Island, Jason Romaniello | **Email**, then **call Tue 10/20 9:30** at 631-565-7899 (alt 631-682-6198) | Hot 76. The owner is the buyer. The GK gave the address and said "expect call back". |
| 5 | Blue Island Homes, Mark Stempel | **Call Mon 10/19 1:30 PM** at 646-678-2875. Line: "We talked in August about how you use Claude for listings and sourcing. With Greenvale and the commercial division added since, can I show you that work automated? Friday at 12:00 or Saturday at 1:00?" | DM conversation, and he already uses Claude. No email on file. |
| 6 | The Gallery, John Meechan | **Email**, then **call Tue 10/20 1:45 PM** at 732-904-0614 | DM conversation. He said "no automations". Verified address. |
| 7 | ATL Partners, Lauren DiBartolomeo | **Email** before today's call-list dial (she's on it) | The GK said to email her after Labor Day. That was 7 weeks ago. |
| 8 | Veno Properties, Ryan Vienneau | **Email**, then **call Wed 10/21 10:45** at 518-400-0706 | The GK gave the address and passed the message. |
| 9 | Prime Mortgage, Brian Chung | **Email**, then **call Wed 10/21 11:00** at 201-482-8011 (the GK named 11 am) | The GK said his hours are unpredictable, so email first. |
| 10 | Zona Properties, Dick Zona | **Email** (swap it for the cold row in outbox.json) | "Email him" on the 7/14 call. Owner-operator. |
| 11 | Hometown Title, Lenin Paredes | **Email** (title@), then **call Thu 10/22 10:30** at 908-469-8441 | The GK said email is the best way to reach him. |
| 12 | Lette Mgmt, Nicolette Viscusi | **Call Mon 10/19 2:15 PM** at 518-952-0991. Ask which address they gave on 8/19 (`leads@` vs `leasing@`). | "Send email or call back". The address on the sheet is unconfirmed. |
| 13 | Davis Realtors | **Call Mon 10/19 2:00 PM** at 732-254-6700 and ask for **Jonathan Benawit** by name: "Stuart told me you're the person to talk to." | The owner referred Kenneth internally. That's a named hand-off. |
| 14 | Landmark Hospitality, Anthony Bucco | **Call Tue 10/20 2:00 PM** (the GK said afternoons) at 201-761-0025. Open with "How was the NJRHA summit on 9/30?", then ask who runs ops. | The GK said "he'll call back". He's the culinary seat, not the buyer. |
| 15 | The Agency Rutherford | **Email** (the GK's address), then **call Tue 10/20 3:00 PM** at 201-939-7500 | A real hand-off, but fit is 7/50. |
| 16 | Hudson Heritage, Carole McCann | **Call Wed 10/21 1:30 PM** at 845-656-1651, after Tuesday's staged email | Strongest signal, but no human was ever reached. |
| 17 | MidCap, Doug Hendrickson | Today's call-list dial plus today's staged email. No extra touch. | Busy on 8/28. Direct dial. |
| 18 | Clarion Capital, Jonathan Haas | **Call Tue 10/20 9:45** at 212-821-0111 | "Call back later today" on 8/28, never done. |
| 19 | CSG Partners, Patrick Fallon | **Call Tue 10/20 1:30 PM** at 646-867-2783 (direct) | Busy on 8/28. The email is held as pattern-only. |
| 20 | Orange Key, Michael Matthews | **Call Mon 10/19 2:30 PM** at 732-742-2570 | "Call back in an hour" on 8/19, never done. |
| 21 | Tishler Realty, Aaron Tishler | **Call Tue 10/20 10:30** at 732-739-0007 | The GK took his info. Owner-run. |
| 22 | Stevens PM, Bruce Stevens | **Call Wed 10/21 10:15** at 845-520-9577 (the GK said after 10, Wednesdays) | The GK gave a day and time. |
| 23 | A Neumann, Achim Neumann | **Call Wed 10/21 2:00 PM** at 732-872-6777 | The GK took his info. |
| 24 | Garnett Station, William Gadsden | **Call Wed 10/21 2:30 PM** at 917-671-9731 | The GK took his info. |
| 25 | Thalle Industries, Glenn Pacchiana | **Call Wed 10/21 9:30** at 845-896-5156 | Two unanswered dials. Callback ask. |
| 26 | OceanSound, Ted Bumber | **Call Thu 10/22 10:00** at 212-433-3050 | The GK left info for him. |
| 27 | Atlantic Westchester | **Call Mon 10/19 2:45 PM** at 914-666-2268 and ask for **Thomas McCarthy** | Bud Hammer has left. This is a re-source. |
| 28 | Tarvin Realtors | **Call Thu 10/22 11:00** at 201-444-0690 and ask for the address | "Email is on the website", but none is published. |
| 29 | KW Park Views, Keith Duffy | **Call Thu 10/22 1:30 PM** at 201-939-0050 | Cold 38. The GK passed his info. |
| 30 | Bond Street Mortgage | **Call Thu 10/22 2:30 PM** at 201-740-6363, ask for James | Cold 34. The GK Don said "very nice". |
| 31 | Christina Gibbons Group | **Call Thu 10/22 2:00 PM** at 917-837-8853 | Cold 38. Pattern email. |
| 32 | Commonwealth Title, Barbara Emery | **Call Thu 10/22 3:15 PM** at 732-431-0540 | Cold. The GK Kathy left the number in June. |
| 33 | Monarch Title, Linda Barlow | **Call Thu 10/22 3:00 PM** at 609-586-9911 | Cold 34. Pattern email. |
| 34 | Platinum Abstract, Marnie Clauss | **Call Thu 10/22 3:30 PM** at 856-797-3535 | Cold. Role inbox. |
| 35 | R2M Realty, Kenyatta Jones-Arietta | **Call Thu 10/22 3:45 PM** at 845-358-2000 | Cold. Role inbox. |

## Defect found in other seats' staged sends

9 of the 32 staged emails have no space after a time, 11 instances in all: "12:30or", "8:30or", "11:30work". That's 4 instances in `outbox.json`, 4 in `queue-tue.json` and 3 in `queue-wed.json`, all under `os/auctus/sprints/2026-10-19/`. The human-voice gate doesn't catch it. Fix it before anything sends. I didn't edit those files, because they belong to another seat.

## What Kenneth must do

1. Rename the Calendly event from "Consulting Appointment" first. Every warm email links to it. (2 min)
2. Make warm emails today's send slot. The warm-up cap is 10/day, and this batch is 10, so push the cold `outbox.json` back a day. Drop the cold Zona row either way. (2 min)
3. Run the dry run, then send: `py -3 bin/outbound/auctus_autosend.py run --outbox os/auctus/csuite/2026-10-19-hour/cro-warm-outbox.json`, then add `--live` once DMARC is set and the profile is signed in. If you send by hand from Gmail instead, it's about 2 minutes per email. (5 min by runner, 20 min by hand)
4. Make the 7 Monday calls at the times above: Blue Island 1:30, HomeQuest 1:45, Davis 2:00, Lette 2:15, Orange Key 2:30, Atlantic 2:45. ATL comes from the call-list. Log each one in `/dial`. (45 min)
5. Fix the "12:30or" spacing in the staged queues before Tuesday's send. (3 min)
