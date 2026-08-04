# -*- coding: utf-8 -*-
# One-off generator: writes missing automotive outreach drafts. Hooks copied verbatim from leads.csv.
import csv, io, os

BODY = {}

BODY['automotive-ao-detail'] = ("""**Cold email to sales@aodetail.com**

**Subject:** 18 years of AO Detail — want to tell that story on our podcast?

Nicholas —

Eighteen years is the part people skip over. Anyone can open a detail shop; almost nobody is still correcting paint under the same name in year eighteen, let alone opening a second location in Willow Grove. That arc — certified paint-correction specialist, 2006 to now, two states — is the kind of story I want on the show.

I book guests for the WOW Brand podcast. This is a free guest feature, not a pitch: 30 relaxed minutes on how you built AO Detail, what changed in correction work over two decades, and how you decided Willow Grove was the right second bet. We record it, cut it into short clips, and hand you the full episode plus every clip to post on @aodetailnj and your site. You own the footage outright.

No fee, no product, nothing to buy. The show grows by featuring operators like you.

Worth 10 minutes on a call this week to see if it's a fit?

— [Name], WOW Brand podcast""",
"""**Opener:** "Nicholas? [Name] from the WOW Brand podcast — I emailed the AO Detail address. Quick version: you've been doing certified paint correction under your own name since 2006 and just put a second shop in Willow Grove. Eighteen years and two locations in this trade is rare, and that's exactly the kind of guest we put on the show. Free feature, no pitch."

**The ask:** "I'd like to book you for a taping. Thirty minutes, we run the whole thing, and you walk out with the full episode plus a stack of short clips you own and can post on @aodetailnj. What works better — a weekday morning before the bays fill up, or after close?"

**Objection 1 — "I'm not really a talker / I just detail cars."** "That's the best kind of guest. I'm not asking you to give a speech, I'm asking you about your own shop — how you learned correction, why 2006, what made Willow Grove make sense. You've answered those questions a hundred times at the counter. Same conversation, better microphone."

**Objection 2 — "What's the catch, what are you selling me?"** "Nothing. No fee, no upsell, no product on the back end. We need good operators to interview, you need content — you keep every clip and can run it as ads if you want. That's the whole trade."

**Close:** "Let's put it on the calendar. I've got Tuesday morning or Thursday afternoon open — pick one and I'll send the confirmation with the address, timing, and what to expect. You just show up and talk about AO Detail." """)

BODY['automotive-armstrong-car-wash'] = ("""**Phone-first opener note** — no email or Instagram on file for Armstrong; the phone is the only verified channel. Lead with the call, then send details to whatever address Al gives you.

**30-second opener when he picks up:**

"Is this Al? [Name] from the WOW Brand podcast. I'm calling because of what you and your brothers built — Staten Island's first fully brushless wash, late '80s, and then in 2015 you gutted the whole facility and re-equipped it instead of selling out to the express-wash guys. Three decades, three brothers, still independent. That's the story I want on the show, and it's a free guest feature — you're not buying anything."

**If he asks what it is before you get to the ask:** "Thirty-minute recorded conversation about how Armstrong got built. We produce it, you keep the episode and every short clip we cut from it. No fee."

**Then run the booking script below.**""",
"""**Opener:** "Al — [Name], WOW Brand podcast. You and Vin and Tom bet in the late '80s that Staten Island would pay for a wash that wouldn't scratch their paint, and you were right. Then at the 25-year mark you tore the place down to the studs and re-equipped it rather than sell into the express-wash wave. Three decades of sibling operators, still independent — that's a story most people in this business never get asked about."

**The ask:** "I'd like to book you for a taping. Thirty minutes, relaxed, we handle everything. You leave with the full episode and short clips you own — good for the wash's own channels or just to have. What's better for you, a slow weekday morning or after the afternoon rush?"

**Objection 1 — "My brothers and I don't do publicity."** "Understood, and I'm not asking you to sell anything on air. It's the origin story — first brushless wash on the island, the 2015 rebuild, what it took to stay independent while everyone around you sold. If it comes to it, bring Vin or Tom on with you. Two operators arguing about how it actually happened makes a better episode anyway."

**Objection 2 — "What does this cost me?"** "Nothing. There's no fee and nothing to buy. We feature operators, you get the exposure and the clips. If someone ever tries to sell you something on the back of this, hang up on them — that's not what this is."

**Close:** "Let me get you on the calendar. Tuesday morning or Thursday afternoon — which one? I'll confirm to whatever email you want it at, and all you do is show up and talk about the wash." """)

