"""Every outward draft in the Keel marketing kit, in one place.

build.py writes each draft to content/drafts/<id>.txt or outreach/<id>.txt, scores it with
bin/slop/score.py, and renders content/calendar.md, outreach/README.md and index.html from it.

Rules these follow (STRATEGY.md section 2.6, BRAND.md sections 1 and 3):
- Product claims come only from BRAND.md's "What the brand claims" table. Row 3 (the fill-in gate)
  stays out until the hand-off path has its own test (STRATEGY section 2.4).
- Public copy says "an inbox tool for founders with no assistant", never "chief of staff" (STRATEGY section 9.1).
- Kenneth's voice: direct, plain, short, numbers over adjectives, no hook opener, no hype words.
- [name] and [[fill: ...]] are blanks Kenneth fills by hand. Nothing here is sent by anything but Kenneth.
- Drafts D1 to D12 come from STRATEGY.md's appendix, unchanged, so the plan and the kit say the same thing.
"""

# ---------------------------------------------------------------------------------------------
# 14-day calendar, 2026-11-07 to 2026-11-20 (STRATEGY section 6). Days without a post say why.
# ---------------------------------------------------------------------------------------------

CALENDAR = [
    {"date": "2026-11-07", "day": "Sat", "posts": [],
     "none": "Pool day. Write and commit the frozen pool of about 100 candidates before any message goes out (STRATEGY section 4). Count first-degree founders and solo execs (N1) and message them (outreach/first-degree.txt). Send intro asks to people Kenneth already knows (outreach/intro-ask.txt). Start the connection requests: blank, except 3 notes (outreach/connect-note.txt) on the three best-fit pool rows. Decide whether X-01a and X-01b go up before call 1 or after call 10 (REVIEW M11). Read every draft in this kit aloud."},

    {"date": "2026-11-08", "day": "Sun", "posts": [
        {"id": "X-01a", "channel": "X (profile bio)", "goal": "Anyone who gets a LinkedIn message and looks Kenneth up sees the work before replying.",
         "gate": "Kenneth decides on 11-07 whether this goes up before call 1 or after call 10 (REVIEW M11). It names the read-only angle, so a founder who reads it first has seen the answer to Q5. Either way, every call asks after Q6: saw a Keel post before the call (y/n/unknown).",
         "limit": 160,
         "text": "Building Keel, an inbox tool for founders with no assistant. It reads and drafts. It can't send. Seton Hall, math finance. Founder, Auctus Systems & Ops."},
        {"id": "X-01b", "channel": "X (pinned post)", "goal": "Same: a stranger can check what Keel is in ten seconds. Pin it.",
         "gate": "Same decision as X-01a: before call 1 or after call 10, decided on 11-07.",
         "limit": 280,
         "text": "Building Keel, an inbox tool for founders with no assistant.\n\nIt reads Gmail and drafts replies. It can't send. The grant is read-only, so the only one who can press send is you, after you've read the draft.\n\nI'm testing it with 10 founders this month and I'll post the count."},
    ], "none": "Finish every connection request today, so acceptance lag runs early (STRATEGY section 4, rank 1). Message each acceptance with outreach/linkedin-note.txt. No LinkedIn post today."},

    {"date": "2026-11-09", "day": "Mon", "posts": [
        {"id": "LI-01", "channel": "LinkedIn", "goal": "Recruit: founders with no EA reply or DM for a 15-minute prototype call (STRATEGY D5).",
         "gate": "Runs while calls run, and it names the read-only angle. Before the first call, the TEST.md column 'saw a Keel post before the call (y/n/unknown)' exists, asked after Q6 (REVIEW M11).",
         "text": "I'm building Keel, an inbox tool for founders who don't have an assistant.\n\nIt reads Gmail and Calendar and drafts replies. It can't send. The Google grant is read-only, and Keel refuses any token that carries more than that. You press send in Gmail.\n\nI'm looking for 10 founders with no EA to try the prototype for 15 minutes while I watch. No pitch. If you've ever turned off an AI tool's access to send, I want your reaction most.\n\nReply here if that's you."},
        {"id": "X-02", "channel": "X", "goal": "Same recruit, for anyone who found Kenneth on X.",
         "limit": 280,
         "text": "Looking for 10 founders with no EA to try a prototype for 15 minutes while I watch.\n\nIt reads Gmail and drafts replies. It can't send: the Google grant is read-only. You press send.\n\nNo pitch. Reply if that's you."},
    ], "none": ""},

    {"date": "2026-11-10", "day": "Tue", "posts": [],
     "none": "Checkpoint: count requests sent, acceptances (measures A), messages sent, replies and bookings, from the opener log. Under 5 replies or under 2 booked: later messages go out as version B (outreach/linkedin-note-b.txt) and the version is logged. Calls 1 and 2. No post: the checkpoint matters more."},

    {"date": "2026-11-11", "day": "Wed", "posts": [
        {"id": "X-03", "channel": "X", "goal": "Teach the check that proves the claim, before anyone has to trust Keel. Useful to a reader who never uses Keel.",
         "limit": 280,
         "text": "If an AI tool is connected to your Gmail, Google shows you exactly what it's allowed to do: go to myaccount.google.com/linkedapps, pick the app, then \"See details\".\n\nYou can remove it there.\n\nWorth a look before you trust any inbox tool, mine included.",
         "sources": ["Google Account Help, \"Manage connections between your Google Account and third parties\", https://support.google.com/accounts/answer/13533235, undated page, read 2026-11-06 (STRATEGY section 2.5). SINGLE (primary)."]},
    ], "none": "Message every new acceptance. The one follow-up to anyone messaged three or more days ago with no reply. Calls 3 and 4."},

    {"date": "2026-11-12", "day": "Thu", "posts": [
        {"id": "LI-02", "channel": "LinkedIn", "goal": "The belief, with its cost stated (STRATEGY D7). No dated promise in it.",
         "gate": "Runs while calls run, and it names the read-only angle. The TEST.md 'saw a Keel post before the call' column is asked after Q6 in every call (REVIEW M11).",
         "text": "Several inbox agents that shipped this year can send as you, with an approval step in front of it.\n\nKeel doesn't ask for that permission. Its Google grant is read-only, so nothing needs approving: it drafts, and you press send in Gmail yourself.\n\nThat has a cost. No draft appears in Gmail on its own, and a long one becomes a Copy button. My bet is that a founder whose inbox holds a raise or a board thread will take that trade, and I'm testing it with 10 founders this month. I'll post the count either way.",
         "sources": [
             "Claude Duet: \"shows you exactly what it's about to do and waits for your approval\", https://claude.com/resources/articles/claude-duet, 2026-10-21, read 2026-11-06.",
             "Gemini Spark asks before \"sending emails\", https://blog.google/innovation-and-ai/products/gemini-app/next-evolution-gemini-app/, 2026-05-19, read 2026-11-06.",
             "\"A long one becomes a Copy button\": the ~1,800-character fallback in ANGLE-2026-11-06.md section 0 (measured in v1), stated as a cost.",
         ]},
        {"id": "X-04", "channel": "X", "goal": "Same belief, short.",
         "gate": "Same as LI-02: the 'saw a Keel post' column is asked in every call.",
         "limit": 280,
         "text": "Several inbox agents that shipped this year can send as you, behind an approval step. Keel doesn't ask for that.\n\nIt drafts. You press send in Gmail.\n\nThe cost: nothing shows up in Gmail on its own. I'm testing whether founders with a board thread in their inbox take that trade.",
         "sources": ["Same two sources as LI-02."]},
    ], "none": "Message every new acceptance. Set up the free Buttondown list with only the people who replied \"in\" (a postal address goes in the footer before build log #1, REVIEW section 6 item 6)."},

    {"date": "2026-11-13", "day": "Fri", "posts": [
        {"id": "LI-03", "channel": "LinkedIn + email to the list", "goal": "Build log #1. Same format every Friday. The counts, including the bad ones (STRATEGY D6).",
         "text": "Keel build log, week of Nov 9.\n\nFounder calls: [[fill: number]] of 10 done, and [[fill: number]] asked to keep using it. The bar is 3.\n\nScope test: [[fill: pass count from the latest run]]. If Google hands Keel a token with any permission beyond read-only mail and calendar, Keel revokes it and refuses it.\n\nRecipient test: [[fill: pass count from the latest run]]. The to-address comes from the thread's own headers.\n\nLive for testers: not yet. The hosted build is waiting on a security re-review and its live checks, and I won't connect anyone's inbox before both pass.\n\nSent by Keel: 0. It can't send.",
         "notes": "Pass counts come from the latest run of tests/crypto-oauth.test.ts and tests/handoff.test.ts in v1/BUILDLOG.md, never a remembered number. If fewer than 4 calls are booked by 11-13, that number goes in this log as the finding (STRATEGY section 6). Re-read v1/DEPLOY-READY.md before posting: if the blockers changed, the 'Live for testers' line changes with them."},
        {"id": "X-05", "channel": "X", "goal": "Build log #1, short. Pair it with social/weekly-receipt-1080x1350.svg.",
         "limit": 280,
         "text": "Keel build log, week of Nov 9.\n\nFounder calls: [[fill: n]] of 10, and [[fill: n]] asked to keep using it. The bar is 3.\nScope test: [[fill: n]] passed. Recipient test: [[fill: n]] passed.\nLive for testers: not yet.\n\nSent by Keel: 0."},
    ], "none": "Ship 'n Run, Hoboken: the in-person line (D10). Follow-up to batch-2 non-repliers."},

    {"date": "2026-11-14", "day": "Sat", "posts": [],
     "none": "Auctus call day. Log hygiene only: every call row filled, intros in their own column."},

    {"date": "2026-11-15", "day": "Sun", "posts": [],
     "none": "Calls 7 and 8, if booked. Book from intros and event contacts first, then pool rows 101+ (dated, never re-ordered). The target is 10 calls done by 11-24 (STRATEGY section 6). Don't post a count while calls are still running."},

    {"date": "2026-11-16", "day": "Mon", "posts": [
        {"id": "LI-04", "channel": "LinkedIn", "goal": "Mid-test note. Keeps the post-per-week rhythm and shows the test is real.",
         "gate": "Post only if 5 or more calls are done. Otherwise skip this day. The read-only (Q5) tally stays out of every post until the 10th call is logged, so the last founders can't read the expected answer first (REVIEW M11). No quote from any call without that founder's written yes.",
         "text": "Keel update, partway through the founder test.\n\n[[fill: number]] of 10 prototype calls done. Each founder drives it on their own screen while I watch, and I don't explain anything they miss.\n\nI'm not posting what they said until all 10 are done, so the last few founders don't walk in knowing the answers.\n\nFinal count by Nov 28, whatever it is."},
    ], "none": "Calls 9 and 10, if booked. Follow-ups to anyone messaged three or more days ago with no reply."},

    {"date": "2026-11-17", "day": "Tue", "posts": [],
     "none": "Ignite opens (11-17 to 11-20). If Microsoft, Duet or Gemini ships a read-only or draft-only mode, re-check every draft that leads with the grant before it goes out (STRATEGY section 8)."},

    {"date": "2026-11-18", "day": "Wed", "posts": [
        {"id": "X-06", "channel": "X", "goal": "Put the one link (the principles page) in front of people who never got a DM.",
         "limit": 280,
         "text": "The one page I link in every message about Keel: what it will not do.\n\nIt can't send, forward, label or delete. It never picks who a reply goes to. Mail bodies are gone within 24 hours.\n\n[[fill: principles page link]]"},
    ], "none": "Buffer calls. ANVIL tallies the asks from the exact words in the log."},

    {"date": "2026-11-19", "day": "Thu", "posts": [],
     "none": "Answer list replies by hand. Fill build log #2's numbers from the latest test run."},

    {"date": "2026-11-20", "day": "Fri", "posts": [
        {"id": "LI-05", "channel": "LinkedIn + email to the list", "goal": "Build log #2. Same numbers, same order as #1.",
         "text": "Keel build log, week of Nov 16.\n\nFounder calls: [[fill: number]] of 10 done, and [[fill: number]] asked to keep using it. The bar is 3.\n\nScope test: [[fill: pass count from the latest run]]. If Google hands Keel a token with any permission beyond read-only mail and calendar, Keel revokes it and refuses it.\n\nRecipient test: [[fill: pass count from the latest run]]. The to-address comes from the thread's own headers.\n\nLive for testers: not yet. The hosted build is waiting on a security re-review and its live checks, and I won't connect anyone's inbox before both pass.\n\nSent by Keel: 0. It can't send.",
         "notes": "If the hosted build passed both by 11-20, replace the 'Live for testers' line with the real count of named testers connected. Re-read v1/DEPLOY-READY.md first."},
        {"id": "X-07", "channel": "X", "goal": "Build log #2, short.",
         "limit": 280,
         "text": "Keel build log, week of Nov 16.\n\nFounder calls: [[fill: n]] of 10, and [[fill: n]] asked to keep using it. The bar is 3.\nScope test: [[fill: n]] passed. Recipient test: [[fill: n]] passed.\nLive for testers: [[fill: yes, or not yet]].\n\nSent by Keel: 0."},
    ], "none": "NYC Coffee Club (Early-Stage B2B Founders & Funders), 10:00, free; confirm on the organizer's Luma page. For the list and the test's later rows. Next room: the AI Founders & Investors Meetup, Tue 11-24, 18:00 (STRATEGY section 6)."},
]

