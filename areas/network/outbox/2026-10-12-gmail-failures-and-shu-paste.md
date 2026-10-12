# Gmail failures + SHU Outlook paste, 2026-10-12

Read-only CDP scan of kenneth.lionel73@gmail.com, last 30 days (Sent 74 threads, Drafts 153, 58 mailer-daemon threads). Nothing was clicked, composed or sent in Gmail.

## Why the emails didn't go through

- **2026-10-05:** the scheduled batch hit Gmail's sending limit (37 notices) and Google rejected 9 as "Message blocked".
- **2026-10-10:** it happened again. Google blocked **9** outright: all four BBVA emails that bounced (Bradbury, Kmetyk, Fritz, Cuadrado), Teti (PSC), Vazquez (William Blair) and three E-Club resends (Ankur Patel, Alec, Liat). Six more E-Club/S&T sends hit the limit the same day.
- BBVA that **did** land 10-10: Paez, Onisiforou, Rama Curiel (no bounce).
- "Message blocked" is Google's outbound filter, not a bad address: kenneth.lionel73 is being throttled as a bulk sender. Mackintosh's address is real and was still blocked.

## Still undelivered: 47 recipients, latest attempt failed

| Recipient | Lane | Address | Last try | Why | Subject |
|---|---|---|---|---|---|
| a@anildash.com | e-club | not-in-crm | 2026-10-05 | limit | Seton Hall Oct 20: little indie AIs and student founders |
| angela@aifurnace.co | e-club | not-in-crm | 2026-10-05 | limit | Seton Hall Oct 20: what the AI Furnace sees in NYC founders |
| awl2108@columbia.edu | e-club | not-in-crm | 2026-10-05 | limit | Oct 20 at Seton Hall: which AI founders actually win |
| charlie@brooklynbridge.vc | e-club | not-in-crm | 2026-10-05 | limit | Seton Hall E-Club, Oct 20: AI that makes you more human |
| dave@tanookilabs.com | e-club | not-in-crm | 2026-10-05 | limit | Seton Hall Oct 20: what first-time founders get wrong with AI |
| ethan@mixpeek.com | e-club | not-in-crm | 2026-10-05 | limit | Seton Hall, Oct 20: semantic crons without the idle LLM bill |
| girotra@cornell.edu | e-club | not-in-crm | 2026-10-05 | limit | Seton Hall, Oct 20: AI as an engine, not a decoration |
| karthikn@cs.princeton.edu | e-club | not-in-crm | 2026-10-05 | limit | Oct 20 at Seton Hall: how agents actually ship, from τ-bench |
| ksubbala@stevens.edu | e-club | not-in-crm | 2026-10-05 | limit | Oct 20 at Seton Hall: building startups on AI that still fails |
| aadi.thayyar@jpmorgan.com | s-and-t | pattern | 2026-10-05 | limit | Chennai, and a sponsorship question |
| anthony.rizzo@jpmorgan.com | s-and-t | pattern | 2026-10-05 | blocked | The Friday call I cancelled last November |
| dirk.willer@citi.com | s-and-t | pattern | 2026-10-05 | blocked | Quant Macro versus theme calls: a Seton Hall question |
| lbarker@silvercrestgroup.com | s-and-t | verified | 2026-10-05 | limit | Global Equity Analyst at Silvercrest: coverage split |
| michael.porcaro@lazard.com | s-and-t | pattern | 2026-10-05 | blocked | Three seats inside Lazard, ending in convertibles |
| molly.kramer@santander.us | s-and-t | pattern | 2026-10-05 | limit | Credit Suisse to Santander, three weeks apart |
| opayne@blaylockvan.com | s-and-t | pattern | 2026-10-05 | limit | Why an issuer hires a boutique syndicate |
| phil.mackintosh@nasdaq.com | s-and-t | verified | 2026-10-05 | blocked | From KPMG chartered accountant to Nasdaq |
| r-foltynowicz@waterislandcapital.com | s-and-t | pattern | 2026-10-05 | delayed,other | Antitrust risk inside a Water Island deal spread |
| rachel@provablemarkets.com | s-and-t | pattern | 2026-10-05 | blocked | Rutgers to Barclays to stock loan: one question |
| reha.tutuncu@point72.com | s-and-t | pattern | 2026-10-05 | limit | Which chapter of the optimization book broke first? |
| richard.zobkiw@santander.us | s-and-t | pattern | 2026-10-05 | limit | Santander since 2012, through the SanCap merger |
| robert.torres@santander.us | s-and-t | pattern | 2026-10-05 | blocked | The Strategy Inc ATM, between issuance notices |
| rory.cummings@pgim.com | s-and-t | pattern | 2026-10-05 | blocked | Client relations to PGIM multi-asset PM |
| sbrown@miaxglobal.com | s-and-t | pattern | 2026-10-05 | limit | Susquehanna, PHLX, Nasdaq, PEAK6, then MIAX |
| sneha.parthasarathy@ny.frb.org | s-and-t | pattern | 2026-10-05 | limit | Dollar reserves fell to 56%, so who moved? |
| stephen.liberatore@nuveen.com | s-and-t | pattern | 2026-10-05 | blocked | FIASI's nuclear panel: tenor versus sponsor |
| toby.shea@moodys.com | s-and-t | verified | 2026-10-05 | limit | Chemical engineering, Fletcher, then utilities credit |
| wcollopy@royceinvest.com | s-and-t | pattern | 2026-10-05 | limit | Allianz distribution into Royce research |
| john@unitymanagement.co | unity | not-in-crm | 2026-10-05 | limit | Flight for Nov 19th - Nov 22th |
| alec@bushwickdaily.com | e-club | not-in-crm | 2026-10-10 | blocked | Seton Hall Oct 20: running a Brooklyn newsroom on agents |
| ankur@ankurapatel.io | e-club | not-in-crm | 2026-10-10 | blocked | Seton Hall Oct 20: evals as the moat, from Multimodal |
| ben@espresso.ai | e-club | not-in-crm | 2026-10-10 | limit | Seton Hall, Oct 20: from neural optimizers to a Snowflake bill |
| ckuenne62@princeton.edu | e-club | not-in-crm | 2026-10-10 | limit | Founder personality in an AI-built startup, Oct 20, Seton Hall |
| liat@princeton.edu | e-club | verified | 2026-10-10 | blocked | NJ AI Hub at Seton Hall: AI startup night, Oct 20 |
| nickgu@pioneeringminds.ai | e-club | not-in-crm | 2026-10-10 | limit | Seton Hall Oct 20: the AI-native GTM stack for students |
| proby@work-bench.com | e-club | not-in-crm | 2026-10-10 | limit | Not All Software Is Created Equal, at Seton Hall on Oct 20 |
| tianyi.peng@columbia.edu | e-club | not-in-crm | 2026-10-10 | limit | Oct 20, Seton Hall: from Cimulate to student founders |
| alejandro.cuadrado@bbva.com | s-and-t | verified | 2026-10-10 | blocked | What sovereign ratings taught a currency strategist |
| ashley.teti@psc.com | s-and-t | verified | 2026-10-10 | blocked | Liquidnet training program to head of electronic sales |
| bvazquez@williamblair.com | s-and-t | verified | 2026-10-10 | blocked | Investor relations to the sell-side |
| claramay.bradbury@bbva.com | s-and-t | verified | 2026-10-10 | blocked | Corporate Banking to Credit Desk Strategy in two years |
| david.fritz@bbva.com | s-and-t | verified | 2026-10-10 | blocked | IMF, World Bank, Exante, then a BBVA FX seat |
| tokat-acikel.yesim@principal.com | s-and-t | pattern | 2026-10-10 | limit | SQA treasurer, and the PM seat at Principal |
| volodymyr.kmetyk@bbva.com | s-and-t | verified | 2026-10-10 | blocked | Seton Hall sophomore - Equity Derivatives intern to Equity & ESG Strategy |
| ~~owen.engbretson@ny.frb.org~~ | s-and-t | dead | 10-05 | address not found | Liberty lacrosse, and a repo question |
| ~~rojeda@peak6.com~~ | s-and-t | dead | 10-05 | address not found (wrong format) | Trading U.S. equities overnight: one question |
| ~~vbhansali@longtailalpha.com~~ | s-and-t | dead | 10-05 | wrong address; vb@longtailalpha.com was delivered 10-10 | Tail risk frameworks, from PIMCO to LongTail Alpha |