BODY['automotive-auto-pro-collision'] = ("""**Instagram DM to @autoprocollision_nj**

Sebastian — your father opened one shop on Staten Island in 1994, and in about a decade you and your brothers took it to six locations and 85 people across Edison, Freehold, Piscataway, Morganville and Iselin. Autobody News wrote it up last year. Second-generation operators who actually scaled the thing instead of just holding it are rare, and that's why I'm reaching out.

I book guests for the WOW Brand podcast. Free feature, no pitch — 30 minutes on how the family grew one shop into six. You keep the episode and every clip we cut.

Got 10 minutes for a quick call this week?""",
"""**Opener:** "Sebastian? [Name] from the WOW Brand podcast — I DM'd the Auto Pro account. Here's why I called: your dad opened one shop in '94 and you and your brothers turned it into six locations and 85 employees. Most family collision shops stay at one their whole life. That's the episode I want."

**The ask:** "I'd like to book you for a taping — 30 minutes, we run the whole thing, and you keep the full episode plus short clips for @autoprocollision_nj. Would a weekday morning or a late afternoon fit better around the shops?"

**Objection 1 — "My brothers run parts of it too, I don't want to speak for everyone."** "Then bring one of them. Honestly, two of you on the same episode is better — you'll disagree about how a decision actually went down, and that's the part listeners remember. Or we keep it to your side of the story and say so up front."

**Objection 2 — "We're not looking for more work right now, we're at capacity."** "This isn't a lead-gen play. It's a founder story, and the clips are as useful for recruiting techs as they are for customers — at 85 employees, hiring is probably the harder problem anyway. You own the footage; use it however's useful."

**Close:** "Let's book it. I've got Tuesday morning or Thursday afternoon — pick one, I'll send the confirmation with everything you need, and you just show up and talk about how the family built it." """)

BODY['automotive-autotech-collision-service'] = ("""**Instagram DM to @autotechcollisionservice**

Dean — a 5.0 across 360-plus Google reviews is not an accident. Neither is OEM certification from 13-plus manufacturers. You've been doing this since 1990 and somehow have a cleaner record than shops a fifth your size, which is the opposite of how this usually goes.

I book guests for the WOW Brand podcast. I'd like to have you on — free feature, no pitch. Thirty minutes on how you hold that standard at volume, and what OEM certification actually demands of a shop. You keep the episode and every clip we cut for @autotechcollisionservice.

Got 10 minutes for a call this week to see if it's a fit?""",
"""**Opener:** "Dean? [Name] from the WOW Brand podcast — I sent a DM to the Autotech account. Calling because of the number: 5.0 across 360-plus reviews since 1990, and OEM-certified by 13-plus manufacturers. Everybody claims quality; almost nobody has a record that survives that many customers. I want that conversation on the show."

**The ask:** "Book me 30 minutes for a taping. We produce it, you keep the full episode and the short clips — yours to post or run as ads. Morning before the shop gets loud, or after close?"

**Objection 1 — "I'd rather my work speak for itself."** "It already does, and that's exactly why the episode works. I'm not asking you to brag — I'm asking what you do differently that a 360-review 5.0 comes out the other end. The process is the story. Most shop owners can't answer that question honestly; you can."

**Objection 2 — "Is this going to turn into a sales call?"** "No. There's no fee and nothing to buy, now or later. We need good operators to interview and you get the reach plus footage you own. If it ever turns into a pitch, that's my failure and you can walk."

**Close:** "Let's lock a slot. Tuesday morning or Thursday afternoon — which is easier? I'll send the confirmation with the address and timing, and all you do is show up and talk about the shop." """)

BODY['automotive-bergen-autowerks'] = ("""**Instagram DM to @bergenautowerks**

Anthony — twenty-plus years as a European specialist and then demand pushed you to open Oakland Autoworks for everything that isn't European. Most shop owners hit that wall and just turn work away. You built a second shop for it.

I book guests for the WOW Brand podcast. I'd love to have you on — free feature, no pitch, just 30 minutes on how the two-shop expansion happened and what running a specialist bench actually takes. You keep the full episode and every clip we cut for @bergenautowerks.

Got 10 minutes for a quick call this week?""",
"""**Opener:** "Anthony? [Name] from the WOW Brand podcast — I DM'd Bergen AutoWerks. Reason for the call: you spent 20-plus years building a European specialty bench, and when the overflow got big enough you opened a second shop, Oakland Autoworks, instead of turning the work away. That decision is the episode."

**The ask:** "I want to book you for a 30-minute taping. We produce and edit, you keep the episode plus short clips for the AutoWerks account. What's easier — a weekday morning, or late in the day once the lifts are clear?"

**Objection 1 — "I'm running two shops, I don't have a spare half hour."** "That's exactly the constraint I'd want to talk about on air. And it's 30 minutes once — I do the prep, the recording, and all the editing. The clips come back to you as content you'd otherwise have to pay somebody to make."

**Objection 2 — "What's in it for you? What are you selling?"** "Nothing's for sale. The show needs operators worth listening to; you get the exposure and footage you own outright. That's the entire deal — no fee, no product."

**Close:** "Let's get it on the calendar. Tuesday morning or Thursday afternoon — pick one and I'll send the confirmation with everything you need. You just show up and talk about the shops." """)