# ---------------------------------------------------------------------------------------------
# Launch-site drafts. NOT BEFORE THE BETA IS LIVE. STRATEGY section 3 puts launch sites on the
# "not used" list while the real-inbox beta is capped at 100 named Testing users, so these wait
# for Google verification + CASA as well, unless Kenneth decides otherwise.
# ---------------------------------------------------------------------------------------------

LAUNCH = [
    {"id": "SHOW-HN", "channel": "Hacker News (Show HN)", "hold": "Not before the beta is live. Strategy: not before Google verification + CASA lifts the 100-tester cap.",
     "title": "Show HN: Keel, drafts Gmail replies from a read-only grant and can't send",
     "title_limit": 80,
     "text": "Keel reads Gmail and Google Calendar, drafts the replies and shows the loops you left open. It can't send. You press send, in Gmail.\n\nThe Google grant is openid, email, gmail.readonly and calendar.readonly. If a token comes back with any other scope, Keel revokes it and refuses it, so it can't send, forward, label or delete. The address for a reply comes from the thread's own headers, and Keel never picks who a reply goes to.\n\nIt keeps one page of what it learned about you, each fact with its source, and you can delete any line. Mail bodies are gone within 24 hours.\n\nRead-only has costs. Nothing shows up in your Gmail drafts on its own, a long draft becomes a Copy button, and it works with Gmail and Google Calendar only.\n\n[[fill: access status: how many named testers Google allows, and whether connections still end after 7 days]]\n\nI'm a college freshman building this alongside an AI ops consultancy. I'd like to hear where you think the read-only line is wrong, and what you check before you connect any tool to your inbox.",
     "sources": ["Grant, refusal, recipient and retention: BRAND.md claims table rows 1, 2, 4, 5.",
                 "Costs: ANGLE-2026-11-06.md sections 0 and 2.",
                 "HN asks that Show HN be something people can try: https://news.ycombinator.com/showhn.html (undated page). UNSOURCED for this run: not fetched today, so re-read the rules before posting."]},
    {"id": "PRODUCT-HUNT", "channel": "Product Hunt", "hold": "Not before the beta is live. Strategy: not before Google verification + CASA lifts the 100-tester cap.",
     "tagline": "Reads and drafts your email. Cannot send.",
     "tagline_limit": 60,
     "description": "An inbox tool for founders with no assistant. Keel reads Gmail and Calendar, drafts the replies and shows the loops you left open. Its Google grant is read-only, so it can't send, forward, label or delete. You press send, in Gmail.",
     "description_limit": 260,
     "text": "I built Keel for founders who read everything that goes out under their name.\n\nIt holds a read-only Google grant. Mail and calendar, nothing else. A token with any other permission is revoked and refused. Replies are addressed from the thread's own headers, and mail bodies are gone within 24 hours. You can check the access Keel holds on your own Google Account page, and remove it there whenever you want.\n\nThe trade is real. Nothing shows up in your drafts folder on its own, so if you want replies gone without reading them, Keel is the wrong tool.\n\nI read every comment and answer them myself.",
     "sources": ["Tagline and description character limits (60 and 260) are UNSOURCED for this run: check the submission form before using."]},
]

