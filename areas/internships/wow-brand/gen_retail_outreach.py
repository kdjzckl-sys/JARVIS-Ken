# -*- coding: utf-8 -*-
import csv, os, io

BODIES = {}

BODIES['retail-glr-books-global-language-reads'] = u"""## Invite

**Instagram DM:**

Caterina — [Name] with the WOW Brand podcast. A neuroscientist who started writing children's science books and then opened a Main Street bookstore carrying more than a dozen languages — built in Gabriel's memory, and run as a language-and-debate hub with game nights instead of a shelf-and-register shop. That's an episode. Free guest feature promoting GLR, nothing to buy, and you keep the full episode plus short clips for @globallanguagereads. Ten minutes on the phone?

## Phone follow-up script — booking call

**Opener:** "Hi Caterina, [Name] from the WOW Brand podcast — I messaged @globallanguagereads. Calling because a neuroscientist writing children's science books and then opening a bookstore in Port Jefferson stocking a dozen-plus languages isn't a career change, it's the same instinct pointed at a room. And you built it in Gabriel's memory. I'd like that on the show."

**The ask:** "It's a free guest feature — about thirty minutes recorded, no cost, nothing I'm selling. We'd talk about why GLR is a hub with game nights and language classes instead of shelves and a register, how you decide which languages to carry, and what the neuroscience background actually changed about how you run it. You keep the full episode plus short vertical clips for the store."

**Objection 1 — "We're a small independent shop. Is your audience even right for us?"**
"Independent is the audience. People listen for the person who chose the harder version of the business, and a multilingual bookstore on a Main Street is exactly that."

**Objection 2 — "The memorial part is personal. I don't want it turned into content."**
"Your call entirely. You set what's on the table before we record, and anything you'd rather keep private stays out. The shop's story stands on its own."

**Close:** "Let's get a taping on the calendar. A weekday morning before the shop fills up, or after close — pick one and I'll hold it, then send confirmation and a few talking points."
"""

BODIES['retail-hamilton-and-adams'] = u"""## Invite

**Subject:** Two middle names on a Kingston storefront

Andrew —

You and Clark named the shop with your own middle names, went from a Small Business Saturday idea in November 2016 to open doors by April 2017, and built "Upstate & Chill" into a line strong enough to carry a second store in Ithaca. Fifteen years inside GAP and DKNY on your side, zero retail experience on his — that pairing is the part nobody ever hears.

I book guests for the WOW Brand podcast, and I'd like to feature you. It's free, and the episode is about Hamilton & Adams, not a pitch for anything. We'd get into the five-month sprint from idea to open doors, why you built a brand instead of just a buy, and how the People's Place giveback fits the model. You keep everything we cut — the full episode plus short vertical clips, yours to run on @hamiltonandadams and the site.

Worth ten minutes on the phone to see if it lands?

— WOW Brand

## Phone follow-up script — booking call

**Opener:** "Hi Andrew, [Name] with the WOW Brand podcast — I emailed info@ earlier this week. Calling because of the timeline: a Small Business Saturday idea in November 2016 to open doors in April 2017 is about five months, and you did it with a partner who'd never worked retail while you had fifteen years at GAP and DKNY. That's an operating story, not a fashion one."

**The ask:** "I'd like to book a taping. Thirty minutes, I run the conversation — naming the shop off your two middle names, turning Upstate & Chill into a trademarked line, and what made Ithaca the second store instead of a bigger first one. It's free, there's nothing I'm selling, and you keep the full episode plus short clips for the brand's channels."

**Objection 1 — "We're fine on marketing. The brand already travels."**
"Then this is easy — you don't need me to build anything. It's a distribution channel plus finished clips you didn't have to shoot, in front of a room that hasn't met you yet."

**Objection 2 — "Two stores now. When would I even sit down for this?"**
"One block, your pick — a slow weekday morning before the floor picks up, remote or in person. Thirty minutes, and everything after it is on us."

**Close:** "Let's put a taping on the calendar. Give me a weekday morning that's dead in Kingston and I'll hold it, then send confirmation and three talking points so you can walk in cold."
"""