BODY['automotive-li-wrap-pros-and-mechanic'] = ("""**Cold email to sales@liwrappros.com**

**Subject:** Sweeping floors to two shops — want to tell that on our podcast?

Elmer —

You came here 22 years ago and started by sweeping shop floors. Fifteen years learning collision, wraps, PPF, tint and coating before your wife pushed you to go out on your own. Now LI Wrap Pros in Mineola, and as of July you own Eastern Tire in Cutchogue with roughly $350K already into the renovation and more planned. That's a from-nothing arc with a deal closed six weeks ago attached to it — most people we talk to don't have half of that.

I book guests for the WOW Brand podcast, and I want you on it. This is a free guest feature, not a sales call: 30 relaxed minutes on how you got from a broom to two locations, and what you're building at Eastern Tire. We record and edit it, then hand you the full episode plus every short clip to post on @liwrappros. You own all of it.

No fee, no product, nothing to buy — the show grows by featuring operators like you.

Have 10 minutes for a call this week?

— [Name], WOW Brand podcast""",
"""**Opener:** "Elmer? [Name] from the WOW Brand podcast — I emailed the LI Wrap Pros address. I'll be direct about why I'm calling: you started sweeping floors 22 years ago, spent 15 years learning the trade, your wife pushed you to open your own place, and last month you bought Eastern Tire and put $350K into it. That's the whole American version of this business in one story, and I want it on the show."

**The ask:** "I'd like to book you for a 30-minute taping. We produce it, you keep the episode and short clips for @liwrappros and for Eastern Tire. Would a weekday morning work, or is it easier after you close?"

**Objection 1 — "English isn't my first language, I don't want to sound bad."** "Nobody on this show sounds polished, and I don't want them to. It's a conversation, not a speech — and we edit. What people actually connect with is the arc, not the grammar. Yours is stronger than most of the guests I book."

**Objection 2 — "I'm mid-renovation in Cutchogue, this is the worst possible timing."** "That's the argument for doing it now. You're in the middle of the hardest part, and that's the honest version of the story — a year from now it'll be a clean summary nobody believes. It's one 30-minute block and I work around your schedule."

**Close:** "Let's book it. Tuesday morning or Thursday evening — your call. I'll send a confirmation with the address, the timing, and what to expect, and you just show up and talk about how you built it." """)

BODY['automotive-m-spec-performance'] = ("""**Instagram DM to @mspecperformance**

Adam — a backyard garage in 2005 with your best friend Eddie until the neighbors got sick of BMWs eating every parking spot on the block, then a rented Bayside bay, then Glendale in '07, and now three European shops across Queens and Long Island. Opening Lindenhurst all-makes in 2019 to widen the funnel was a smart call most specialists refuse to make.

I book guests for the WOW Brand podcast. Free guest feature, no pitch — 30 minutes on that whole run. You keep the episode and every clip we cut for the 14.3K on @mspecperformance.

Got 10 minutes for a quick call this week?""",
"""**Opener:** "Adam? [Name] from the WOW Brand podcast — I DM'd M-Spec. Here's the pitch in one breath: you and Eddie started in your backyard in 2005, got run off by the neighbors, rented a bay in Bayside, opened Glendale in '07, and now you've got three shops — and you deliberately made Lindenhurst all-makes in 2019 to reach past the European crowd. That's a 20-year build with real decisions in it, and that's the episode."

**The ask:** "I want 30 minutes of your time for a taping. We produce and edit; you keep the full episode and the short clips for the M-Spec account. Morning, or after the shop settles down?"

**Objection 1 — "I've already got 14K followers, I don't need the exposure."** "You don't need it, agreed. But you're posting builds — you're not posting the story behind the shops, and that's the content that converts a follower into a customer who drives past two closer shops to get to you. Plus you keep the footage and can cut it however you want."

**Objection 2 — "Is this a paid placement or an ad thing?"** "Neither. No fee from you, no product being sold to you. We book operators worth listening to, you get the reach and own the clips. That's the whole arrangement."

**Close:** "Let's put a date on it. I've got Tuesday morning or Thursday evening open — pick one and I'll send the confirmation with everything you need. Show up, talk about the last twenty years, done." """)

BODY['automotive-matthey-automotive'] = ("""**Instagram DM to @mattheyauto**

Jud — you caught the car bug working next to your dad while he was converting engines to run on propane, and that turned into a real niche in alternative-fuel vehicles. Founded in 2001, now the biggest independent shop around, ASE Master Tech. That's a specific inheritance-into-specialty story, not the usual "I always liked cars."

I book guests for the WOW Brand podcast. I'd like to have you on — free feature, no pitch, 30 minutes on your dad's propane conversions, the alt-fuel niche, and building the area's largest independent. You keep the episode and every clip we cut for @mattheyauto.

Got 10 minutes for a call this week?""",
"""**Opener:** "Jud? [Name] from the WOW Brand podcast — I DM'd Matthey Auto. Calling because of the propane thing. Your dad was converting engines to run on propane, you grew up next to that, and it turned into an actual alternative-fuel niche at a shop you founded in 2001 that's now the largest independent around. Nobody else I've booked has that origin."

**The ask:** "Give me 30 minutes for a taping. We handle production; you keep the full episode plus short clips for @mattheyauto. Weekday morning, or after close?"

**Objection 1 — "The alt-fuel stuff is a small part of what we do now."** "Fine — then it's the hook, not the whole hour. We spend most of the time on how a 2001 startup became the area's largest independent shop and what an ASE Master ticket actually means at the bench. The propane story is just how we get people to press play."

**Objection 2 — "What's this cost me?"** "Nothing, and nothing gets sold to you afterward. We need good operators on the show; you get the exposure and footage you own. Straight trade."

**Close:** "Let's book it. Tuesday morning or Thursday afternoon — which works? I'll send the confirmation with the address and timing, and you just show up and talk shop." """)