# ---------------------------------------------------------------------------------------------
# Founder-test outreach (STRATEGY sections 4 and 6). Each ask under 80 words, plain, no named
# recipient, no mutual. Kenneth sends every one by hand.
# ---------------------------------------------------------------------------------------------

OUTREACH = [
    {"id": "first-degree", "name": "Ask, LinkedIn message to a first-degree founder (warm rung, first)", "limit_words": 80,
     "use": "Rung 1 of the funnel (STRATEGY section 4). Founders and solo execs already connected to Kenneth, no acceptance step, so the 42% prior applies most directly. TEST.md's own ask (D1), unchanged; log it as ask version A, source 'first-degree'. Friends of the project are still out (section 4 rule).",
     "text": "Hey [name], I'm building a tool for founders without an assistant and I'd value 15 minutes of your honest reaction to a prototype.\n\nNo pitch, I just want to watch you use it. Any time this week or next work?"},
    {"id": "intro-ask", "name": "Intro ask, to someone Kenneth already knows (warm rung, second)", "limit_words": 80,
     "use": "Rung 2 (STRATEGY section 4). To people Kenneth knows who are not subjects themselves: Seton Hall faculty and mentors, E-Club, prior S&T contacts. Never Auctus clients or prospects. The founder they introduce counts if they pass the screen; log the source as 'intro via [[fill: who]]'.",
     "text": "Hi [name], a quick ask. I'm looking for founders who handle their own email, with no EA, to try a prototype for 15 minutes while I watch. No pitch.\n\nWho is one founder like that you'd introduce me to? If no one comes to mind, no reply needed."},
    {"id": "connect-note", "name": "Connection-request note (3 a month, best-fit pool rows only)", "limit_words": 80, "limit_chars": 200,
     "use": "LinkedIn allows a note on 3 connection requests a month on a free account, 200 characters each (https://www.linkedin.com/help/linkedin/answer/46662, 'Last updated: 6 months ago', read 2026-11-07, SINGLE). Every other request goes blank, and the ask follows acceptance (linkedin-note). Keep the fill under 50 characters and re-count before sending.",
     "text": "Hi [name], I'm building a tool for founders with no assistant. [[fill: why you, one line]] Could I get 15 minutes of your honest reaction to a prototype? No pitch."},
    {"id": "linkedin-note", "name": "Ask, LinkedIn message after a connection is accepted", "limit_words": 80,
     "use": "Rung 3, strangers (STRATEGY section 4): a blank connection request first, then this message once it's accepted. Never paste it into a connection note: it's over 200 characters. This is TEST.md's own ask (D1) with a thank-you line; log it as ask version A.",
     "text": "Thanks for connecting, [name].\n\nI'm building a tool for founders without an assistant and I'd value 15 minutes of your honest reaction to a prototype.\n\nNo pitch, I just want to watch you use it. Any time this week or next work?"},
    {"id": "linkedin-note-b", "name": "Ask, LinkedIn message after acceptance, version B (names the segment)", "limit_words": 80,
     "use": "A message after acceptance, never a connection note: it runs about 250 characters, over LinkedIn's 200 (REVIEW M1). Only if the 11-10 checkpoint misses (under 5 replies or under 2 booked). Log it as ask version B. It names the read-only angle before the call, which tilts who answers (STRATEGY section 8).",
     "text": "Hey [name], I'm building an inbox tool for founders who would never let an AI send email as them. It reads and drafts, and you press send in Gmail.\n\nI'd value 15 minutes of your honest reaction to the prototype. No pitch. Any time this week or next?"},
    {"id": "email", "name": "Ask, short email", "limit_words": 80,
     "use": "Only to an address someone gave you or an intro. Cold email measured 0 calls from 66 in Kenneth's own record, so this is not a cold channel. Subject: 15 minutes on a prototype?",
     "text": "Hi [name],\n\nI'm Kenneth, a Seton Hall freshman building Keel, an inbox tool for founders with no assistant. It reads Gmail and drafts replies. It can't send: you press send yourself.\n\nI'd value 15 minutes of your honest reaction to the prototype. You drive it on your own screen, I watch, and I won't pitch you.\n\nAny time this week or next?\n\nKenneth"},
    {"id": "community-post", "name": "Ask, community post", "limit_words": 80,
     "use": "For a founder group Kenneth is already a member of. Read the group's rules on self-promotion first. Never post the prototype link in public; send it per call.",
     "text": "I'm building Keel, an inbox tool for founders who don't have an EA. It reads Gmail and Calendar and drafts replies, but it can't send: you press send in Gmail.\n\nI'm looking for founders to try the prototype for 15 minutes while I watch. No pitch. No signup.\n\nIf you handle your own email, reply here or message me."},
    {"id": "reply-to-yes", "name": "Reply to a yes (the no-EA screen)", "limit_words": 80,
     "use": "Same day as the yes (STRATEGY D2). The screen question comes before the times.",
     "text": "Thanks. One question before I send times: does anyone, like an EA or a VA, handle your email today?\n\nIf not, here are three slots, all ET: [[fill: three times]]. You open a link on your phone or laptop and share your screen. It takes 15 minutes, and I won't pitch you."},
    {"id": "follow-up", "name": "Follow-up (once, three days after the ask; never a second)", "limit_words": 80,
     "use": "STRATEGY D3. One follow-up, then stop.",
     "text": "Hi [name], following up once on the 15-minute prototype call I asked about last week, in case it got buried under everything else. No worries if not. I won't send another."},
    {"id": "thank-you", "name": "After the call (same day, after the log row is written)", "limit_words": 80,
     "use": "STRATEGY D4. This is where the owned audience starts: people join by replying \"in\". Nobody is added from a contact list.",
     "text": "Thanks for the 15 minutes today. Two things, both optional.\n\nI post a short build log every Friday with the test numbers, including the bad ones. Reply \"in\" if you want it by email.\n\nAnd if you know a founder with no assistant who would give me a blunt reaction, I'd take the intro."},
    {"id": "in-person", "name": "Said in person (founder rooms)", "limit_words": 80,
     "use": "STRATEGY D10. Ask for a name and email only when someone asks for the prototype.",
     "text": "I'm building an inbox tool for founders who don't have an assistant: it reads Gmail, drafts the replies, and can't send anything. I need 10 founders to try the prototype for 15 minutes. Do you have an EA?"},
]
