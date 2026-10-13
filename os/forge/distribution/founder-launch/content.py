"""Every postable word in the founder launch kit, in one place, so the slop gate and the X length
check read exactly what Kenneth pastes. build_days.py turns this into days/day-NN.md, links.md and
the plan table. Edit copy HERE, then rebuild; never hand-edit the generated day packs.

Facts: every number below is listed in checks/CHECKS.md with its source (VERIFY.md row or a fresh
first-party re-check in checks/recheck*.json). Placeholders MUSTER_FORM_ID / WARRANT_FORM_ID are
filled by capture/set_form_ids.py.
"""

M = "https://tally.so/r/MUSTER_FORM_ID"
W = "https://tally.so/r/WARRANT_FORM_ID"
NIA = "Not investment advice."
NLA = "Not legal advice."
A = "founder-launch/assets/out/"


def link(venture, src, day):
    return "%s?src=%s&p=%s" % (M if venture == "MUSTER" else W, src, day)


# ------------------------------------------------------------------ X profile pieces (X-ACCOUNT-KIT)
X_BIO = ("Math finance @ Seton Hall. Testing two ventures in public before any code: "
         "MUSTER (defense contract data) and WARRANT (EU cyber law). Sources on every number.")

PINNED = [
    "I'm Kenneth, a math finance student at Seton Hall. I'm testing two startup ideas in public before "
    "writing any product code.\n\nIf the right people don't sign up, I stop that idea and say so here. "
    "What they are and how I'll know:",
    "MUSTER traces US defense contract dollars to the public company that gets them.\n\nExample: over 90 days "
    "the Pentagon obligated $8.7B to General Dynamics counting its shipyards, and $2.8B if you only match its "
    "name.\n\nCommentary on public data. " + NIA,
    "WARRANT is for software and device makers on the EU Cyber Resilience Act clock.\n\nSince 11 Sept 2026 "
    "an actively exploited vulnerability means an early warning in 24 hours and a final report 14 days after "
    "a fix exists. Concept stage, no customers.",
    "Rules I hold myself to: a source on every number. MUSTER never says buy or sell. WARRANT never files a "
    "report for anyone and never asks for your files. I post what fails, too.",
    "Each one has a signup, and the count decides what happens next.\n\nMUSTER weekly tape: "
    + link("MUSTER", "x", "pin") + "\nWARRANT, get notified: " + link("WARRANT", "x", "pin"),
]