BODY['automotive-new-xcell-auto-repair'] = ("""**Phone-first opener note** — no email or Instagram on file for New Xcell; the shop phone is the only verified channel. Handle the 311 angle carefully: it's why the story has legs, but Eric may be tired of being asked. Lead with the 60-year family run, let him raise the complaints himself if he wants to.

**30-second opener when he picks up:**

"Is this Eric? [Name] from the WOW Brand podcast. I'm calling because your family has been at 60 Old Fulton since 1972 and you're the last auto repair shop left in Brooklyn Heights. Third generation on a block that's changed completely around you. I want that on the show — free guest feature, nothing being sold to you."

**If he brings up the 311 complaints:** "I read the Eagle piece. We can talk about it or leave it out entirely — your call, and I'll hold to whatever you decide. The episode I actually want is 50 years of keeping a trade business alive on that block."

**Then run the booking script below.**""",
"""**Opener:** "Eric — [Name] from the WOW Brand podcast. Your family's been at 60 Old Fulton Street since 1972, you're third generation, and you're the last repair shop standing in Brooklyn Heights. That's a real story about what it takes to keep an old-line trade business alive on a block that's gentrified around you. I'd like to record it."

**The ask:** "Thirty minutes, we do all the production, and you keep the full episode plus short clips. Would a weekday morning work, or is it easier once the day's work is off the lifts?"

**Objection 1 — "If this is about the 311 complaints, I'm not interested."** "It isn't. That's how I found the shop, I'll be honest, but it's not the episode. We can leave it out completely — you tell me before we record and I don't raise it. What I want is 1972 to now, three generations, one block. If you'd rather set the record straight on the complaints, that's your option, not my agenda."

**Objection 2 — "I'm a mechanic, I'm not doing a podcast."** "Neither are most of my guests. It's a conversation about your own shop, and we edit — nobody hears the parts you stumble on. Half an hour, once, and you end up with a permanent record of the family business your grandfather started."

**Close:** "Let's put it on the books. Tuesday morning or Thursday afternoon — pick whichever hurts less. I'll confirm the details to whatever email or number you want, and you just show up and talk about the shop." """)

BODY['automotive-premium-auto-detailing'] = ("""**Cold email to info@premiumautodetailing.shop**

**Subject:** Best of Business two years running — want to tell that story on our podcast?

Vatche and Cristina —

A husband-and-wife shop running since 2000, named Best of Business for detailing in Essex County in 2025 and again in 2026, detailing everything from ambulances and fire trucks to RVs. The back-to-back award is one thing; the fact that you built it together over 25 years is the part I actually want to talk about.

I book guests for the WOW Brand podcast, and I'd like to have you both on. This is a free guest feature, not a sales call: 30 relaxed minutes on how the two of you built it, what it takes to detail an ambulance versus a sedan, and what changed in this business since 2000. We record and edit, then hand you the full episode plus every short clip to post on @premiumautodetailing.shop. All of it is yours.

No fee, no product, nothing to buy — the show grows by featuring operators like you.

Do you have 10 minutes for a call this week to see if it's a fit?

— [Name], WOW Brand podcast""",
"""**Opener:** "Is this Vatche? [Name] from the WOW Brand podcast — I emailed the shop. Calling because you and Cristina have run this together since 2000, you just took Best of Business in Essex County two years straight, and you're detailing fire trucks and RVs alongside daily drivers. A husband-and-wife shop 25 years in is a story I don't get to book often."

**The ask:** "I'd like to book both of you for a 30-minute taping. We handle everything; you keep the full episode and short clips for the shop's Instagram. Would a weekday morning work, or is it easier once the bays clear?"

**Objection 1 — "Cristina handles the front, I'm not the one who talks."** "Then have her lead. Honestly the two of you together is the better episode — 25 years of running a business with your spouse is the part people lean in for, and you'll each remember it differently. If she'd rather not, you carry it and we talk about the work."

**Objection 2 — "We stay busy on word of mouth, we don't need marketing."** "Then take it as content, not marketing. You keep every clip — that's a library for the account and for the awards you've already won, and it costs you nothing. There's no fee and nothing being sold to you on the back end."

**Close:** "Let's lock a slot. Tuesday morning or Thursday afternoon — which one? I'll send the confirmation with the address, timing and what to expect, and you two just show up and talk about the last 25 years." """)

BODY['automotive-ray-and-dana-s-inman-auto-care'] = ("""**Instagram DM to @inmanauto**

Dana — your father Raymond opened the shop in 1957, and he was a military veteran, a marathoner and a triathlete on top of it. You've carried it as a second-gen owner and put in 30-plus years as an ASE Master Tech yourself. Almost 70 years, one family, one shop. That's the episode.

I book guests for the WOW Brand podcast. Free guest feature, no pitch — 30 minutes on your dad, the shop, and what it takes to still be here. You keep the episode and every clip we cut for @inmanauto.

Got 10 minutes for a quick call this week?""",
"""**Opener:** "Dana? [Name] from the WOW Brand podcast — I DM'd the Inman account. Calling because your father Raymond founded this in 1957 — a veteran who also ran marathons and triathlons — and you've carried it as second generation with 30-plus years as an ASE Master Tech. Nearly 70 years, same family, same shop. Most businesses don't make it seven."

**The ask:** "I'd like to book you for a 30-minute taping. We do the production; you keep the episode plus short clips for the shop's page. Weekday morning, or later in the day?"

**Objection 1 — "My dad's the interesting one, not me."** "Then bring him into it. Tell me about him — the shop he opened in '57, what he was like, what he'd say about how you run it now. That's a better episode than most founder interviews, and you're the only person who can tell it."

**Objection 2 — "What's the cost, or what are you selling?"** "Neither. No fee, nothing sold to you afterward. We book operators worth listening to, you get the exposure and own the footage. That's it."

**Close:** "Let's get a date down. Tuesday morning or Thursday afternoon — which works better? I'll send the confirmation with everything you need, and you just show up and talk about your dad and the shop." """)