BODIES['retail-le-shag'] = u"""## Invite

**Subject:** "Where your frame of mind begins" — on our show

Jennifer —

Broadway, red carpets and editorial, and then you opened your own room in the Stockade district instead. Three locations later — Kingston, Woodstock, NYC — you still frame the whole business around self-image as the thing that sets someone's day: it's where your frame of mind begins. That's a thesis, not a tagline, and it's rarer in this industry than it should be.

I book guests for the WOW Brand podcast, and I'd like to feature you. Free, and the episode is about Le Shag — I'm not selling you anything. We'd cover the jump from editorial work to owning the chair, what going from one location to three actually cost you, and the Chronogram Readers' Choice placement. You keep everything we cut: the full episode plus short verticals for @leshagbeauty.

Ten minutes on the phone to see if it's a fit?

— WOW Brand

## Phone follow-up script — booking call

**Opener:** "Hi Jennifer, [Name] from the WOW Brand podcast — I sent a note to info@leshag.com. Calling about the line the whole business runs on: self-image is where your frame of mind begins. Most salon owners talk about the cut. You talk about what the person does with the rest of their day. That's the episode I want."

**The ask:** "I'd like to book you for a taping. About thirty minutes, relaxed, I run it — Broadway and editorial into owning your own room in the Stockade, what Kingston to Woodstock to the city actually demanded of you, and the Readers' Choice placement. Free guest feature, nothing to buy, and you keep the full episode plus short clips."

**Objection 1 — "I'm behind the chair. My day is booked out weeks ahead."**
"Which is why it's one block, your pick — early before the first client, or the gap you already leave midday. Thirty minutes recorded, the rest is on us."

**Objection 2 — "What do you get out of this?"**
"Good operators make the show worth listening to. You get the exposure and the finished clips, we get an episode people finish. No fee in either direction."

**Close:** "Let's hold a taping slot. Kingston or remote, whichever is easier — give me a morning next week and I'll send the confirmation plus a few talking points."
"""

BODIES['retail-luxeswap'] = u"""## Invite

**Instagram DM:**

Matthew — [Name] with the WOW Brand podcast. Versace, Chanel, Oscar de la Renta, Gucci and Prada behind you and Natascha, and you turned that into 288,000+ items and $15M+ moved for 3,000+ consignors — almost entirely through eBay and AuctionNinja instead of a storefront. Then Best Vintage Clothing Store in the 2026 Best of Long Island. I'd like to feature you. Free, nothing to buy, and you keep the full episode plus clips for @luxeswap. Ten minutes on the phone?

## Phone follow-up script — booking call

**Opener:** "Hi Matthew, [Name] from the WOW Brand podcast — I sent a note to @luxeswap. Calling because of the model. Most people coming out of Versace and Chanel open a shop. You and Natascha built a consignment house that runs on eBay and AuctionNinja and moved fifteen million dollars for three thousand consignors. That's a business conversation, not a fashion one."

**The ask:** "I'd like to book a taping. Thirty minutes, I run it — why marketplace-first instead of storefront-first, what 288,000 items teaches you about pricing luxury resale, and how you keep three thousand consignors trusting you with their goods. Free guest feature, nothing to buy, and you keep the full episode plus short verticals for LuxeSwap."

**Objection 1 — "Our buyers come from eBay, not from podcasts."**
"Buyers, sure. Consignors are the real constraint — someone deciding who to hand a four-thousand-dollar bag to, and a founder who explains the process out loud wins that decision. Treat it as a consignor asset, not a buyer ad."

**Objection 2 — "What's the catch?"**
"None. No fee, no product, no follow-up sales call. We need real operators on the show, you get the reach and the clips. That's the whole trade."

**Close:** "Let's put a taping slot down. Oyster Bay or remote — give me a day that works this month, I'll hold it and send the talking points ahead."
"""