# ------------------------------------------------------------------ the 14 days
DAYS = [
    # ---------------------------------------------------------------- D01 MUSTER
    dict(n=1, date="Wed 14 Oct 2026", v="MUSTER", theme="The shipyards that don't say their parent",
         stock=["GD"],
         extra_x="Post the pinned thread from X-ACCOUNT-KIT.md section 6 first and pin it. Then this post.",
         x=dict(media=A + "x-chart-gd-1600x900.png", posts=[
             "The Pentagon obligated $8.7B to General Dynamics in 90 days (12 Apr to 10 Jul). Or $2.8B.\n\n"
             "Both are right. Electric Boat, Bath Iron Works and NASSCO don't have General Dynamics in their legal "
             "names, so a name search misses most of the money.\n\n" + NIA]),
         x_reply="Source: usaspending.gov, DoD awards A-D, queried 13 Oct. The record runs about 90 days behind.\n\n"
                 "I'm building MUSTER to trace every line to the company. Weekly tape: " + link("MUSTER", "x", "d01"),
         li=dict(media=A + "x-chart-gd-1600x900.png", text=
             "Bath Iron Works was obligated $1.51 billion on May 6 for \"construction of DDG 51 ship\" "
             "(contract N0002423C2305, mod P00022).\n\n"
             "Search the Defense Department's contract records for \"General Dynamics\" and you miss it. Bath Iron "
             "Works, Electric Boat and NASSCO sit under General Dynamics in USAspending's parent field, but none of "
             "their legal names says so.\n\n"
             "Over the 90 days to July 10, General Dynamics shows $8.7B of obligations when I count those "
             "parent-field matches. Count only recipients with \"General Dynamics\" in the legal name and it's $2.8B. "
             "Same company. The only thing that changed was how I matched names.\n\n"
             "I'm building MUSTER, a tape that maps each DoD obligation to the public company that receives it. It will show "
             "both numbers, with the source of every match.\n\n" + NIA),
         li_comment="The weekly tape, when it ships: " + link("MUSTER", "li", "d01") + "\n\nSource for every number "
                    "above: usaspending.gov, DoD awards A-D, 12 Apr to 10 Jul 2026, queried 13 Oct 2026.",
         ig=dict(kind="image", assets=[A + "muster-d01-gd.png"], caption=
             "$8.7B or $2.8B. Same company, same 90 days.\n\n"
             "General Dynamics' shipyards (Electric Boat, Bath Iron Works, NASSCO) don't carry its name in the "
             "contract record. Match by name and most of the money disappears.\n\n"
             "I'm building MUSTER to trace each defense dollar to the company that gets it. Weekly tape: link in bio.\n\n"
             "Source: usaspending.gov, 12 Apr to 10 Jul 2026. " + NIA + "\n\n#defense #investing #buildinpublic"),
         facts=["GD-90d", "BIW-row", "lag"]),

    # ---------------------------------------------------------------- D02 WARRANT
    dict(n=2, date="Thu 15 Oct 2026", v="WARRANT", theme="The clock, and why in public",
         x=dict(media=None, posts=[
             "Since 11 Sept 2026, a company selling software products into the EU has a legal clock when a "
             "vulnerability is actively exploited:\n\n24 hours: early warning\n72 hours: main notification\n"
             "14 days after a fix exists: final report\n\nArticle 14, EU Cyber Resilience Act.",
             "Tools now track that clock. The slow part is the middle. Is it really exploited? Is it in the build "
             "you shipped? Can you prove the fix closed it?\n\nI'm testing whether that middle is a business. It's "
             "called WARRANT. Concept stage, no customers.",
             "I'll post what I find here, with a source on each number, including whatever proves me wrong. "
             + NLA]),
         x_reply="Get notified when there's something to show: " + link("WARRANT", "x", "d02") +
                 "\n\nSource: European Commission summary of Regulation (EU) 2024/2847.",
         li=dict(media=None, text=
             "I'm building WARRANT in public, and here is exactly where it stands: concept stage, no customers, "
             "no team yet, nothing for sale.\n\n"
             "The idea starts with a date. Since 11 September 2026, makers that sell products with software into the "
             "EU must report actively exploited vulnerabilities on a clock: an early warning within 24 hours, a main "
             "notification at 72 hours, and a final report no later than 14 days after a fix or mitigation is "
             "available.\n\n"
             "Tools now track that clock. I think the hard part is what happens between the alert and the final "
             "report, and I want to find out whether that is a real business or just a real problem.\n\n"
             "I'll post the rule, the numbers behind it with a source on each, and what I get wrong. If you work in "
             "product security at a device or software maker, tell me where your process actually breaks.\n\n"
             "Source: European Commission summary of the Cyber Resilience Act, Regulation (EU) 2024/2847. " + NLA),
         li_comment="One email when there's something to show: " + link("WARRANT", "li", "d02"),
         ig=dict(kind="carousel", assets=[A + "warrant-A-clock-%d.png" % i for i in range(1, 8)], caption=
             "The EU's 24-hour clock, in six slides.\n\n"
             "Since 11 September 2026, makers selling software products into the EU owe an early warning within 24 "
             "hours of an actively exploited vulnerability, a main notification at 72 hours, and a final report 14 "
             "days after a fix exists.\n\n"
             "I'm building WARRANT around this clock. Concept stage, no customers yet. Get notified: link in bio.\n\n"
             "Source: European Commission CRA summary. " + NLA + "\n\n#cybersecurity #cyberresilienceact #buildinpublic"),
         alt_reel="F1 (founder video, if you filmed it) can replace the carousel. Same caption, first line swapped.",
         facts=["CRA-clock", "CRA-dates"]),

    # ---------------------------------------------------------------- D03 MUSTER
    dict(n=3, date="Fri 16 Oct 2026", v="MUSTER", theme="One award, two lines",
         stock=["LMT"],
         x=dict(media=A + "muster-d03-lmt.png", posts=[
             "Lockheed Martin, May 29, contract W31P4Q25F0080, mod P00006. Two lines in the public record. One says "
             "$0. The other says $1.17B.\n\nSame award, same day and same modification number, so a tape that keeps "
             "the first line tells you nothing happened.\n\n" + NIA]),
         x_reply="Re-checked against the live USAspending API on 13 Oct (GMLRS and practice rockets, FY25 lot). "
                 "Weekly tape: " + link("MUSTER", "x", "d03"),
         li=dict(media=A + "muster-d03-lmt.png", text=
             "Lockheed Martin, May 29: $1.17 billion on contract W31P4Q25F0080 for GMLRS rockets and the low-cost "
             "reduced-range practice rocket.\n\n"
             "Here is the part that cost me an hour. The same award, on the same day, with the same modification "
             "number, shows up as two lines in USAspending's transaction feed. One is $0. The other is $1.17 "
             "billion.\n\n"
             "A tape that grabs the first row reports that nothing happened, and the page still looks fine.\n\n"
             "So every row on MUSTER gets checked against the live API through a second endpoint before it goes on "
             "a page. It's a rule, because this failure is silent: nobody notices until a reader opens the award "
             "page by hand.\n\n" + NIA),
         li_comment="Weekly tape: " + link("MUSTER", "li", "d03") + "\n\nRe-checked 13 Oct 2026 against "
                    "api.usaspending.gov transactions for W31P4Q25F0080.",
         ig=dict(kind="image", assets=[A + "muster-d03-lmt.png"], caption=
             "$0 and $1.17B. Same Lockheed Martin award, same day, same modification number.\n\n"
             "The public transaction feed carries both lines. Grab the first one and your tape says nothing "
             "happened. Every MUSTER row now gets a second check before it's published.\n\n"
             "Weekly tape: link in bio. Source: usaspending.gov. " + NIA + "\n\n#defense #data #buildinpublic"),
         facts=["LMT-row"]),

    # ---------------------------------------------------------------- D04 WARRANT
    dict(n=4, date="Sat 17 Oct 2026", v="WARRANT", theme="Who files",
         x=dict(media=None, posts=[
             "Who files a Cyber Resilience Act report in the EU? A person.\n\nENISA's reporting platform has no API at "
             "launch, so every report goes in through a personal EU Login account with multi-factor sign-in. A maker "
             "can name 1 primary representative. Up to 20 secondary."]),
         x_reply="Source: ENISA Single Reporting Platform FAQ, items 9 and 15. WARRANT is a concept; it would never "
                 "file for anyone. Get notified: " + link("WARRANT", "x", "d04"),
         li=dict(media=None, text=
             "One line in the Cyber Resilience Act changes how you staff for it: the duty covers exploited "
             "vulnerabilities a maker becomes aware of.\n\n"
             "So the first step is a reporting chain. Not a tool. Who are your named representatives on the EU "
             "platform? ENISA allows one primary and up to 20 secondary, each signing in with a personal EU Login "
             "account and multi-factor authentication, which means the chain ends at specific people with working "
             "credentials. Who gets paged first? How long until the message reaches someone who can log in?\n\n"
             "My guess is that many small product teams have never written this chain down. I can't prove it. If "
             "yours is written down, you're ahead.\n\n"
             "Sources: European Commission CRA summary; ENISA Single Reporting Platform FAQ, items 9 and 15. "
             + NLA),
         li_comment="Get notified when WARRANT has something to show: " + link("WARRANT", "li", "d04"),
         ig=dict(kind="reel-or-carousel", assets=["founder-launch/reels/out/cd-clock.mp4"],
                 fallback=[A + "warrant-B-who-files-%d.png" % i for i in range(1, 7)], caption=
             "Who files a report to the EU when a vulnerability is being exploited? A named person. The platform has "
             "no API at launch.\n\n"
             "1 primary representative, up to 20 secondary, each on a personal EU Login with multi-factor sign-in. "
             "Write the chain down before you need it.\n\n"
             "WARRANT is a concept being built to prepare the call and the draft. It never files. Get notified: link "
             "in bio.\n\nSource: ENISA SRP FAQ. " + NLA + "\n\n#cybersecurity #infosec #buildinpublic"),
         reel_caption_note="If the reel is cd-clock.mp4 (R1), use the R1 caption in REELS.md instead.",
         facts=["SRP-api", "SRP-reps", "CRA-aware"]),

    # ---------------------------------------------------------------- D05 MUSTER
    dict(n=5, date="Sun 18 Oct 2026", v="MUSTER", theme="$3.03 billion, one line",
         stock=["BA"],
         x=dict(media=A + "muster-d05-ba.png", posts=[
             "$3.03B in one line.\n\nThe Navy obligated it to Boeing on May 27 (contract N0001924C0025): P-8A Lot 13 "
             "definitization, aircraft for Canada, Germany, the US Navy and Singapore, plus an option aircraft for "
             "Norway.\n\n" + NIA]),
         x_reply="It's the largest single line in my 90-day pull. Source: usaspending.gov, re-checked 13 Oct. "
                 "Weekly tape: " + link("MUSTER", "x", "d05"),
         li=dict(media=A + "muster-d05-ba.png", text=
             "$3.03 billion. One line.\n\n"
             "On May 27 the Navy obligated that to Boeing on contract N0001924C0025. The record reads \"P-8A Lot 13 "
             "definitization\", covering aircraft for Canada, Germany, the US Navy and Singapore, plus an option "
             "aircraft for Norway. No other line in my 90-day pull is bigger.\n\n"
             "An obligation is the government committing money, not revenue landing. The two run on different "
             "clocks, and that gap is why I read the record at all.\n\n"
             "I'm building MUSTER, a tape that maps each DoD obligation to the public company that receives it, with a link "
             "to the award page on every row. A&D analysts: where do you check a number like this first?\n\n" + NIA),
         li_comment="Weekly tape: " + link("MUSTER", "li", "d05") + "\n\nSource: usaspending.gov award "
                    "N0001924C0025, mod PZ0001, re-checked 13 Oct 2026.",
         ig=dict(kind="image", assets=[A + "muster-d05-ba.png"], caption=
             "$3.03B, one line, May 27. Boeing, P-8A Lot 13: aircraft for Canada, Germany, the US Navy and "
             "Singapore.\n\n"
             "An obligation is the Navy committing money. Revenue shows up later, sometimes years later. MUSTER "
             "reads the commitment.\n\n"
             "Weekly tape: link in bio. Source: usaspending.gov. " + NIA + "\n\n#defense #aerospace #buildinpublic"),
         facts=["BA-row"]),

    # ---------------------------------------------------------------- D06 WARRANT
    dict(n=6, date="Mon 19 Oct 2026", v="WARRANT", theme="There is no API",
         x=dict(media=None, posts=[
             "You can't automate a report to the EU.\n\nENISA's platform for Cyber Resilience Act reports has no API "
             "at launch. A named person signs in and files.\n\nThat's their job. No vendor should promise otherwise, "
             "and software's part is the call, the draft and the evidence before it."]),
         x_reply="Source: ENISA SRP FAQ, item 15 (\"no API will be provided at the initial release\"). WARRANT "
                 "never files. Get notified: " + link("WARRANT", "x", "d06"),
         li=dict(media=None, text=
             "The EU's reporting platform has no API.\n\n"
             "Cyber Resilience Act vulnerability reports go to ENISA's Single Reporting Platform. Per ENISA's own "
             "FAQ, no API is provided at the initial release. Reports are entered by a maker's named "
             "representatives, signed in with EU Login and multi-factor authentication: one primary and up to 20 "
             "secondary.\n\n"
             "What that means for anyone building here: nobody can promise to file for you, and nobody should. The "
             "people you name file the report. The software's job is the work before that, meaning the call, the "
             "draft and the evidence.\n\n"
             "That's the line I'm drawing for WARRANT. Your representatives file. WARRANT never does.\n\n"
             "Source: ENISA, Single Reporting Platform FAQ, items 9 and 15. " + NLA),
         li_comment="Get notified: " + link("WARRANT", "li", "d06"),
         ig=dict(kind="reel", assets=["2026-10-13/reels/out/cd-noapi.mp4"], caption=
             "You can't automate a report to the EU. ENISA's reporting platform has no API at launch; a named "
             "person with an EU Login files every one.\n\n"
             "The median time to fully fix a known-exploited vulnerability was 43 days in Verizon's 2026 report, up "
             "from 32. Two different measures: 24 hours is the warning deadline, 43 days is how long fixes take. "
             "The gap is the work.\n\n"
             "WARRANT is a concept, no customers yet. Get notified: link in bio.\n\n"
             "Sources: ENISA SRP FAQ; Verizon DBIR 2026 via Dark Reading. " + NLA
             + "\n\n#cybersecurity #infosec #buildinpublic"),
         facts=["SRP-api", "SRP-reps", "DBIR-43"]),

    # ---------------------------------------------------------------- D07 MUSTER
    dict(n=7, date="Tue 20 Oct 2026", v="MUSTER", theme="A small-cap's biggest line",
         stock=["AVAV"],
         x=dict(media=A + "muster-d07-avav.png", posts=[
             "One Army order for AeroVironment on June 3: $117.3M for battalion recon drones.\n\nIts revenue for the "
             "year ended April 30 was $1.98B, so that's 5.9% of a year in one line. For a prime it rounds to nothing.\n\n"
             + NIA]),
         x_reply="Sources: usaspending.gov W58RGZ26F0334; AeroVironment 10-K. Both re-checked 13 Oct. Weekly tape: "
                 + link("MUSTER", "x", "d07"),
         li=dict(media=A + "muster-d07-avav.png", text=
             "AeroVironment, June 3, Army: $117.3 million \"in support of TUAS battalion reconnaissance UAV "
             "requirement\" (W58RGZ26F0334).\n\n"
             "Its revenue for the fiscal year ended April 30, 2026 was $1.98 billion, per its 10-K. One action "
             "equals 5.9% of that.\n\n"
             "For a diversified prime, a single award rounds to nothing. For a company this size it can matter. So "
             "here is my bet: a contract tape is more useful for the $1B to $5B names than for Lockheed. That's a "
             "hypothesis, not a result, and I wrote the test down before running anything.\n\n" + NIA),
         li_comment="Weekly tape: " + link("MUSTER", "li", "d07") + "\n\nSources: usaspending.gov W58RGZ26F0334; "
                    "SEC 10-K, fiscal year ended 30 Apr 2026. Both re-checked 13 Oct 2026.",
         ig=dict(kind="image", assets=[A + "muster-d07-avav.png"], caption=
             "5.9% of a year's revenue in one Army order. AeroVironment, June 3, $117.3M, against $1.98B for the "
             "fiscal year ended April 30.\n\n"
             "For a prime, one award is noise. For a company this size it is a real share of the year. That's the "
             "hypothesis MUSTER is testing.\n\n"
             "Weekly tape: link in bio. Sources: usaspending.gov, SEC 10-K. " + NIA + "\n\n#defense #smallcaps #buildinpublic"),
         facts=["AVAV-row", "AVAV-rev"]),

    # ---------------------------------------------------------------- D08 WARRANT
    dict(n=8, date="Wed 21 Oct 2026", v="WARRANT", theme="43 days",
         x=dict(media=None, posts=[
             "43 days. That was the median time to fully fix a known-exploited vulnerability in Verizon's 2026 "
             "report, up from 32 a year earlier.\n\nThe EU's final report is due 14 days after a fix exists, so its "
             "clock doesn't start at day 43. But the slow step is plainly the fix."]),
         x_reply="Source: Verizon DBIR 2026 as quoted by Help Net Security and Dark Reading (I haven't read the "
                 "PDF). Get notified: " + link("WARRANT", "x", "d08"),
         li=dict(media=None, text=
             "43 days.\n\n"
             "That's the median time from detection to full fix for a known-exploited vulnerability (CISA's KEV "
             "list) in Verizon's 2026 report, up from 32 days a year earlier. Verizon's authors put it as \"almost "
             "two weeks longer than last year's 32 days.\"\n\n"
             "Now set it next to the Cyber Resilience Act's final report, which is due no later than 14 days after a "
             "fix or mitigation is available. The clock doesn't start at day 43. But the fix is plainly the slow "
             "step, and the final report needs proof behind it.\n\n"
             "I no longer think detection is where the gap is. Fixing, and proving it's fixed, is.\n\n"
             "One caution: I read this through Help Net Security and Dark Reading quoting the report, not the PDF, "
             "and it covers organizations' own environments, not every product a maker ships.\n\n" + NLA),
         li_comment="Get notified: " + link("WARRANT", "li", "d08") + "\n\nSources: Verizon DBIR 2026 via Help Net "
                    "Security and Dark Reading; European Commission CRA summary.",
         ig=dict(kind="reel-or-carousel", assets=["founder-launch/reels/out/cd-earlywarning.mp4"],
                 fallback=[A + "warrant-B-who-files-%d.png" % i for i in range(1, 7)], caption=
             "What does a 24-hour warning actually need? Four things: triage (is it exploited, is it in your build), "
             "a drafted warning, a tested fix, and proof it's closed.\n\n"
             "Your named representative files every report. WARRANT never files. This is design intent at concept "
             "stage, not a live service.\n\n"
             "Get notified: link in bio. " + NLA + "\n\n#cybersecurity #productsecurity #buildinpublic"),
         reel_caption_note="This caption fits R3 (cd-earlywarning.mp4). If R3 isn't rendered and carousel B wasn't "
                           "used on day 4, post carousel B with the day-4 caption. If both are gone, skip Instagram today.",
         facts=["DBIR-43", "CRA-clock"]),

    # ---------------------------------------------------------------- D09 MUSTER
    dict(n=9, date="Thu 22 Oct 2026", v="MUSTER", theme="When the description isn't the money",
         stock=["NOC"],
         x=dict(media=A + "muster-d09-noc.png", posts=[
             "Northrop Grumman, June 16: $438.3M obligated on contract SPRPA119FE31N, mod P00022, and the record "
             "describes it as \"Admin modification to change DCMA name.\"\n\nEither the text is stale or the money "
             "rode along unexplained. Which one? Unknown.\n\n" + NIA]),
         x_reply="Source: usaspending.gov SPRPA119FE31N, re-checked 13 Oct. MUSTER prints the description next to "
                 "the amount for this reason. Weekly tape: " + link("MUSTER", "x", "d09"),
         li=dict(media=A + "muster-d09-noc.png", text=
             "Northrop Grumman, June 16, Defense Logistics Agency: $438.3 million on SPRPA119FE31N, mod P00022.\n\n"
             "The record's own description: \"Admin modification to change DCMA name.\"\n\n"
             "Either the text is stale, or the dollars are a funding line the modification carried along without "
             "saying so. I can't tell from the public record, and I won't guess.\n\n"
             "A tape sorted by dollars floats this row to the top, which is why MUSTER prints the description next "
             "to the amount. Descriptions are free text typed by contracting officers. Hints. Not facts.\n\n" + NIA),
         li_comment="Weekly tape: " + link("MUSTER", "li", "d09") + "\n\nSource: usaspending.gov SPRPA119FE31N, "
                    "re-checked 13 Oct 2026.",
         ig=dict(kind="image", assets=[A + "muster-d09-noc.png"], caption=
             "$438.3M obligated to Northrop Grumman on June 16. The description on the record: \"Admin modification "
             "to change DCMA name.\"\n\n"
             "Contract descriptions are free text. Read them as hints, never as facts, and keep the amount and the "
             "words side by side.\n\n"
             "Weekly tape: link in bio. Source: usaspending.gov. " + NIA + "\n\n#defense #data #buildinpublic"),
         facts=["NOC-row"]),

    # ---------------------------------------------------------------- D10 WARRANT
    dict(n=10, date="Fri 23 Oct 2026", v="WARRANT", theme="245, not a flood",
         x=dict(media=A + "warrant-d10-245.png", posts=[
             "245: known-exploited vulnerabilities CISA added to its catalog in 2025, across 99 vendors, by my count "
             "of the public feed.\n\nSo a product team's daily question is rarely what's on fire. It's whether the "
             "fire touches the build you shipped, on a 24-hour clock. Narrower."]),
         x_reply="Source: CISA KEV JSON feed, entries dated 2025, counted 13 Oct 2026. Get notified: "
                 + link("WARRANT", "x", "d10"),
         li=dict(media=A + "warrant-d10-245.png", text=
             "245 entries.\n\n"
             "That's how many vulnerabilities CISA added to its Known Exploited Vulnerabilities catalog in 2025, "
             "across 99 vendors, by my own count of the public feed.\n\n"
             "It's a useful reality check for anyone sizing the Cyber Resilience Act problem, and I needed it. My "
             "read, not a measured fact: a typical maker isn't drowning in exploited flaws in its own code. The hits "
             "that matter more often sit in components it ships, such as an embedded Linux, a web server or a crypto "
             "library.\n\n"
             "So the daily question for a product security team is rarely \"what's on fire.\" It's \"does that fire "
             "touch our build?\" That one is narrower. It can be answered, and it carries a 24-hour clock.\n\n"
             "Source: CISA KEV JSON feed, 2025 additions, counted 13 Oct 2026. " + NLA),
         li_comment="Get notified: " + link("WARRANT", "li", "d10"),
         ig=dict(kind="image", assets=[A + "warrant-d10-245.png"], caption=
             "245 known-exploited vulnerabilities joined CISA's catalog in 2025, across 99 vendors. I counted the "
             "public feed.\n\n"
             "My read: most makers face a few \"is it in our build?\" calls a year, not a flood. That changes what's "
             "worth building.\n\n"
             "Get notified: link in bio. Source: CISA KEV feed. " + NLA + "\n\n#cybersecurity #infosec #buildinpublic"),
         facts=["KEV-245"]),

    # ---------------------------------------------------------------- D11 MUSTER
    dict(n=11, date="Sat 24 Oct 2026", v="MUSTER", theme="Two shipyards, one day",
         stock=["GD", "HII"],
         x=dict(media=A + "muster-d11-ddg.png", posts=[
             "May 6: the Navy obligated $2.84B across two DDG 51 destroyer mods, one to Bath Iron Works (General "
             "Dynamics), one to Huntington Ingalls.\n\nObligation is the Navy committing money. HII's revenue for all "
             "of 2025 was $12.5B, earned over years of construction.\n\n" + NIA]),
         x_reply="Sources: usaspending.gov N0002423C2305 and N0002423C2307; HII 10-K. Re-checked 13 Oct. Weekly tape: "
                 + link("MUSTER", "x", "d11"),
         li=dict(media=A + "muster-d11-ddg.png", text=
             "May 6: Huntington Ingalls Incorporated, $1.32 billion, \"construction of DDG 51 ship\", contract "
             "N0002423C2307, mod P00026.\n\n"
             "Add the Bath Iron Works line from the same day and the Navy obligated $2.84 billion across two "
             "destroyer mods. Two yards, one day.\n\n"
             "An obligation is the Navy committing money. It isn't revenue. HII's last 10-K shows $12.5 billion for "
             "fiscal 2025, and money like this arrives over years of construction. The gap between those two clocks "
             "is the reason to read obligations at all.\n\n" + NIA),
         li_comment="Weekly tape: " + link("MUSTER", "li", "d11") + "\n\nSources: usaspending.gov N0002423C2305 and "
                    "N0002423C2307; SEC 10-K, fiscal 2025. Re-checked 13 Oct 2026.",
         ig=dict(kind="reel-or-image", assets=["founder-launch/reels/out/cd-muster.mp4"],
                 fallback=[A + "muster-d11-ddg.png"], caption=
             "Two destroyer mods, one day: $2.84B on May 6. $1.51B to Bath Iron Works (General Dynamics), $1.32B to "
             "Huntington Ingalls.\n\n"
             "That's the Navy committing money. Revenue arrives over years of construction. MUSTER reads the "
             "commitment and links every line to its award.\n\n"
             "Weekly tape: link in bio. Source: usaspending.gov. " + NIA + "\n\n#defense #shipbuilding #buildinpublic"),
         reel_caption_note="If cd-muster.mp4 (R4) is rendered, post it with the R4 caption in REELS.md and keep the "
                           "card for a Story.",
         facts=["BIW-row", "HII-row", "HII-rev"]),

    # ---------------------------------------------------------------- D12 WARRANT
    dict(n=12, date="Sun 25 Oct 2026", v="WARRANT", theme="Run the drill",
         x=dict(media=None, posts=[
             "A 24-hour drill any device maker can run once:\n\nPick a real, public, known-exploited vulnerability "
             "in a component you plausibly ship. Start a stopwatch when the alert lands. Stop it when a drafted early "
             "warning is in front of your named representative.",
             "What it shows fast: who got the alert, and who was supposed to. Whether your records say the component "
             "is in the shipped build. Whether your representative's EU Login and MFA work at 6am.\n\nYour time is "
             "the result. " + NLA]),
         x_reply="Public information only; nobody should send their files to anyone for this. Get notified: "
                 + link("WARRANT", "x", "d12"),
         li=dict(media=None, text=
             "A 24-hour drill I'd want every device maker to run once.\n\n"
             "Pick one real, public, known-exploited vulnerability in a component you plausibly ship. Start a "
             "stopwatch when the alert lands. Stop it when a drafted early warning is in front of your named "
             "representative.\n\n"
             "It answers three things fast. Who got the alert, and who was supposed to? Could you say, from your own "
             "records and without guessing, whether the vulnerable component is in the build you actually shipped? "
             "Does the login work at 6am?\n\n"
             "Run it on paper with public information only. Your time is the result. The gap is what WARRANT is "
             "being built for, and it's a concept, with nothing running yet.\n\n"
             "Sources: CISA Known Exploited Vulnerabilities catalog; ENISA Single Reporting Platform FAQ. " + NLA),
         li_comment="Get notified when WARRANT has something to show: " + link("WARRANT", "li", "d12"),
         ig=dict(kind="carousel", assets=[A + "warrant-D-drill-%d.png" % i for i in range(1, 8)], caption=
             "Run a 24-hour drill this week. Six questions, thirty minutes, no tools, public information only.\n\n"
             "Start the stopwatch at the alert, not at the meeting someone calls about it, and stop it when a drafted "
             "early warning reaches the person who files. Your time is the result.\n\n"
             "WARRANT is a concept, nothing running yet. Get notified: link in bio. " + NLA
             + "\n\n#cybersecurity #productsecurity #buildinpublic"),
         alt_reel="F2 (founder video 'The drill nobody has run', if filmed) can replace the carousel.",
         facts=["SRP-reps", "KEV-source"]),

    # ---------------------------------------------------------------- D13 MUSTER
    dict(n=13, date="Mon 26 Oct 2026", v="MUSTER", theme="The catch, and what would prove me wrong",
         stock=[],
         x=dict(media=A + "muster-d13-lag.png", posts=[
             "The catch with public defense contract data: it's late. On 13 Oct the newest actions for most of the "
             "20 companies I track were dated around 10 July.\n\nSo any tape built on it has to print its as-of date "
             "on every page. MUSTER does.",
             "What would prove MUSTER wrong:\n\n1. My pre-registered test finds obligations tell you nothing the "
             "market hasn't priced.\n2. Analysts say they already get this from tools they pay for.\n3. Nobody whose "
             "job is defense names signs up for the weekly tape.\n\n" + NIA]),
         x_reply="Weekly tape, and the count decides number 3: " + link("MUSTER", "x", "d13"),
         li=dict(media=A + "muster-d13-lag.png", text=
             "The catch with public defense contract data: it's late.\n\n"
             "On 13 October I pulled the newest Defense Department contract actions for the 20 companies I track. "
             "For most of them the newest date was around July 10. USAspending runs about 90 days behind, so a "
             "daily tape built on it is really a tape of three months ago. Every MUSTER page prints its as-of date "
             "for that reason.\n\n"
             "Here is what would prove MUSTER wrong, written down before the results:\n"
             "1. My pre-registered test finds obligations tell you nothing about revenue or returns that the market "
             "hasn't already priced.\n"
             "2. Analysts tell me they already get this from tools they pay for.\n"
             "3. Nobody whose job covers defense names signs up for the weekly tape.\n\n"
             "Number 3 is being counted right now. If it fails, I'll say so here.\n\n" + NIA),
         li_comment="Weekly tape: " + link("MUSTER", "li", "d13") + "\n\nSource: usaspending.gov, newest action "
                    "date per company, pulled 13 Oct 2026.",
         ig=dict(kind="image", assets=[A + "muster-d13-lag.png"], caption=
             "About 90 days. That's how far behind the public Defense Department contract record ran when I checked "
             "on 13 October.\n\n"
             "Any tape built on it has to say so. Every MUSTER page prints its as-of date, and I've written down "
             "what would prove the whole idea wrong.\n\n"
             "Weekly tape: link in bio. Source: usaspending.gov. " + NIA + "\n\n#defense #data #buildinpublic"),
         facts=["lag", "test-plan"]),

    # ---------------------------------------------------------------- D14 WARRANT
    dict(n=14, date="Tue 27 Oct 2026", v="WARRANT", theme="What would prove me wrong",
         x=dict(media=A + "warrant-d14-wrong.png", posts=[
             "What would prove WARRANT wrong:\n\n1. Makers say a cheap workflow tool plus an occasional consultant is "
             "enough.\n2. Nobody will put a price on it.\n3. The people who could run it well don't want to.\n4. The "
             "rule gets read so narrowly that almost nobody files.",
             "I'd rather post this now than find it out later, after a year of building the wrong thing. Concept "
             "stage. No customers, no team. If any of the four turns out true, I'll say so here."]),
         x_reply="Get notified: " + link("WARRANT", "x", "d14"),
         li=dict(media=None, text=
             "What would prove me wrong about WARRANT.\n\n"
             "I'd rather publish this now than discover it later.\n\n"
             "1. Makers tell me an inexpensive workflow tool plus an occasional consultant is enough. Then there's "
             "no business in the judgment-and-fix middle.\n"
             "2. Nobody will put a price on it. Free interest counts for nothing; a signed commitment with a price "
             "does.\n"
             "3. The people who could run it well don't want to. This needs real product security experience that "
             "I don't have.\n"
             "4. The rule gets read so narrowly that almost nobody has to file.\n\n"
             "Concept stage. No customers. No team yet. If any of those four turns out true, I'll say so here.\n\n"
             + NLA),
         li_comment="Get notified: " + link("WARRANT", "li", "d14"),
         ig=dict(kind="image", assets=[A + "warrant-d14-wrong.png"], caption=
             "Four things that would prove WARRANT wrong, posted before I know the answers.\n\n"
             "Cheap tools turn out to be enough. Nobody will name a price. The right people don't want to run it. Or "
             "the rule gets read so narrowly that almost nobody files.\n\n"
             "Concept stage, no customers, no team yet. Get notified: link in bio. " + NLA
             + "\n\n#founder #cybersecurity #buildinpublic"),
         alt_reel="F3 (founder video 'I almost built this for ships', if filmed) can replace the card.",
         facts=[]),
]