BODY['automotive-ride-and-shine-detail'] = ("""**Cold email to gkasparian@rideshinedetail.com**

**Subject:** "Occasionally argued over" — want that on our podcast?

Greg and Jack —

"Family-owned, operated and occasionally argued over" is the most honest line on any detailing site in New Jersey. Two brothers, 10,000 hours in, ten-plus years as the state's top-rated detailers with 550-plus reviews behind it. The arguing part is what makes it a good episode.

I book guests for the WOW Brand podcast, and I want you both on. This is a free guest feature, not a sales call: 30 relaxed minutes on building a business with your brother, what those 10,000 hours actually looked like, and how you stayed at the top of the state for a decade. We record and edit, then hand you the full episode plus every short clip to post on @rideshinedetail — all of it yours to keep and use however you want.

No fee, no product, nothing to buy. The show grows by featuring operators like you.

Ten minutes on a call this week to see if it's a fit?

— [Name], WOW Brand podcast""",
"""**Opener:** "Greg? [Name] from the WOW Brand podcast — I emailed you. Your own site says the business is 'family-owned, operated and occasionally argued over,' which is the reason I'm calling. Two brothers, ten years at the top of New Jersey detailing, 550-plus reviews. Get you and Jack in the same room on a mic and that's the episode."

**The ask:** "I'd like to book both of you for a 30-minute taping. We handle production; you keep the full episode and short clips for @rideshinedetail. What's better — a weekday morning, or after the last car goes out?"

**Objection 1 — "We're booked solid, we can't both step away."** "Then one of you comes and we make it about the partnership anyway. But if you can find a 30-minute overlap, take it — two brothers disagreeing about how the business actually got built is the version people share. One block, once."

**Objection 2 — "Is there a fee, or are you going to pitch us after?"** "No fee and no pitch, before or after. We need good operators on the show, you get the reach plus footage you own outright and can even run as ads. That's the entire trade."

**Close:** "Let's book it. Tuesday morning or Thursday evening — pick one and I'll send the confirmation with the address and timing. You two show up and argue about how it happened." """)

BODY['automotive-sernio-s-auto-body'] = ("""**Cold email to info@serniosautobody.com**

**Subject:** 40 years of Sernio's — want to tell it on our podcast?

John —

Since 1981, Sernio's has been the name people in Jersey City give you when you ask where to take a wrecked car. Four decades in one city, family-run the whole way, while the city changed around you completely. That's not a marketing claim, it's an institution — and it's the kind of story our audience actually listens to.

I book guests for the WOW Brand podcast and I'd like to have you on. This is a free guest feature, not a sales call: 30 relaxed minutes on how the shop started, what's changed in collision work since '81, and what it took to stay the go-to name in a city that turned over three times. We record and edit it, then hand you the full episode plus every short clip to post on @serniosautobody. It's all yours.

No fee, no product, nothing to buy — the show grows by featuring operators like you.

Do you have 10 minutes for a call this week?

— [Name], WOW Brand podcast""",
"""**Opener:** "John? [Name] from the WOW Brand podcast — I emailed the shop. Calling because Sernio's has been the auto body answer in Jersey City since 1981. Forty-plus years, family-run, in a city that's been rebuilt around you twice over. That's the episode I want to record."

**The ask:** "Give me 30 minutes for a taping. We do the production and editing; you keep the full episode and short clips for @serniosautobody. Weekday morning, or after close?"

**Objection 1 — "We've never advertised and it's worked fine."** "That's the point of the episode, not an argument against it. Forty years on reputation alone in Jersey City is the story. And what comes back to you is footage you own — not an ad you rented. Use it or don't."

**Objection 2 — "What's the catch?"** "There isn't one. No fee, nothing sold to you now or later. We book operators worth listening to and you get the reach plus the clips. If anybody follows up trying to sell you something, that's not us."

**Close:** "Let's put it on the calendar. Tuesday morning or Thursday afternoon — which is easier? I'll send a confirmation with the address and timing, and all you do is show up and talk about the last four decades." """)