Also failed on 10-05 and not recoverable from the scan (replies inside an existing thread, no original in Sent): "Re: Seton Hall '29, writing to a Seton Hall '17", "Re: Dresdner M&A to merger arb", "Re: New York by the Numbers". They must be re-sent as replies from Gmail.

## Not pasted, needs you

- **John Gaiters, "Flight for Nov 19th - Nov 22th"** (failed 10-05 on the limit). It carries `Arkansas-to-LA-Flights-Nov19-22-2026.pdf`, and the paste path cannot attach files. Resend by hand.
- **10 E-Club drafts with no recipient** (10-02): The one-person company, to a room of SHU founders (Oct 20); Starting your startup with AI, for Seton Hall students (Oct 20); 2,000 PRs a month: would you tell Seton Hall students how? (Oct 20); Student speaking request: AI products, Seton Hall, Oct 20; Agent-native startups, from the investor side: Seton Hall, Oct 20; AI essentials for founders: Seton Hall Entrepreneurship Club, Oct 20; SivaClaw, told to New Jersey's student founders (Oct 20); 20 minutes with Seton Hall founders on AI-native companies? (Oct 20); Something Big Is Happening, at Seton Hall (Oct 20); Seton Hall Entrepreneurship Club: speaking on Oct 20?.

## The paste queue: `2026-10-12-shu-outlook-paste.json`