BODIES['retail-measured-to-fit'] = u"""## Invite

**Phone-first opener note** — nothing published to write to: no email address and no Instagram handle on file. The call is the first touch, so the opener has to carry the whole thing.

Lead with the basement. Beverly and Gail started in 2007 because neither of them could find a bra that fit, ran the business out of that basement for four-plus years, and only took a storefront in August 2012. That's roughly five years of proving demand before a single day of retail rent — an unusually disciplined version of a story most owners tell backwards. The 28A-56K range and the Chronogram Readers' Choice win are the proof points; the frustration in 2007 is the hook. Ask for Beverly by name — she's President and co-founder. This is a fitting-room business, so call between appointments, not during, and expect voicemail once before you reach her.

## Phone follow-up script — booking call

**Opener:** "Hi Beverly, [Name] with the WOW Brand podcast. Calling because of how Measured To Fit started — you and Gail couldn't find a bra that fit, so you started fitting people out of your own basement in 2007, and you stayed there four-plus years before taking the storefront in 2012. Most people rent first and figure out demand later. You did it the other way around."

**The ask:** "I'd like to feature you on the show — a free guest spot, about thirty minutes recorded. It's about the business, not a pitch for anything; there's nothing I'm selling. We'd cover the basement years, what it actually takes to fit 28A through 56K, and what the Readers' Choice win did for the door. You keep the full episode plus short vertical clips, yours to use however you want."

**Objection 1 — "We don't really do marketing. Word of mouth is how we grow."**
"That's exactly why this works. A recorded conversation is word of mouth that keeps running after you hang up — someone hears you explain a fitting and walks in already trusting you."

**Objection 2 — "Fittings run all day. When would I do this?"**
"One block on your schedule. Before you open, or the slowest stretch you've got midweek. Thirty minutes, and the editing is on us."

**Close:** "Let's get a taping on the calendar. Give me a morning in Wappingers Falls that's usually quiet and I'll hold it — I'll send a confirmation and a few talking points so it's an easy sit."
"""

BODIES['retail-nefer-bookcaf'] = u"""## Invite

**Instagram DM:**

Lonna — [Name] with the WOW Brand podcast. A Black-woman-owned bookstore and coffee bar right off the Wakefield station, built deliberately as a third space for a part of the northeast Bronx that had none — global espresso and bush teas next to the books, on the idea that people should leave more curious, more connected and more themselves. I'd like to feature you on the show. Free, nothing to buy, and you keep the full episode plus clips for @neferbookcafe. Ten minutes on the phone?

## Phone follow-up script — booking call

**Opener:** "Hi Lonna, [Name] from the WOW Brand podcast — I sent a note to @neferbookcafe. Calling because of the thesis. You didn't open a bookstore that happens to serve coffee; you opened a third space for a corner of the northeast Bronx that didn't have one, and you said it out loud — people should leave more curious, more connected and more themselves. That's the episode."

**The ask:** "I'd like to book a taping. About thirty minutes, I run the conversation — why Wakefield and why right by the station, what a third space actually requires that a retail shop doesn't, and how the espresso and bush teas fit alongside the books. Free guest feature, nothing to buy, and you keep the full episode plus short vertical clips for the shop."

**Objection 1 — "I'm running the floor and the bar. There's no free half-hour."**
"One block, your pick — before you open, or the dead stretch after the morning rush. Thirty minutes recorded, and everything after that is our work, not yours."

**Objection 2 — "Is this a sales call dressed up as an interview?"**
"No. There's no fee, no product, and no follow-up pitch. The show runs on real operators; you get the exposure and finished clips to post."

**Close:** "Let's put a taping on the calendar. At the shop or remote, whichever is easier — give me a day next week and I'll hold it, then send confirmation and a few talking points."
"""