BODY['automotive-signature-detailing-new-jersey'] = ("""**Instagram DM to @signaturedetailing**

Greg — weekend Honda racer to founding Signature in 2005, 3,400-plus vehicles protected, 1,000-plus Teslas since 2012, and you write for Detailed Image's Ask-a-Pro on top of it. You're hitting 20 years this year. That's a milestone worth recording properly.

I book guests for the WOW Brand podcast. Free guest feature, no pitch — 30 minutes on the 20-year run, the Tesla call in 2012, and what you've learned writing for other pros. You keep the full episode and every clip we cut for @signaturedetailing.

Got 10 minutes for a quick call this week?""",
"""**Opener:** "Greg? [Name] from the WOW Brand podcast — I DM'd the Signature account. Calling on the 20-year mark: weekend Honda racer to 3,400-plus vehicles protected, 1,000-plus Teslas since 2012, and you're a contributor to Detailed Image's Ask-a-Pro column. You already teach this trade in writing — I want the spoken version."

**The ask:** "Book me 30 minutes for a taping. We produce and edit, you keep the episode plus short clips for @signaturedetailing. Morning or late afternoon?"

**Objection 1 — "I already put my thinking out through the blog."** "And that's exactly why you're an easy guest — you've done the work of organizing it. The blog reaches other detailers. This reaches car owners and business people who'll never read a detailing column, and it's your 20-year mark. Different audience, same expertise."

**Objection 2 — "What does it cost?"** "Nothing, and nothing gets sold to you after. We need operators worth listening to; you get the reach and own every clip. That's the deal in full."

**Close:** "Let's set it. Tuesday morning or Thursday afternoon — pick one, I'll send the confirmation with the details, and you show up and talk about twenty years of it." """)

BODY['automotive-superior-automotive-repair'] = ("""**Instagram DM to @superiorautonj**

Freddie and Jim — you two met as kids at a Christian summer camp in 1990 and ended up building a shop together, and you market yourselves as the most female-friendly repair facility in South Jersey with real charity work behind it. Almost nobody in this trade takes a position like that on purpose.

I book guests for the WOW Brand podcast. Free guest feature, no pitch — 30 minutes on the friendship, the shop, and why you built it that way. You keep the full episode and every clip we cut for @superiorautonj.

Got 10 minutes for a quick call this week?""",
"""**Opener:** "Freddie? [Name] from the WOW Brand podcast — I DM'd the Superior account. Two things brought me here: you and Jim met at a Christian summer camp in 1990 and ended up business partners, and you've deliberately built the most female-friendly repair shop in South Jersey. Auto repair has a trust problem with women drivers and you built the whole shop around fixing it. That's a real episode."

**The ask:** "I'd like both of you for a 30-minute taping. We handle production; you keep the full episode and short clips for the shop's page. Weekday morning, or after close?"

**Objection 1 — "The camp story is personal, I don't want to make it a marketing thing."** "Then we don't. It's how you two met, that's all — and it's why a 35-year partnership held. We spend the rest on the shop and the standard you set for how customers get treated. You tell me what's off the table before we record and I hold to it."

**Objection 2 — "We're not looking to spend money on promotion."** "You won't. No fee, nothing sold to you. And the clips come back to you free — that's usually the line item people pay a videographer for."

**Close:** "Let's book it. Tuesday morning or Thursday afternoon — which works for you both? I'll send the confirmation with everything you need, and you two show up and tell it." """)

BODY['automotive-big-power-racing'] = ("""**Instagram DM to @bigpowerracing**

Chris — "If you dream it, we can build it" is a big claim, and ground-up restorations and custom performance builds are how you back it. Long Island's muscle-car shop running a build-anything premise is a completely different business from a volume repair shop — few cars, long cycles, high ticket — and that's the part I want to get into.

I book guests for the WOW Brand podcast. Free guest feature, no pitch — 30 minutes on the builds and the economics behind them. You keep the full episode and every clip we cut for @bigpowerracing, and your shop floor shoots better than anything else I book.

Got 10 minutes for a quick call this week?""",
"""**Opener:** "Chris? [Name] from the WOW Brand podcast — I DM'd Big Power. Calling because your whole premise is 'if you dream it, we can build it,' and that's a genuinely different business than the repair shops I usually talk to — ground-up restorations, long cycles, high ticket, few cars. Plus your floor is the best-looking thing I'd put on camera all year."

**The ask:** "Give me 30 minutes for a taping. We produce and edit, and you keep the full episode plus the short clips — for a restoration shop those clips are basically a portfolio. Weekday morning, or after hours?"

**Objection 1 — "My customers find me by word of mouth in the car scene."** "They do, and this doesn't replace that. But a ground-up build is the most watchable content in this entire industry and you're sitting on it. You keep every clip and can post them for years. Costs you a half hour."

**Objection 2 — "How much is this?"** "Nothing. No fee, and nothing gets sold to you after. We book operators worth listening to; you get the reach and own the footage."

**Close:** "Let's put a date on it. Tuesday morning or Thursday evening — pick one and I'll send the confirmation with everything you need. Show up, walk me through a build, done." """)