# ------------------------------------------------------------------ reels, re-pointed at the founder account
# Old captions (distribution/2026-10-13/reels/captions.md) were written under the superseded
# "no link, no capture" gate. These replace their endings with the decision's capture lines.
REELS = [
    dict(id="R1", file="founder-launch/reels/out/cd-clock.mp4", status="QUEUED (render-queue.ps1)", v="WARRANT",
         who="faceless", slot="day 4, Instagram", cover="24h / 72h / 14 days",
         ig="The EU started a clock on 11 September 2026.\n\nIf a software product you sell has an actively exploited "
            "vulnerability, you owe an early warning in 24 hours, a main notification in 72 hours, and a final report "
            "14 days after a fix or mitigation exists. That's Article 14 of the Cyber Resilience Act.\n\nI'm building "
            "WARRANT around one question: who beats that clock? Concept stage, no customers yet. Get notified: link in "
            "bio.\n\nSource: European Commission CRA summary. " + NLA + "\n\n#cyberresilienceact #cybersecurity #buildinpublic",
         li="Since 11 September 2026, makers of products with software that sell into the EU have a legal reporting "
            "clock: 24 hours for an early warning of an actively exploited vulnerability, 72 hours for the main "
            "notification, and a final report 14 days after a fix or mitigation is available.\n\nTracking tools exist. "
            "The hard middle is deciding whether it's really exploited and in your build, fixing it, and proving it's "
            "closed. That's what I'm building WARRANT to do. It's a concept with no customers yet. Link to get notified "
            "is in the comments.\n\nSource: European Commission CRA summary. " + NLA,
         x="The EU started a 24-hour clock on 11 Sept 2026. Exploited vulnerability in a product you sell there? Early "
           "warning in 24 hours, final report 14 days after a fix exists.\n\nI'm building WARRANT around beating that "
           "clock. Concept stage. " + NLA),
    dict(id="R2", file="2026-10-13/reels/out/cd-noapi.mp4", status="RENDERED (frame-checked 10-13)",
         v="WARRANT", who="faceless", slot="day 6, Instagram (caption in day-06.md)", cover="0 APIs",
         ig="(day-06.md carries this reel's Instagram caption.)",
         li="Two facts I keep coming back to on the Cyber Resilience Act. ENISA's reporting platform has no API at "
            "launch, so named people file every report by hand, signed in with EU Login and multi-factor "
            "authentication. And the median time to fully fix a known-exploited vulnerability was 43 days in Verizon's "
            "2026 report, up from 32.\n\nDifferent measures, same lesson: the deadline is short and the work is long. "
            "WARRANT is a concept aimed at the work in between. No customers yet; the link to get notified is in the "
            "comments.\n\nSources: ENISA SRP FAQ; Verizon DBIR 2026 via Dark Reading. " + NLA,
         x="You can't automate a report to the EU: the platform has no API at launch, and a named person files.\n\n"
           "Median time to fully fix a known-exploited bug: 43 days (Verizon 2026). Warning deadline: 24 hours. "
           "Different measures. The gap is the work."),
    dict(id="R3", file="founder-launch/reels/out/cd-earlywarning.mp4", status="QUEUED (render-queue.ps1)", v="WARRANT",
         who="faceless", slot="day 8, Instagram (caption in day-08.md)", cover="Triage. Warn. Fix. Prove.",
         ig="(day-08.md carries this reel's Instagram caption.)",
         li="The four steps I'm designing WARRANT around: triage (AI drafts the exploited-and-in-your-build call, a "
            "person confirms), warn (a drafted early warning for your representative), fix (built and tested), and "
            "prove (a report pack with evidence the fix is closed).\n\nYour named representatives review and file "
            "everything. WARRANT never files on your behalf. This is design intent at concept stage, not a live "
            "service. " + NLA,
         x="What a 24-hour warning needs: triage (exploited, and in your build?), a drafted warning, a tested fix, "
           "proof it's closed.\n\nYour representative files. WARRANT never does. Design intent, concept stage."),
    dict(id="R4", file="founder-launch/reels/out/cd-muster.mp4", status="QUEUED (render-queue.ps1, CdClock + cd-muster.props.json)",
         v="MUSTER", who="faceless", slot="day 11, Instagram", cover="$8.7B or $2.8B",
         ig="Same company. $8.7B or $2.8B.\n\nOver 90 days the Pentagon obligated $8.7B to General Dynamics counting the "
            "shipyards USAspending lists under it, and $2.8B counting only names that say General Dynamics. Electric "
            "Boat, Bath Iron Works and NASSCO carry their own names.\n\nMUSTER traces every line to the company. Weekly "
            "tape: link in bio.\n\nSource: usaspending.gov, 12 Apr to 10 Jul 2026. " + NIA + "\n\n#defense #data #buildinpublic",
         li="A 25-second version of the General Dynamics matching problem: $8.7B or $2.8B over the same 90 days, "
            "depending only on whether you count the shipyards that don't carry the parent's name.\n\nMUSTER shows both "
            "numbers and the source of every match. Weekly tape link in the comments.\n\nSource: usaspending.gov, 12 Apr "
            "to 10 Jul 2026, queried 13 Oct 2026. " + NIA,
         x="$8.7B or $2.8B. Same company, same 90 days. It depends whether you count the shipyards that don't carry "
           "General Dynamics' name.\n\n" + NIA),
    dict(id="F1", file="(Kenneth films)", status="OPTIONAL, film first", v="WARRANT", who="founder on camera",
         slot="day 2 swap for the carousel", cover="The clock started 11 Sept",
         ig="A law started a clock on 11 September for anyone selling software products into the EU.\n\n24 hours "
            "to warn. 14 days after a fix to prove it's closed. I'm a math finance sophomore, I've read Article 14 line "
            "by line, and I'm building WARRANT around beating that clock instead of tracking it.\n\nConcept stage, no "
            "customers. Get notified: link in bio. " + NLA + "\n\n#founder #cybersecurity #buildinpublic",
         li="I'm a sophomore studying math finance, and I've been reading Article 14 of the EU Cyber Resilience Act "
            "line by line.\n\nThe reporting clock started 11 September: 24 hours for an early warning of an exploited "
            "vulnerability, 14 days after a fix for the final report. Tools track that clock. I'm building WARRANT to "
            "beat it. Concept stage, no customers yet. I'll share the work, including where I'm wrong. " + NLA,
         x="I'm a math finance sophomore building WARRANT, for software makers on the EU's new 24-hour vulnerability "
           "reporting clock. Concept stage, no customers. Here's why I'm reading EU law."),
    dict(id="F2", file="(Kenneth films)", status="OPTIONAL, film first", v="WARRANT", who="founder on camera",
         slot="day 12 swap for the carousel", cover="Who files in 24 hours?",
         ig="Quick test: a bug in your product is being exploited right now. Is it real, and is it in your build? "
            "Somebody decides. Then someone files with the EU, if their login works.\n\nUnder the Cyber Resilience "
            "Act the early warning is due in 24 hours. Walk through the whole drill on paper once, before the day you "
            "need it, using public information only.\n\nDoes your team know who files? Get "
            "notified as I build WARRANT: link in bio. " + NLA + "\n\n#cybersecurity #productsecurity #buildinpublic",
         li="A test for anyone who ships software or connected devices into the EU: if a vulnerability in your product "
            "is actively exploited tomorrow, who decides it's real, who confirms it's in your build, and who files? "
            "Under the Cyber Resilience Act the early warning is due in 24 hours. Does your team have that answer "
            "written down? " + NLA,
         x="A bug in your product is being exploited right now. Clock's running. Is it real, and is it in the build "
           "you shipped? Then a named person has to file with the EU, assuming their EU Login and MFA actually work. "
           "You have 24 hours."),
    dict(id="F3", file="(Kenneth films)", status="OPTIONAL, film first; confirm the maritime line is your own account",
         v="WARRANT", who="founder on camera", slot="day 14 swap for the card", cover="I almost built it for ships",
         ig="I almost built this for ships. Maritime cyber looked big, then the numbers didn't hold. So I moved to a "
            "law that already has a deadline: the EU Cyber Resilience Act.\n\nLesson: find the deadline first. A clock "
            "that's already running beats a market you have to convince. WARRANT is still a concept with no customers. "
            "Get notified: link in bio.\n\n#founder #buildinpublic #startup",
         li="I started this project aimed at maritime cyber and changed direction after doing the sizing work. The "
            "Cyber Resilience Act gave me something maritime didn't: a deadline already in force. Lesson? Find the "
            "deadline first, then the product. WARRANT is a concept, no customers yet.",
         x="I almost built my cyber startup for ships. The sizing didn't hold, so I moved to a law whose deadline was "
           "already running. Lesson: deadline first."),
    dict(id="B1", file="(Kenneth screen-records)", status="RE-POINTED: record the founder hub page once it is live; "
         "the old WARRANT site v4 shows 'Request a readiness review' and must NOT be recorded", v="BOTH",
         who="screen recording", slot="any day after the hub is live", cover="Every claim has a source",
         ig="Two ideas, one page, and no product code yet. Each has a signup, and the count decides whether I build "
            "it.\n\nMUSTER traces defense contract dollars to the company that gets them. WARRANT is a concept for the "
            "EU's 24-hour cyber reporting clock. Links in bio. " + NIA + " " + NLA + "\n\n#buildinpublic #founder #startup",
         li="I'm testing two ideas before writing any product code, and each one has a signup page. Simple rule. If "
            "the right people don't sign up within two weeks, I stop that idea and say so here. Both links are in the "
            "comments.",
         x="Two startup ideas, zero product code, two signup pages. The count decides which one I build."),
    dict(id="B2", file="(Kenneth screen-records)", status="OPTIONAL; label 'ILLUSTRATIVE. SAMPLE DATA.' on screen is "
         "mandatory; check console.html for customer names, real CVE-to-maker pairs, 'compliant' or 'certified' first",
         v="WARRANT", who="screen recording", slot="any WARRANT day", cover="Concept console (sample data)",
         ig="This is what a 24-hour response could look like. Sample data only, not a live customer, not a live "
            "service. Concept stage.\n\nI'm showing it now so the idea can be argued with before it's built. Get "
            "notified: link in bio.\n\n#buildinpublic #founder #cybersecurity",
         li="A look at the concept console for WARRANT. Sample data only. It is not a live service, and I'd rather "
            "show the idea early and get it challenged by people who run product security than polish it alone.",
         x="The WARRANT concept console. Sample data. Not a live service, and I'm showing it early so people who do "
           "this work can argue with it."),
    dict(id="B3", file="(Kenneth screen-records)", status="OPTIONAL; check each opened file for names or emails first",
         v="WARRANT", who="screen recording", slot="any WARRANT day", cover="The claims I refused to make",
         ig="24 documents before one line of product code. The one I'm proudest of is a list of claims I refused to "
            "make: fine amounts, \"we file for you\", competitor names, \"certified\".\n\nBoring on purpose. Get "
            "notified: link in bio.\n\n#buildinpublic #founder #startup",
         li="Before writing product code I wrote 24 documents, including a deck of claims I would not make on the "
            "landing page and an audit of the claims I kept. It slows the start and saves a retraction later.",
         x="24 documents before one line of product code. My favorite is the list of claims I refused to make."),
]

FORM_COPY = {
    "muster-description": "MUSTER maps US defense contract dollars to the public companies that receive them, with a "
        "source on every line. It is a prototype. The data is public, and it runs about 90 days behind. Sign up and "
        "you get the first weekly tape when it ships, then one email a week. Commentary on public records, not "
        "investment advice. Your details are used for this list only; reply \"remove\" to any email and they are deleted.",
    "warrant-description": "WARRANT is a concept for makers on the EU Cyber Resilience Act clock: the call on whether "
        "an exploited vulnerability is in your build, the fix, and the proof it's closed. Concept stage, no customers "
        "yet. Sign up and you get one email when there is something to show, plus build notes at most twice a month. "
        "We never ask for your files or vulnerability data. Not legal advice. Your details are used for this list "
        "only; reply \"remove\" and they are deleted.",
}