BODIES['retail-scarsdale-pilates'] = u"""## Invite

**Instagram DM:**

Renee — [Name] with the WOW Brand podcast. You took over a twenty-plus-year classical Pilates studio in 2020 — the worst year on record to buy a fitness business — then rebranded it and rebuilt it into a Best of Westchester winner. Almost every guest I book founded something. You inherited something and fixed it, which is the rarer and harder story. Free guest feature, nothing to buy, and you keep the full episode plus clips for @scarsdalepilates. Ten minutes on the phone?

## Phone follow-up script — booking call

**Opener:** "Hi Renee, [Name] from the WOW Brand podcast — I messaged @scarsdalepilates. Calling because of the timing. Buying an established studio in 2020, of all years, and then rebranding a twenty-year classical practice without losing the clients who came for it — that's a turnaround, and nobody tells that version. Everyone tells the founding story."

**The ask:** "I'd like to book you for a taping. Thirty minutes, relaxed, I run it — what you kept from the old studio and what you changed, how you carried the existing clients through a rebrand, and what running it through 2020 actually taught you. It's a free guest feature, nothing to buy, and you keep the full episode plus short vertical clips."

**Objection 1 — "I didn't build it from scratch. There's not much of a story here."**
"There's more. Anyone can open a room. Taking over a twenty-year practice and getting it to a Best of Westchester win is the harder problem, and people running the same play elsewhere want to hear how you did it."

**Objection 2 — "I'm teaching most of the schedule."**
"One block, your pick — between sessions, or before the first client. Thirty minutes and the production side is ours."

**Close:** "Let's hold a taping slot. Give me a morning in Scarsdale that's usually light and I'll put it down, then send confirmation and a few talking points ahead of time."
"""

BODIES['retail-shoppe-girl'] = u"""## Invite

**Instagram DM:**

Sarah — [Name] with the WOW Brand podcast. Marist fashion merchandising in 2020, straight into the pandemic, and you opened a consignment boutique instead of taking a job. XS to 4X on purpose, female-owned and cruelty-free brands only, your mom Rebecca in the shop with you. Then 30 Under 30 and Chronogram Readers' Choice for Sustainable Business. Free guest feature promoting Shoppe Girl, nothing to buy, and you keep the full episode plus clips for the shop's page. Ten minutes on the phone?

## Phone follow-up script — booking call

**Opener:** "Hi Sarah, [Name] from the WOW Brand podcast — I sent a note to the shop's page. Calling because of 2020. You finished a fashion merchandising degree into the worst hiring year anyone can remember and opened a store instead of sending resumes, and you're running it in Red Hook with your mom, who's been a nail tech in that village for years. That's the episode."

**The ask:** "I'd like to book a taping. Thirty minutes, I run it — why you went XS to 4X when almost no boutique does, what sticking to female-owned and cruelty-free brands actually costs you on the buy side, and what working with your mother is like day to day. Free guest feature, nothing to buy, and you keep the full episode plus short vertical clips for the shop."

**Objection 1 — "We're small. Is this really worth your time or mine?"**
"You're 30 Under 30 and a Readers' Choice winner a few years in. Size isn't the filter — a clear point of view is, and yours is unusually specific."

**Objection 2 — "I'm on the floor alone most days."**
"One block, your pick. Before you open, or a slow weekday afternoon. Thirty minutes, and everything after it — editing, clips, the whole cut — is on us."

**Close:** "Let's get a taping on the calendar. Red Hook or remote, whichever is easier — give me a day that works and I'll hold it, then send confirmation and a few talking points."
"""