BODY['automotive-elite-detail-studio'] = ("""**Instagram DM to @elite_detailstudio**

Alex — you started in 2018 out of a one-car garage at home and scaled it into a 2,300 square foot studio, IDA Skills-Validated, authorized on Feynlab and HyperClean. Seven years from a home garage to a real facility with the certifications to back it is a story most detailers only claim.

I book guests for the WOW Brand podcast. Free guest feature, no pitch — 30 minutes on the jump from home garage to studio and what the certifications actually changed. You keep the full episode and every clip we cut for @elite_detailstudio.

Got 10 minutes for a quick call this week?""",
"""**Opener:** "Alex? [Name] from the WOW Brand podcast — I DM'd Elite Detail Studio. Calling because of the arc: 2018, one-car garage at your house, and now a 2,300 square foot studio, IDA Skills-Validated, authorized on Feynlab and HyperClean. There are a thousand guys detailing out of a garage right now who need to hear how you made that jump."

**The ask:** "Book me 30 minutes for a taping. We produce and edit, you keep the full episode and short clips for the studio's account. Weekday morning, or after close?"

**Objection 1 — "I'm still small, I don't think I'm the right guest."** "You're exactly the right guest. The guy who made the leap two years ago is more useful to listen to than the guy who made it twenty years ago and forgot the details. You still remember what the first lease payment felt like."

**Objection 2 — "What's it cost?"** "Nothing, and there's no pitch after. We need operators worth listening to; you get the exposure plus clips you own — which for a detail studio is content you'd otherwise pay for."

**Close:** "Let's lock it in. Tuesday morning or Thursday evening — which works? I'll send the confirmation with the address and timing, and you show up and talk about how you built it." """)

BODY['automotive-northside-auto-body'] = ("""**Phone-first opener note** — no email or Instagram on file for Northside; the Poughkeepsie number is the only verified channel. Confirm you have Anthony and not a front-desk estimator before you get into the ask.

**30-second opener when he picks up:**

"Is this Anthony? [Name] from the WOW Brand podcast. I'm calling because you took a family-owned Poughkeepsie body shop and grew it to three Hudson Valley locations — Poughkeepsie, Rhinebeck and Fishkill — all I-CAR Gold Class. Multi-site is rare in independent collision; most operators run one shop their whole career. That's the story I want on the show. Free guest feature, nothing being sold to you."

**If he asks what it is before you get to the ask:** "Thirty-minute recorded conversation about how you got to three shops. We produce it, you keep the full episode and every clip we cut. No fee."

**Then run the booking script below.**""",
"""**Opener:** "Anthony — [Name], WOW Brand podcast. You took a family body shop in Poughkeepsie and turned it into three locations across the Hudson Valley — Poughkeepsie, Rhinebeck, Fishkill — all I-CAR Gold Class. In independent collision that basically doesn't happen; most guys run one shop for forty years. I want to record how you did it."

**The ask:** "Thirty minutes, we handle all the production, and you keep the full episode plus short clips you own. What's easier for you — a weekday morning, or later once the estimates are done?"

**Objection 1 — "Three shops, I don't have the time."** "That's the whole reason you're worth interviewing, and it's 30 minutes once. I do the prep, the recording and the editing. And the clips are as good for hiring techs as they are for customers — at three locations, staffing is probably your tighter constraint."

**Objection 2 — "I don't want to talk numbers or give away how we run it."** "You set the line. I'm not after your financials. I'm after the decisions — why Rhinebeck, why Fishkill, what broke when you went from one shop to two. Anything you don't want on tape, say so up front and it doesn't get asked."

**Close:** "Let's get a date. Tuesday morning or Thursday afternoon — pick whichever hurts less. I'll confirm the details wherever you want them sent, and you just show up and talk about the three shops." """)

BODY['automotive-premier-detailing-nj'] = ("""**Cold email to info@premierdetailingnj.com**

**Subject:** Three teenagers in 2016 → a warranty-backed coating business

Darien, Jay and Rory —

Three suburban kids starting a detailing business in 2016 is common. Building it around a federally-backed vehicle-preservation warranty product is not — that's a structural decision most detailers never think to make, and it's why I'm writing.

I book guests for the WOW Brand podcast and I'd like the three of you on. This is a free guest feature, not a sales call: 30 relaxed minutes on starting it as teenagers, staying partners through it, and why you built the business around a warranty product instead of just selling coatings by the job. We record and edit, then hand you the full episode plus every short clip to post on @premierdetailingnj. All of it is yours to keep and use however you want.

No fee, no product, nothing to buy — the show grows by featuring founders like you.

Do you have 10 minutes for a call this week to see if it's a fit?

— [Name], WOW Brand podcast""",
"""**Opener:** "Is this Darien? [Name] from the WOW Brand podcast — I emailed Premier. Calling because you three started this in 2016 as teenagers and then built it around a federally-backed vehicle-preservation warranty instead of selling coatings job by job. Three young founders who structured the business on purpose is a much better episode than another detailing shop."

**The ask:** "I'd like all three of you for a 30-minute taping — or two if the third can't make it. We handle everything and you keep the full episode plus short clips for @premierdetailingnj. What's easier, a weekday morning or an evening?"

**Objection 1 — "We're young, are people really going to care?"** "That's the reason they'll care. Three guys who started this before they could legally rent a car and built something structural out of it — that's the version of this trade nobody's heard. Age is the hook, not the liability."

**Objection 2 — "Do we have to pay for this, or is it an ad?"** "Neither. No fee and nothing sold to you. You get the exposure and every clip to keep — for a business your size, that clip library is worth more than the episode itself."

**Close:** "Let's book it. Tuesday morning or Thursday evening — pick one and I'll send the confirmation with the address, timing, and what to expect. You three show up and tell it." """)