- Group A, failed send, real address: **26**. Body is the copy as last sent.
- Group B, unsent Gmail draft, real address: **45**.
- Group C, guessed (`email_pattern`) address: **29** of 107 in the pool. Ordered by the firm's format verdict in `learning/pattern-confidence.json` (confirmed first, mixed last), then by delivered sends to that domain in the scan.
- Dropped as known-dead: micheal.brown@jpmorgan.com.

Lanes in the 100: s-and-t 61, e-club 38, faculty 1.

| # | Group | To | Lane | Subject |
|---|---|---|---|---|
| 1 | A | alejandro.cuadrado@bbva.com | s-and-t | What sovereign ratings taught a currency strategist |
| 2 | A | claramay.bradbury@bbva.com | s-and-t | Corporate Banking to Credit Desk Strategy in two years |
| 3 | A | david.fritz@bbva.com | s-and-t | IMF, World Bank, Exante, then a BBVA FX seat |
| 4 | A | volodymyr.kmetyk@bbva.com | s-and-t | Seton Hall sophomore - Equity Derivatives intern to Equity & ESG Strategy |
| 5 | A | ashley.teti@psc.com | s-and-t | Liquidnet training program to head of electronic sales |
| 6 | A | bvazquez@williamblair.com | s-and-t | Investor relations to the sell-side |
| 7 | A | lbarker@silvercrestgroup.com | s-and-t | Global Equity Analyst at Silvercrest: coverage split |
| 8 | A | phil.mackintosh@nasdaq.com | s-and-t | From KPMG chartered accountant to Nasdaq |
| 9 | A | toby.shea@moodys.com | s-and-t | Chemical engineering, Fletcher, then utilities credit |
| 10 | A | a@anildash.com | e-club | Seton Hall Oct 20: little indie AIs and student founders |
| 11 | A | alec@bushwickdaily.com | e-club | Seton Hall Oct 20: running a Brooklyn newsroom on agents |
| 12 | A | angela@aifurnace.co | e-club | Seton Hall Oct 20: what the AI Furnace sees in NYC founders |
| 13 | A | ankur@ankurapatel.io | e-club | Seton Hall Oct 20: evals as the moat, from Multimodal |
| 14 | A | awl2108@columbia.edu | e-club | Oct 20 at Seton Hall: which AI founders actually win |
| 15 | A | ben@espresso.ai | e-club | Seton Hall, Oct 20: from neural optimizers to a Snowflake bill |
| 16 | A | charlie@brooklynbridge.vc | e-club | Seton Hall E-Club, Oct 20: AI that makes you more human |
| 17 | A | ckuenne62@princeton.edu | e-club | Founder personality in an AI-built startup, Oct 20, Seton Hall |
| 18 | A | dave@tanookilabs.com | e-club | Seton Hall Oct 20: what first-time founders get wrong with AI |
| 19 | A | ethan@mixpeek.com | e-club | Seton Hall, Oct 20: semantic crons without the idle LLM bill |
| 20 | A | girotra@cornell.edu | e-club | Seton Hall, Oct 20: AI as an engine, not a decoration |
| 21 | A | karthikn@cs.princeton.edu | e-club | Oct 20 at Seton Hall: how agents actually ship, from τ-bench |
| 22 | A | ksubbala@stevens.edu | e-club | Oct 20 at Seton Hall: building startups on AI that still fails |
| 23 | A | liat@princeton.edu | e-club | NJ AI Hub at Seton Hall: AI startup night, Oct 20 |
| 24 | A | nickgu@pioneeringminds.ai | e-club | Seton Hall Oct 20: the AI-native GTM stack for students |
| 25 | A | proby@work-bench.com | e-club | Not All Software Is Created Equal, at Seton Hall on Oct 20 |
| 26 | A | tianyi.peng@columbia.edu | e-club | Oct 20, Seton Hall: from Cimulate to student founders |
| 27 | B | areyes@amerivetsecurities.com | s-and-t | Free diving next to a Treasury algo desk |
| 28 | B | cgerne@hudsonedgeip.com | s-and-t | Short Duration at Hudson Edge: one credit question |
| 29 | B | channon@roberts-ryan.com | s-and-t | A history degree in distressed |
| 30 | B | dpeterson@tcb.org | s-and-t | Your Econ 101 professor, and mine |
| 31 | B | dsantangelo@titanpartnersgrp.com | s-and-t | Morgan Stanley, Cantor, Titan: a trader's view |
| 32 | B | dveru@palcap.com | s-and-t | You already do this for Ivey students |
| 33 | B | edward.j.zychowicz@hofstra.edu | s-and-t | Hofstra SMIF to Hall Street Fund - one process question |
| 34 | B | gideon.pell@baruch.cuny.edu | s-and-t | Maths degree to chief risk officer |
| 35 | B | grussell@roberts-ryan.com | s-and-t | Sociology into equity research |
| 36 | B | hitesh@bestexresearch.com | s-and-t | Computer science first, finance second |
| 37 | B | ifloresc@stevens.edu | s-and-t | Same toolkit, ocean to order book |
| 38 | B | ingrid.tierens@gs.com | s-and-t | Not being a bystander |
| 39 | B | jessica@datatrekresearch.com | s-and-t | Risk management at 13,000 feet |
| 40 | B | jgomes@noblecapitalmarkets.com | s-and-t | Agricultural economics to a 16-name generalist book |
| 41 | B | jodie@infistrategies.com | s-and-t | You built the NJ room - I am in it |
| 42 | B | jsaluzzi@themistrading.com | s-and-t | Broken Markets, thirteen years on |
| 43 | B | ken.freeman@rutgers.edu | s-and-t | The philosophy minor under the 4.0 |
| 44 | B | kimu@stany.org | s-and-t | Human UPtions lists Seton Hall - so here I am |
| 45 | B | laurie.mcmullen@clking.com | s-and-t | Siena, First Albany, C.L. King - the whole career in one region |
| 46 | B | mbarnes@tcb.org | s-and-t | The CFA that went to Brookings instead |
| 47 | B | mburgio@gabelli.com | s-and-t | Aerospace and defense, from the outside |
| 48 | B | mburns@hamlincm.com | s-and-t | Municipal credit and the thing that does not show up |
| 49 | B | mreichman@noblecapitalmarkets.com | s-and-t | An international affairs degree under critical minerals |
| 50 | B | alexa@inspiredcapital.com | e-club | Oct 20 at Seton Hall: AI and the next decade of founders |
| 51 | B | alexander@hatchet.run | e-club | Seton Hall Oct 20: Hatchet, Claude Code and Murphy's Law |
| 52 | B | andrew.yc.yeung@gmail.com | e-club | Your 2026 AI stack, live for Seton Hall founders on Oct 20 |
| 53 | B | andrew@l2labs.ai | e-club | Seton Hall, Oct 20: when the expected event never happens |
| 54 | B | bethany@buildfirst.ai | e-club | Seton Hall Oct 20: your zero-employee Claude Code stack |
| 55 | B | cesar.bandera@njit.edu | e-club | Oct 20 at Seton Hall: rechecking GenAI, for student founders |
| 56 | B | contact@just-be.dev | e-club | Seton Hall Oct 20: your Claude Code plugin marketplace |
| 57 | B | daniel@work-bench.com | e-club | AI as an operating layer, for Seton Hall founders on Oct 20 |
| 58 | B | david@boxgroup.com | e-club | Seton Hall E-Club, Oct 20: what AI revenue is really telling you |
| 59 | B | ford@ftrain.com | e-club | Seton Hall Oct 20: Stellate and shipping software with AI |
| 60 | B | george@monk.com | e-club | Seton Hall, Oct 20: agent context vs. agent config |
| 61 | B | isaac@waypoint-learning.org | e-club | Seton Hall, Oct 20: what your MCP hiring challenge teaches |
| 62 | B | jack@guac-ai.com | e-club | Seton Hall, Oct 20: forecasting fresh grocery with AI |
| 63 | B | jason@withclad.com | e-club | Seton Hall, Oct 20: AI for 811 tickets and down days |
| 64 | B | jeffreyemanuel@gmail.com | e-club | Seton Hall Oct 20: moving a company off Slack with agents |
| 65 | B | joe@courted.io | e-club | Seton Hall, Oct 20: a TCNJ engineer on AI for real estate |
| 66 | B | jonathan@inspiredcapital.com | e-club | Specification is the bottleneck: Seton Hall talk on Oct 20 |
| 67 | B | noah@bevyl.ai | e-club | Seton Hall, Oct 20: AI that edits real footage |
| 68 | B | rattray.alex@gmail.com | e-club | Seton Hall Oct 20: the Stainless story, from SDKs to agents |
| 69 | B | shillakimparker@princeton.edu | e-club | Founding Thrilling, then Amex Digital Labs: Oct 20 at Seton Hall |
| 70 | B | tarek@rivergtm.com | e-club | Seton Hall, Oct 20: an agent that runs the demo itself |
| 71 | B | susan.scherreik-hynes@shu.edu | faculty | Entrepreneurship Club x Stillman Center: AI startup night, Oct 20 |
| 72 | C | molly.kramer@santander.us | s-and-t | Credit Suisse to Santander, three weeks apart |
| 73 | C | richard.zobkiw@santander.us | s-and-t | Santander since 2012, through the SanCap merger |
| 74 | C | robert.torres@santander.us | s-and-t | The Strategy Inc ATM, between issuance notices |
| 75 | C | sneha.parthasarathy@ny.frb.org | s-and-t | Dollar reserves fell to 56%, so who moved? |
| 76 | C | alison.kruse@bofa.com | s-and-t | HSBC capital markets to BofA: a Stillman '29 question |
| 77 | C | beck.pierce@ny.frb.org | s-and-t | The K-shaped pump paper: a Math Finance question |
| 78 | C | christopher.bracco@santander.us | s-and-t | Santander FX sales, and the sophomore class |
| 79 | C | david.bradley@santander.us | s-and-t | Twelve years at Jefferies, then Santander |
| 80 | C | gareth.davies@santander.us | s-and-t | HSBC Securities to Santander in April 2024 |
| 81 | C | ibrahima.diagne@ny.frb.org | s-and-t | The March DSGE forecast: one research analyst question |
| 82 | C | jeff.garofano@ny.frb.org | s-and-t | Positive funding and the October 2025 unwind |
| 83 | C | julia.grugan@santander.us | s-and-t | J.P. Morgan to Santander in your first year |
| 84 | C | julian.gonzalez-murphy@ny.frb.org | s-and-t | Core vs Periphery EMs from a country risk seat |
| 85 | C | mchizmar@palcap.com | s-and-t | CooperNeff convert arb to the Palisade book |
| 86 | C | ryan.mcneilly@santander.us | s-and-t | Truist then, Santander sub-IG coverage now |
| 87 | C | william.aarons@ny.frb.org | s-and-t | Tariff pass-through in NJ small businesses |
| 88 | C | dirk.willer@citi.com | s-and-t | Quant Macro versus theme calls: a Seton Hall question |
| 89 | C | michael.porcaro@lazard.com | s-and-t | Three seats inside Lazard, ending in convertibles |
| 90 | C | opayne@blaylockvan.com | s-and-t | Why an issuer hires a boutique syndicate |
| 91 | C | r-foltynowicz@waterislandcapital.com | s-and-t | Antitrust risk inside a Water Island deal spread |
| 92 | C | rachel@provablemarkets.com | s-and-t | Rutgers to Barclays to stock loan: one question |
| 93 | C | reha.tutuncu@point72.com | s-and-t | Which chapter of the optimization book broke first? |
| 94 | C | rory.cummings@pgim.com | s-and-t | Client relations to PGIM multi-asset PM |
| 95 | C | sbrown@miaxglobal.com | s-and-t | Susquehanna, PHLX, Nasdaq, PEAK6, then MIAX |
| 96 | C | stephen.liberatore@nuveen.com | s-and-t | FIASI's nuclear panel: tenor versus sponsor |
| 97 | C | tokat-acikel.yesim@principal.com | s-and-t | SQA treasurer, and the PM seat at Principal |
| 98 | C | wcollopy@royceinvest.com | s-and-t | Allianz distribution into Royce research |
| 99 | C | abe.ejilemele@twosigma.com | s-and-t | Phenomenon or paper, year one at Two Sigma |
| 100 | C | adukoff@thirdave.com | s-and-t | Six years at DB, then deep value at Third Avenue |
