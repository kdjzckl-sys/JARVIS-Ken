#!/usr/bin/env python3
"""Build the 10-19 sprint outbox (20 cold first touches, RE + high finance).

Class C, deterministic. Writes outbox.json next to this file. It sends nothing.
The send path is bin/outbound/auctus_autosend.py, and it refuses while
gate.config.json physical_address is null.

Every recipient comes out of send_gate.load_verified_recipients('auctus'). The
build aborts if any address is not in that set, so nothing free-typed can slip in.
Each specific line comes from the lead's bmw signal in deals.json (with its src),
or from cruise's 10-17 research for the finance six. See README.md.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / "bin/outbound"))
sys.path.insert(0, str(ROOT / "bin/auctus"))
import send_gate  # noqa: E402
from booking import BOOK_BASE  # noqa: E402

SIGN = "\n\nKenneth\nAuctus Systems & Ops"


def link(slug: str) -> str:
    return f"{BOOK_BASE}?utm_source=email&utm_campaign=em1019&utm_content={slug}"


M = [
 # ---------------- high finance (6) ----------------
 ("finance", "midcap-advisors-llc", "douglas.hendrickson@midcapadvisors.com", "Three closings on a 28 person bench",
  "Douglas,\n\nI count three sell-side closings at MidCap this year, ASZ International to Sterling Risk in March among them. "
  "Each one is its own CIM, buyer list and diligence room, built by the same small team.\n\n"
  "I run Auctus. I set up AI workflows for that prep, like a first draft of the buyer list and the data room index, "
  "so your analysts edit instead of build.\n\n"
  "Could we talk Friday the 23rd at 10 or Saturday the 24th at 1:30? The call is free and takes 20 minutes."),
 ("finance", "csg-partners-llc", "pfallon@csgpartners.com", "The ESOP lifecycle work you added",
  "Patrick,\n\nIn April CSG widened its post-transaction work to the full ESOP lifecycle, with Steve Suckow running client services. "
  "That turns one-time deal clients into companies you serve every year, and the yearly prep is where staff hours pile up.\n\n"
  "At Auctus I build workflows for repeat work like that. AI pulls each client's data every cycle and drafts the annual deliverables for your team to review.\n\n"
  "Is Friday the 23rd at 11:30 or Saturday the 24th at 10 open for a short call?"),
 ("finance", "aec-advisors", "tpomponio@aecadvisors.com", "ENTACT, Qualus and the back office",
  "Tom,\n\nYour bio says you run AEC's own finance and reporting, the side of a growing advisory firm nobody announces. "
  "August looked busy on your deals page, with ENTACT's sale to Ridgemont and the Qualus deal with Clearlake.\n\n"
  "That internal side is what I work on. Auctus sets up AI for chores like expense coding, fee accruals and month end tie-outs, and your team signs off on what it produces.\n\n"
  "Do you have 20 minutes Friday the 23rd at 2 or Saturday the 24th at 9:30?"),
 ("finance", "cfo-consulting-partners-llc", "ddemuth@cfoconsultingpartners.com", "More clients without another partner",
  "David,\n\nCFO Consulting Partners rents out finance capacity to middle market and PE-backed companies, so every new client costs a senior person's calendar.\n\n"
  "This is Kenneth Lionel. What Auctus does is hand the first pass of recurring work, reconciliations and variance commentary, to AI. "
  "Your people review it rather than build it, which is how a firm adds clients without adding a partner.\n\n"
  "Does this Friday at 3pm work, or Saturday morning at 11? No fee for the conversation."),
 ("finance", "corporate-fuel-advisors", "john@corporatefuel.com", "Four partners, five analysts",
  "John,\n\nCorporate Fuel doubled its partner bench in February when Philip Annacone and Robert Lubin made partner. "
  "Four partners and five analysts means the analysts carry a lot, from comps refreshes and teasers to tracking buyer outreach.\n\n"
  "Auctus is my company, and that analyst workload is where I put AI first, so the same team can run more mandates at once.\n\n"
  "Are you free Friday the 23rd at 2:30 or Saturday the 24th at 9? Twenty minutes, no cost."),
 ("finance", "stone-goff-partners", "dave@stonegoff.com", "Post-close work on one desk",
  "Dave,\n\nCongratulations on moving into portfolio operations in January. A platform deal with an add-on closing alongside it "
  "puts a lot of post-close integration on one seat.\n\n"
  "I'm Kenneth with Auctus. I set up AI workflows for the repeat parts of that job, like collecting each company's monthly package "
  "and mapping it into one format your partners can read in a minute.\n\n"
  "Could you spare 20 minutes Friday the 23rd at 9:30 or Saturday the 24th at 12?"),
 # ---------------- real estate (14) ----------------
 ("real estate", "coldwell-banker-realty-hoboken", "jill.biggs@cbrealty.com", "Leads after six in Hoboken",
  "Jill,\n\nA RealTrends Top 30 mega team that is also the top Coldwell Banker team in New Jersey has a lot of buyers moving through "
  "Hoboken and Jersey City at once. The inquiries that slip tend to be the ones that land after six.\n\n"
  "I'm Kenneth and I run Auctus. I set up AI that answers a new inquiry within minutes, asks the qualifying questions and books the showing with the right agent on your team.\n\n"
  "Would Friday the 23rd at 10:30 or Saturday the 24th at 11 work for a quick call?"),
 ("real estate", "harper-management", "bob@harpermgt.com", "Rent rolls in two towns",
  "Bob,\n\nEast Orange won't allow a rent increase without a current rent roll on file, and Paterson runs its own leveling board. "
  "With buildings in both towns, that's two calendars of filings for one office.\n\n"
  "I'm Kenneth Lionel with Auctus. I build AI that keeps each building's filing dates, drafts the rent roll from your records and warns you a month before anything is due.\n\n"
  "Is Friday the 23rd at 11 or Saturday the 24th at 2 open? It's a free 20 minutes."),
 ("real estate", "jcity-realty-llc", "natalie@jcityrealty.com", "Hiring agents at JCity",
  "Natalie,\n\nYour careers page says JCity is hiring agents, and you run a developers side next to the downtown brokerage. "
  "Every new agent adds leads to route and follow-ups somebody has to chase.\n\n"
  "Auctus is the company I run. We set up AI that takes the first reply on a new inquiry, sorts buyers from browsers and hands the warm ones to the right agent, "
  "so growing doesn't eat more of your evenings.\n\n"
  "Can we talk Friday the 23rd at 12 or Saturday the 24th at 10:30?"),
 ("real estate", "salmon-real-estate", "christine@salmonrealestate.com", "FARE Act and your rentals",
  "Christine,\n\nSince the FARE Act took effect in June 2025, who pays the broker fee on a city rental depends on who hired the broker, and the listing has to say so. "
  "Having run a 52 unit rent-stabilized building, you know how fast that paperwork adds up.\n\n"
  "I'm Kenneth with Auctus. I put AI on checking each rental listing and its fee disclosure before it goes live.\n\n"
  "Would Friday the 23rd at 1 or Saturday the 24th at 9 suit you for a free call?"),
 ("real estate", "boyne-realty", "brian@boynerealtyjc.com", "Buyer agreements on Grove Street",
  "Brian,\n\nSince the NAR settlement, a buyer needs a signed written agreement before you tour a home with them, "
  "and a one-office shop on Grove Street carries that paperwork on top of everything else.\n\n"
  "I'm Kenneth Lionel and I run Auctus. The AI I set up sends the buyer agreement the moment a showing is booked, chases the signature and files it with the deal.\n\n"
  "Do you have 20 minutes Friday the 23rd at 1:30 or Saturday the 24th at 12:30?"),
 ("real estate", "coccia-realty-inc-better-homes-gardens", "jan@cocciarealty.com", "Owning the Kearny franchise",
  "Jan,\n\nOwning the Better Homes and Gardens franchise in Kearny yourself means every call about the office lands on you, "
  "from onboarding a new agent to how fast a fresh lead hears back.\n\n"
  "My name is Kenneth, and Auctus is my company. I set up AI that answers new inquiries within minutes, books the showing and keeps each agent's follow-ups going, "
  "so leads stop waiting on whoever is free.\n\n"
  "How is Friday the 23rd at 2, or Saturday the 24th at 1?"),
 ("real estate", "power-realty-group", "bmorgenweck@gmail.com", "Passaic's new rent rules",
  "Brian,\n\nPassaic's rent control ordinance caps increases at 3 percent and ended vacancy decontrol, and plenty of the landlords "
  "you sell for in Passaic County will be asking what it means for their buildings.\n\n"
  "I'm Kenneth Lionel with Auctus. We build AI that tracks each landlord client's units, flags what the new rules touch and drafts the notices for you to approve.\n\n"
  "Could you do Friday the 23rd at 3:30 or Saturday the 24th at 2:30? No charge for the call."),
 ("real estate", "kza-realty-group", "kzama@aol.com", "The move into Westchester",
  "Kathy,\n\nI saw KZA announced its move from the Bronx into Westchester. A second market brings a second set of town rules "
  "and a lead flow you can't watch personally anymore.\n\n"
  "I'm Kenneth, and I run Auctus. We install AI that answers new inquiries in minutes, routes them by market and keeps following up until the person books.\n\n"
  "Could we find 20 minutes on Friday the 23rd at 4 or Saturday the 24th at 3?"),
 ("real estate", "coleman-real-estate", "matt@colemanrealestate.com", "Buyers at a $7M median",
  "Matt,\n\nThe Real Deal's numbers on independent brokerages had Coleman with the highest median sale price of the top 25 NYC firms. "
  "At that price, a buyer who waits a day for an answer calls somebody else.\n\n"
  "I'm Kenneth Lionel. My company, Auctus, sets up AI that replies to new inquiries within minutes, screens them and puts the serious ones on your calendar.\n\n"
  "Is Friday the 23rd at 9 or Saturday the 24th at 11:30 possible?"),
 ("real estate", "librett-real-estate-group", "steve@librett.com", "The registry and 3,000 units",
  "Steve,\n\nYour home ZIP, 10801, is one of the few the state put under its lead rental registry, and the final rules were published in April. "
  "Across roughly 3,000 units, that means registering older buildings, notifying tenants and booking a county inspection every three years.\n\n"
  "I run Auctus. I'd set up AI that holds that schedule unit by unit and drafts every tenant notice ahead of time.\n\n"
  "Would Friday the 23rd at 12:30 or Saturday the 24th at 1:30 work for a free call?"),
 ("real estate", "rem-residential", "rick@remny.com", "300 buildings, two rent systems",
  "Rick,\n\nA family-owned book of 300 buildings and 12,000 units across the city, Westchester and North Jersey runs under "
  "two different rent regimes and a constant stream of maintenance tickets.\n\n"
  "My company is Auctus. One workflow we install reads each repair request, ranks it by building and urgency, sends the routine ones straight to a vendor "
  "and keeps your stabilized filings on schedule.\n\n"
  "Is 11:30 this Friday good, or 9:30 Saturday morning?"),
 ("real estate", "zona-properties", "dick.zona@zonaproperties.com", "The 9pm leasing call",
  "Dick,\n\nZona manages 1 to 100 unit buildings and single family homes around Rochester, and you've run it as the owner since 1984. "
  "A book like that gets its leasing and repair calls at all hours.\n\n"
  "I'm Kenneth Lionel and Auctus is my company. I put in AI that picks up after-hours calls, handles the routine ones and texts you only when something needs you.\n\n"
  "Would Friday the 23rd at 1 or Saturday the 24th at 10 work? The call is free."),
 ("real estate", "gebroe-hammer-associates", "gpine@gebroehammer.com", "Multifamily packages in Bergen and Hudson",
  "Greg,\n\nThirteen years selling multifamily across Bergen and Hudson means every listing starts with rent rolls, operating statements "
  "and a buyer list rebuilt for that deal.\n\n"
  "Kenneth Lionel here, from Auctus. We use AI to turn a seller's rent roll and statements into a first draft of the offering package, then log each buyer follow-up, "
  "so your hours go to the phone.\n\n"
  "Got time Friday afternoon at 3:30, or Saturday at 12:30?"),
 ("real estate", "harborview-properties", "dk@hvp.com", "Echo Bay is inside 10801",
  "Dale,\n\nEcho Bay puts HarborView inside New Rochelle 10801, which the state's lead registry now covers. "
  "Add Riverhill, Tarryhill and Purdy Lodge and the compliance calendar is already crowded.\n\n"
  "I'm Kenneth. Auctus installs AI that keeps registrations, tenant notices and the three year recertifications on time for each building, "
  "with your staff signing off rather than tracking.\n\n"
  "Are you free Friday the 23rd at 9 or Saturday the 24th at 2:30 for 20 minutes?"),
]


def main() -> int:
    verified = send_gate.load_verified_recipients("auctus")
    missing = [to for _, _, to, _, _ in M if to.lower() not in verified]
    if missing:
        print("ABORT: not in the gate's verified set:", missing)
        return 2
    if len(M) != 20 or len({m[2].lower() for m in M}) != 20:
        print("ABORT: need 20 distinct recipients, have", len(M))
        return 2
    msgs = []
    for vert, slug, to, subj, body in M:
        n = len(re.findall(r"[a-z0-9']+", body.lower()))
        msgs.append({"lead_slug": slug, "to": to, "subject": subj,
                     "body": body + "\n" + link(slug) + SIGN,
                     "vertical": vert, "core_words": n, "provenance": verified[to.lower()],
                     "campaign": "em-1019-sprint"})
    out = {"from": "kenneth@auctussystemsops.com", "built": "2026-10-19", "status": "STAGED, not sent",
           "messages": msgs}
    (HERE / "outbox.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    for m in msgs:
        print(f"{m['core_words']:>3}w  {m['vertical']:<11} {m['to']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