BODIES['retail-sweet-pickle-books'] = u"""## Invite

**Instagram DM:**

Leigh — [Name] with the WOW Brand podcast. Strand communications director, out of a job mid-pandemic, and you opened a used bookstore on Orchard Street in November 2020 with 360 jars of pickles you'd preserved yourself — customers still trading books for pickles, in a neighborhood that once had nearly three thousand pickle stores. I want that on the show. Free guest feature about the shop, nothing to buy, and you keep the full episode plus clips for @sweetpicklebooks. Ten minutes on the phone?

## Phone follow-up script — booking call

**Opener:** "Hi Leigh, [Name] from the WOW Brand podcast — I sent a note to @sweetpicklebooks. Calling because of the 360 jars. Losing the Strand job mid-pandemic and opening a used bookstore on Orchard Street in November 2020 is already a story; doing it with pickles you preserved yourself, as a nod to the nearly three thousand pickle stores the Lower East Side used to have, is a whole episode."

**The ask:** "I'd like to book a taping. About thirty minutes, I run the conversation — going from communications at the Strand to owning the shelf, why the book-for-pickle trade stuck instead of being a one-week gimmick, and what Orchard Street has taught you about used-book economics. Free guest feature, nothing to buy, and you keep the full episode plus short vertical clips."

**Objection 1 — "The pickle thing gets covered constantly. I'd rather not do that bit again."**
"Then we don't. What I actually want is the business — how you buy, what moves, and why a used bookstore works on that block. The pickles are the door, not the room."

**Objection 2 — "I'm behind the counter by myself."**
"One block, your pick, before you open or a quiet weekday stretch. Thirty minutes and the editing is ours."

**Close:** "Let's put a taping on the calendar. At the shop or remote — give me a day in the next two weeks and I'll hold it, then send confirmation and a few talking points."
"""

BODIES['retail-village-works'] = u"""## Invite

**Instagram DM:**

Joey — [Name] with the WOW Brand podcast. Cafe con Leche at Paradise Garage, Urban Works on Mulberry, and then friends telling you New York culture was over right before you opened anyway on cheap COVID rent in February 2021 — and later took the old St. Mark's Bookshop space, noon to midnight, 365, walls handed to NYC artists. I'd like to feature you. Free, nothing to buy, and you keep the full episode plus clips for the 18k on @villageworksnyc. Ten minutes on the phone?

## Phone follow-up script — booking call

**Opener:** "Hi Joey, [Name] from the WOW Brand podcast — I sent a note to @villageworksnyc. Calling because of what people told you. Friends said New York culture was over when you pitched the shop, and you opened in February 2021 anyway — after Cafe con Leche at Paradise Garage and Urban Works on Mulberry — and then took the old St. Mark's Bookshop space. That's a decades-long argument about this city, settled by just doing it."

**The ask:** "I'd like to book a taping. Thirty minutes, I run it — LA to New York in '83, what the parties and the gallery taught you about running a room, why noon to midnight every day of the year, and how you decide which artists get the walls. Free guest feature, nothing to buy, and you keep the full episode plus short vertical clips."

**Objection 1 — "I've done press already. What's new here?"**
"Those were write-ups about the shop. This is you talking for thirty minutes about why you opened it when everyone said not to — different format, and you keep the clips."

**Objection 2 — "The shop's open twelve hours a day. When?"**
"Before noon, when you're the only one in there. One block, thirty minutes, and everything after is on us."

**Close:** "Let's hold a taping slot. St. Marks or remote — give me a morning that works and I'll put it down, then send confirmation and a few talking points."
"""

BODIES['retail-world-s-end-comics'] = u"""## Invite

**Instagram DM:**

Cristopher — [Name] with the WOW Brand podcast. Moving the shop up to Wall Street in 2022 and converting a retail counter into a tabletop clubhouse — in-house game library, standing D&D, Magic and Warhammer nights — is a bet on the room over the register, and Chronogram readers just voted it Comic Book Store of the year. I'd like to feature World's End on the show. Free, nothing to buy, and you keep the full episode plus clips for @worldsendcomics. Ten minutes on the phone?

## Phone follow-up script — booking call

**Opener:** "Hi Cristopher, [Name] from the WOW Brand podcast — I sent a note to @worldsendcomics. Calling because of the 2022 call. Moving up to Wall Street and turning the shop from a counter into a clubhouse — game library, standing D&D and Magic and Warhammer nights — is a real bet, and the Chronogram Readers' Choice win says it paid. That's the conversation I want."

**The ask:** "I'd like to book a taping. Thirty minutes, I run it — how you and Michael landed on Uptown, what changes when the room matters as much as the product, and what Andrea sees running the floor day to day that you don't from the ownership seat. Free guest feature, nothing to buy, and you keep the full episode plus short vertical clips."

**Objection 1 — "Andrea runs the day-to-day. She'd be the better guest."**
"Then bring her — either of you, or both. I want the person who made the call and the person living with it."

**Objection 2 — "Game nights fill our evenings. There's no window."**
"That's the point of doing it before open. One block, a weekday morning, thirty minutes. Everything after is our work."

**Close:** "Let's get a taping on the calendar. Kingston or remote — give me a morning that's quiet before the doors open and I'll hold it, then send confirmation and a few talking points."
"""