BODY['automotive-throggs-neck-auto-center'] = ("""**Phone-first opener note** — no email or Instagram on file for Throggs Neck Auto Center; the East Tremont number is the only verified channel. John is the owner of record on the NYS DMV vehicle-safety facility registration, so ownership is documented — ask for him by name.

**30-second opener when he picks up:**

"Is this John? [Name] from the WOW Brand podcast. I'm calling because you've been on East Tremont Avenue since 1984 — forty years through the entire transformation of Throggs Neck, and one of the last non-chain shops left in the east Bronx. That's a story about a neighborhood as much as a business, and I want it on the show. Free guest feature, nothing being sold to you."

**If he asks what it is before you get to the ask:** "Half-hour recorded conversation about the shop and the neighborhood. We produce it, you keep the episode and every clip. No fee, no catch."

**Then run the booking script below.**""",
"""**Opener:** "John — [Name], WOW Brand podcast. Forty years on East Tremont Avenue, since 1984, and you're one of the last independent repair shops left in the east Bronx. You've watched Throggs Neck change completely from the same doorway. That's an episode I can't get from anybody else."

**The ask:** "Thirty minutes, we do all the production, and you keep the full episode plus short clips. Would a weekday morning work, or is it easier after the day's work is out?"

**Objection 1 — "Nobody wants to hear about a repair shop."** "They want to hear about a neighborhood, and you've got the longest continuous view of it on that avenue. Forty years, one door, everything around you turned over. The shop is how you tell it, not the subject."

**Objection 2 — "Who's paying for this and what do you want from me?"** "Nobody pays and I want a half hour. No fee, nothing sold to you now or later. We feature operators, you get the exposure and own every clip we cut. If someone calls you afterward trying to sell something off this, it isn't us."

**Close:** "Let's put a date on it. Tuesday morning or Thursday afternoon — which one? I'll send the confirmation wherever you want it, and you just show up and talk about the avenue." """)

BODY['automotive-waxman-of-tristate-car-detailing-center'] = ("""**Cold email to waxmantristate@gmail.com**

**Subject:** They called you The Waxman, so you named the shop it

Paul —

Your friends nicknamed you "The Waxman" for your waxology and you turned the nickname into the sign over the door. That's the best brand-origin story I've come across in this business, and you've backed it up since 1998 — 20K-plus on Instagram and over a thousand 5-star Google reviews.

I book guests for the WOW Brand podcast and I want you on it. This is a free guest feature, not a sales call: 30 relaxed minutes on the nickname, 27 years in Jersey City, and how you built an audience most detail shops would pay serious money for. We record and edit it, then hand you the full episode plus every short clip to post on @waxmanoftristate. It's all yours.

No fee, no product, nothing to buy — the show grows by featuring operators like you.

Ten minutes on a call this week to see if it's a fit?

— [Name], WOW Brand podcast""",
"""**Opener:** "Paul? [Name] from the WOW Brand podcast — I emailed you. Calling because of the name. Your friends called you The Waxman for your waxology and you put it on the building. Since 1998, 20K on Instagram, a thousand-plus 5-star reviews. Most shops spend years trying to invent a brand; yours got handed to you and you were smart enough to take it."

**The ask:** "Give me 30 minutes for a taping. We produce and edit, you keep the full episode plus short clips for @waxmanoftristate. Weekday morning, or after close?"

**Objection 1 — "I've got 20,000 followers already, I don't need the reach."** "You don't. But you're posting results, not the story — and the story is the whole reason the brand works. That episode is the one you pin. Plus you keep the footage and cut it however you want."

**Objection 2 — "Is this free or is there a fee somewhere?"** "Free, and there's nothing sold to you afterward. We book operators worth listening to, you get the exposure and own every clip. That's the whole trade."

**Close:** "Let's book a slot. Tuesday morning or Thursday evening — pick one and I'll send the confirmation with the address and timing. Show up and tell me how you got the nickname." """)

base = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(io.open(os.path.join(base, 'leads.csv'), encoding='utf-8')))
written = []
for r in rows:
    slug = (r.get('outreach_slug') or '').strip()
    if slug not in BODY:
        continue
    path = os.path.join(base, 'outreach', slug + '.md')
    if os.path.exists(path):
        continue
    email = (r.get('email') or '').strip()
    ig = (r.get('ig_handle') or '').strip()
    contact = email if email else (('IG ' + ig) if ig else 'no email or IG on file')
    header = '%s | %s (%s) | %s | %s | %s | confidence: %s' % (
        r['business'].strip(), r['owner'].strip(), r['title'].strip(),
        r['city'].strip(), r['phone'].strip(), contact, r['confidence'].strip())
    invite, phone = BODY[slug]
    doc = (header + '\n\n**Hook:** ' + r['hook'].strip() + '\n\n## Invite\n\n' + invite
           + '\n\n## Phone follow-up script — booking call\n\n' + phone
           + '\n\n> Draft only - a human sends the invite and makes the call. Verify the phone first.\n')
    io.open(path, 'w', encoding='utf-8').write(doc)
    written.append(slug)

print('wrote %d' % len(written))
for s in written:
    print(' ', s)