BODIES['retail-p-and-t-knitwear'] = u"""## Invite

**Subject:** Hymie's name back on the Lower East Side

Bradley —

You named the store after the 1952 sweater shop your grandfather opened on Allen Street with Mike Pudlo, a man he met in an American displacement camp in Germany — and then built it as a deliberately unprofitable bookstore with a free community podcast studio and near-nightly events. You host a show yourself, so you already know what a real conversation is worth and won't need me to warm you up.

I book guests for the WOW Brand podcast and I'd like to feature you. Free, and the episode is about P&T, not a pitch for anything. I'd want the naming, the decision to give the studio away instead of renting it, and what "deliberately unprofitable" actually looks like on a P&L when you're the one funding it. You keep the full episode plus short vertical clips for @ptknitwear.

Ten minutes on the phone to see if it's worth doing?

— WOW Brand

## Phone follow-up script — booking call

**Opener:** "Hi Bradley, [Name] with the WOW Brand podcast — I emailed info@ptknitwear.com. Calling because of the name. P&T was your grandfather Hymie's sweater shop on Allen Street in 1952, opened with a man he met in a displacement camp, and you put that name back on the same neighborhood as a bookstore with a free podcast studio inside it. I want that on the show."

**The ask:** "Thirty minutes recorded, I run the conversation — the naming, why the studio is free instead of a revenue line, what deliberately unprofitable means when you're the one writing the checks, and whether near-nightly programming is actually sustainable. It's a free guest feature, nothing I'm selling, and you keep the full episode plus short vertical clips."

**Objection 1 — "I have my own podcast and my own studio. Why would I use yours?"**
"Because here you're the guest, not the host. You don't produce anything, you just talk — a different room than yours, and you leave with clips for P&T you didn't have to cut."

**Objection 2 — "The interest isn't the problem. The calendar is."**
"One block, your pick, remote if that's easier. Have your team hand me a window and I'll take whatever's left of it."

**Close:** "Let's hold a taping. Give me a day in the next two weeks — I'll send the confirmation and three talking points so it's an easy sit."
"""

FOOTER = u"> Draft only - a human sends the invite and makes the call. Verify the phone first.\n"

rows = list(csv.DictReader(io.open('leads.csv', encoding='utf-8-sig')))
written = []
for r in rows:
    slug = r['outreach_slug'].strip()
    if slug not in BODIES:
        continue
    path = os.path.join('outreach', slug + '.md')
    if os.path.exists(path):
        print('SKIP exists: ' + slug)
        continue
    bits = [u'business: %s' % r['business'].strip(),
            u'owner: %s (%s)' % (r['owner'].strip(), r['title'].strip()),
            u'city: %s' % r['city'].strip(),
            u'phone: %s' % r['phone'].strip()]
    if r['email'].strip():
        bits.append(u'email: %s' % r['email'].strip())
    if r['ig_handle'].strip():
        bits.append(u'IG: %s' % r['ig_handle'].strip())
    bits.append(u'confidence: %s' % r['confidence'].strip())
    header = u' | '.join(bits)
    doc = header + u'\n\n**Hook:** ' + r['hook'].strip() + u'\n\n' + BODIES[slug] + u'\n' + FOOTER
    with io.open(path, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(doc)
    written.append(slug)

print('WROTE %d' % len(written))
for s in written:
    print('  ' + s)
missing = [s for s in BODIES if s not in written]
print('NOT WRITTEN: %r' % missing)
