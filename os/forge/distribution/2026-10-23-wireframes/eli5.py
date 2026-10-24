"""One wireframe per venture in os/forge/ventures/registry.json (28), explained so a five-year-old gets it.
Each entry: id (registry id), name, acc, stage (from registry), kid (one-sentence explanation),
who (who it helps), steps (3 short steps), form (desk|phone), ui. The 7 ventures in spec.py reuse their clearest variant.
All data on screen is sample data. Names of real clients are never shown.
"""
from wf import *
from spec import V as CAROUSELS

def reuse(cid, k):
    v = next(x for x in CAROUSELS if x['id'] == cid)['variants'][k]
    return v['form'], v['ui']

def desk(brand, items, a, body, right=''):
    return nav(brand, items, a, right) + f'<div class="body">{body}</div>'

S = tag('SAMPLE', 'warn')
E = []

def add(id, name, acc, stage, kid, who, steps, ui, form=None):
    if isinstance(ui, tuple): form, ui = ui
    E.append(dict(id=id, name=name, acc=acc, stage=stage, kid=kid, who=who, steps=steps, form=form, ui=ui))

add('warrant', 'WARRANT', '#F05252', 'Idea · no product yet',
    'When a bad guy finds a hole in a gadget\'s software, the maker has one day to tell the people in charge. WARRANT helps them find it, fix it and prove it\'s fixed.',
    'Companies that sell gadgets and software in Europe', ['A hole gets found', 'WARRANT checks it and starts the timer', 'The maker fixes it and shows proof'],
    reuse('warrant', 0))

add('holdfast', 'HOLDFAST', '#4FD1C5', 'Idea · nothing built',
    'Starting college can feel lonely. Holdfast puts new students in small groups that check on each other, so nobody quits.',
    'Colleges that want first-year students to stay', ['You join a group of six', 'Every week, everyone checks in', 'If someone is struggling, the group notices'],
    col(H('My pod', '6 first-years · week 4', size=26),
        box(''.join(f'<div class="li"><div><div class="lt">{n}</div><div class="ls">{s}</div></div>{tag(t, k)}</div>' for n, s, t, k in [
            ('Maya', 'checked in · feeling good', 'OK', 'ok'), ('Jordan', 'checked in · midterm stress', 'OK', 'ok'),
            ('Sam', 'no check-in for 9 days', 'REACH OUT', 'warn'), ('You', 'checked in today', 'OK', 'ok')])),
        box('<div class="fl">THIS WEEK\'S QUESTION</div><div class="txt">What\'s one thing that went better than you expected?</div>'),
        btns([('Message Sam', 1), ('Check in', 0)]), gap=12), 'phone')

add('propsignal', 'PROPSIGNAL', '#F59E42', 'Prototype',
    'It\'s like a metal detector for houses that are about to be sold.',
    'House investors and real-estate agents', ['It reads public records', 'It spots houses with trouble signs', 'You get the list before anyone else'],
    reuse('propsignal', 0))

add('wall-street-os', 'WALL STREET OS', '#D9B44A', 'Prototype · never launched',
    'Some business owners are getting ready to sell their company. Wall Street OS finds them, like a treasure map for bankers.',
    'Small investment banks and people buying a business', ['Tell it what kind of company you want', 'It looks for owners who seem ready', 'You get ten good names every Monday'],
    reuse('wallstreet-os', 4))

add('alt-ego', 'ALT. EGO', '#9F7AEA', 'Friends beta',
    'A test that tells you what kind of person you are, then helps you become your best self.',
    'Anyone who wants to know themselves better', ['Answer some questions', 'Meet your type, like the Warrior', 'Get a plan and people who keep you honest'],
    col(H('Your read', 'free · about 10 questions', size=24),
        box('<div class="fl">YOU ARE</div><div class="kv" style="font-size:34px;color:var(--acc)">THE WARRIOR</div><div class="txt">You move forward when others freeze.</div>'),
        box('<div class="fl">YOUR SHADOW</div><div class="lt" style="margin-top:6px">The Destroyer</div><div class="txt">Watch for: mistaking grinding for growth.</div>'),
        box('<div class="fl">WORK YOUR TYPE GETS PULLED TOWARD</div><div class="txt">Execution · Sales · Operations</div>'),
        btns([('Build my plan', 1), ('Did we get you right?', 0)]), gap=12), 'phone')

add('auctus', 'AUCTUS', '#38BDF8', 'Live business',
    'Lots of businesses still do boring jobs by hand. Auctus builds AI helpers that do those jobs for them.',
    'Small and mid-size businesses', ['We find one slow job', 'We build an AI helper for it', 'Your team gets hours back'],
    desk('AUCTUS', ['My helpers', 'Needs my OK', 'Reports'], 0, row(
        col(H('Your AI helpers', 'sample business'),
            lst([('Deposit deadline checker', 'runs every morning at 7', 'RUNNING'), ('Renewal reminder drafts', 'one email per producer', 'RUNNING'),
                 ('Fall visit booking list', 'starts Nov 1', 'BUILDING')])),
        col(H('Needs your OK', '2 waiting'), lst([('3 renewal emails drafted', 'nothing sends without you', 'REVIEW'), ('New helper idea: invoice follow-ups', 'from your last call', 'IDEA')]),
            btns([('Review drafts', 1)])), w=[1.2, 1])), 'desk')

add('keel', 'KEEL', '#2DD4BF', 'Idea · nothing built',
    'It\'s like a helper who reads your email and calendar and says: here\'s what to do, just say yes.',
    'Busy founders and bosses', ['Keel reads what\'s coming', 'It writes the answer for you', 'You tap yes, and it\'s done'],
    reuse('keel', 0))

add('tempo', 'TEMPO', '#FB7185', 'Prototype',
    'Selling a house takes lots of days. Tempo finds the wasted days and takes them out, so deals finish faster.',
    'Real-estate offices', ['It times every step of a sale', 'It finds days where nothing happened', 'It shows how to cut them'],
    desk('TEMPO', ['Deals', 'Timeline', 'Fixes'], 1, col(
        row(H('Offer to closing · one deal', 'sample timeline'), S, w=[4, 1]),
        box(''.join(f'<div class="blk {c}"><span>{t}</span><b>{d}</b></div>' for t, d, c in [
            ('Offer accepted', 'day 0', ''), ('Waiting for attorney review', '6 days · could be 3', 'warn'), ('Inspection', 'day 9', ''),
            ('Waiting for appraisal to be ordered', '5 days · could be 1', 'warn'), ('Appraisal', 'day 21', ''), ('Closing', 'day 42', 'acc')])),
        banner('Two waits could be shorter. Tempo drafts the nudge for each one.'))), 'desk')

add('rate-exposure', 'RATE EXPOSURE', '#60A5FA', 'Prototype',
    'If a company borrowed money, it pays more when interest rates go up. This shows how much more for each thing the Fed might do.',
    'Companies with loans, and the people who advise them', ['Upload the list of loans', 'Pick what the Fed might do', 'See the extra cost in dollars'],
    desk('RATE EXPOSURE', ['Loans', 'Scenarios', 'Report'], 1, col(
        row(H('What each Fed move costs you', 'per year · sample company'), S, w=[4, 1]),
        table(['If the Fed...', 'Rate change', 'Extra interest / year'], [('cuts a lot', '-0.50%', '-$62,000'), ('cuts a little', '-0.25%', '-$31,000'),
                                                                    ('does nothing', '0', '$0'), ('raises a little', '+0.25%', '+$31,000'), ('raises a lot', '+0.50%', '+$62,000')], hl=3),
        banner('Floating-rate loans move. Fixed-rate loans don\'t. The report shows which is which.'))), 'desk')

add('trading-floor', 'TRADING FLOOR', '#22D3EE', 'Prototype',
    'A video game for practicing being a trader, with fake money and real market moves.',
    'Students who want a trading job', ['Pick a role: market maker or trader', 'Buy and sell against the game', 'Get a score on how you did'],
    desk('TRADING FLOOR', ['Desk', 'Order book', 'Score'], 1, row(
        col(H('Order book', 'practice market · sample'),
            table(['Buy size', 'Price', 'Sell size'], [('', '100.04', '300'), ('', '100.03', '500'), ('', '100.02', '200'), ('400', '100.00', ''), ('700', '99.99', ''), ('250', '99.98', '')], hl=3)),
        col(kpis([('Your P&L', '+$1,240'), ('Inventory', '-200')]), btns([('Buy', 1), ('Sell', 0)]),
            box('<div class="fl">COACH</div><div class="txt">You\'re short 200. The price is rising. Do you want to buy some back?</div>')), w=[1, 1])), 'desk')

add('fomc-engine', 'FOMC ENGINE', '#A3E635', 'Building',
    'The Fed decides if borrowing money gets cheaper or more expensive. This guesses what it will do next and keeps score of how often it was right.',
    'People who study markets', ['It looks at 36 years of Fed decisions', 'It gives odds for the next meeting', 'It keeps a scorecard, wins and losses'],
    desk('FOMC ENGINE', ['Next meeting', 'Drivers', 'Scorecard'], 0, row(
        col(H('Next Fed meeting', 'odds · sample'),
            box(''.join(f'<div class="hb"><span>{t}</span><div><i style="width:{v}%"></i></div><b>{v}%</b></div>' for t, v in [('Raise', 17), ('Hold', 78), ('Cut', 5)])),
            box('<div class="fl">BIGGEST REASON</div><div class="txt">Prices are still rising faster than the Fed wants.</div>')),
        col(H('Scorecard', 'every meeting, counted'), box('<div class="fl">THE TEST</div><div class="txt">Every guess is checked against the market\'s own odds. Losses stay on the board.</div>'),
            chart('line', h=150, seed=6)), w=[1.1, 1])), 'desk')

add('interview-desk', 'INTERVIEW DESK', '#F472B6', 'Prototype',
    'Practice for a bank job interview with a coach that asks hard questions and grades your answers.',
    'Students going for jobs in banking and trading', ['The coach asks a real interview question', 'You answer out loud or by typing', 'It grades what you said and how you said it'],
    col(H('Mock interview', 'question 3 of 8', size=24),
        bubble('Walk me through a DCF.'),
        bubble('You project the cash flows, discount them back at the cost of capital, add a terminal value...', me=True),
        box('<div class="fl">GRADE</div>' + ''.join(f'<div class="hb"><span>{t}</span><div><i style="width:{v*10}%"></i></div><b>{v}/10</b></div>' for t, v in [('Correct', 7), ('Clear', 6)])),
        box('<div class="fl">FIX</div><div class="txt">Say why you discount before you say how.</div>'), gap=12), 'phone')

add('sales-trainer', 'SALES TRAINER', '#FBBF24', 'Prototype',
    'Practice phone calls with a pretend customer who is grumpy, so the real calls feel easy.',
    'Anyone who sells on the phone', ['Call a pretend customer', 'They push back like real people do', 'You get a score and one thing to fix'],
    col(H('Practice call', 'pretend office manager · 1:42', size=24),
        bubble('He\'s in a meeting. Can you just send an email?'),
        bubble('Sure, I can do that.', me=True),
        box('<div class="fl">SCORE</div><div class="txt">Asked a question: yes<br>Named a day and time: no<br>Gave up on "send an email": yes</div>'),
        box('<div class="fl">TRY THIS</div><div class="txt">"Happy to. Is Friday at 2 or Saturday at 10 better for a quick call?"</div>'), gap=12), 'phone')

add('students-as-stocks', 'STUDENT AS A STOCK', '#34D399', 'Prototype',
    'Like a baseball card for a student that shows how much they could grow, so people can help pay for their future.',
    'Students, schools and people who want to back them', ['A student builds their card', 'It shows their skills and growth', 'Backers can help pay for school'],
    col(H('Student card', 'sample student', size=24),
        box('<div class="fl">POTENTIAL SCORE</div><div class="kv" style="color:var(--acc)">78</div><div class="kd">up 6 this semester</div>'),
        chart('line', h=120, seed=1, k=12),
        lst([('Grades', 'rising 3 terms in a row', 'UP'), ('Skills', 'Python, modeling', ''), ('Major', 'Math & finance', '')]),
        btns([('Back this student', 1)]), gap=12), 'phone')

add('autism-dating-app', 'AUTISM DATING APP', '#F9A8D4', 'Idea · nothing built',
    'A dating app made for autistic adults, with clear profiles, calm messages and matches nearby.',
    'Autistic adults looking for a partner', ['You say how you like to talk', 'It matches you with people nearby', 'You message or call when you\'re ready'],
    col(H('Alex, 27', '12 miles away · sample', size=26),
        box('<div class="ph1" style="height:150px">PHOTO</div>', cls='flush'),
        box('<div class="fl">HOW I TALK</div><div class="txt">Direct. Text first, then a call. I like plans made ahead.</div>'),
        chips(['Trains', 'Board games', 'Cooking', 'Quiet cafés'], on=(0, 1)),
        btns([('Say hi', 1), ('Not now', 0)]),
        box('<span class="fl">Use a token to match outside your state</span>', cls='bare'), gap=10), 'phone')

add('friday', 'FRIDAY', '#E879F9', 'Prototype',
    'A helper that listens to your meeting and puts the answer on your screen in under a second.',
    'People in sales calls and interviews', ['It listens to both sides of the call', 'It figures out what was just asked', 'It shows you a short answer'],
    desk('FRIDAY', ['Live', 'Notes', 'After'], 0, row(
        box('<div class="ph1" style="height:330px">VIDEO CALL</div>', cls='flush'),
        col(box('<div class="fl">THEY ASKED</div><div class="txt">"How is this different from what we use now?"</div>'),
            box('<div class="fl">SAY</div><div class="txt">You keep your tools. We only add the step that\'s done by hand today.</div>'),
            box('<span class="fl">Check your local recording laws before you use it</span>', cls='bare')), w=[1.3, 1])), 'desk')

add('leadgen-enterprise', 'REV ENGINE', '#A78BFA', 'Prototype · demo data',
    'A phone book where every number is checked, so when you call, the boss picks up.',
    'Businesses that sell by phone or email', ['Pick who you want to reach', 'It finds the boss and checks the number', 'You only pay for the good ones'],
    reuse('rev-engine', 3))

add('listing-ai', 'LISTINGAI', '#FDBA74', 'Prototype',
    'Tell it about a house, and it writes the ad, the social posts and the emails for you.',
    'Real-estate offices', ['Type in the house details', 'Press one button', 'Get the ad, posts and emails'],
    desk('LISTINGAI', ['New listing', 'Drafts', 'Brand'], 0, row(
        col(H('The house', 'sample'), field('Beds / baths', '3 / 2'), field('Best features', 'new kitchen, big yard, near the train'), btns([('Write everything', 1)])),
        col(chips(['Listing ad', 'Instagram', 'Buyer email', 'Lead reply'], on=(0,)),
            box('<div class="fl">LISTING AD</div><div class="txt">Sunny 3-bed with a brand-new kitchen and a yard big enough for weekend cookouts, a short walk to the train...</div>'),
            btns([('Approve', 1), ('Make it shorter', 0)])), w=[1, 1.3])), 'desk')

add('re-lead-ai', 'RE-LEAD AI', '#FCA5A5', 'Prototype',
    'When someone asks about a house online at midnight, it answers right away, so the agent doesn\'t lose them.',
    'Real-estate agents', ['Someone asks about a house', 'It answers in seconds and asks a few questions', 'The agent gets a ready buyer'],
    col(H('New lead', 'website · 11:48 pm · sample', size=24),
        bubble('Is the house on Oak St still available?'),
        bubble('Yes, it is! Are you hoping to move in the next 3 months, or just looking?', me=True),
        bubble('Next 3 months. We\'re pre-approved.'),
        chips(['Timeline: 3 months', 'Pre-approved', 'Hot lead'], on=(0, 1, 2)),
        btns([('Hand to agent', 1)]), gap=10), 'phone')

add('revive-iq', 'REVIVEIQ', '#C4B5FD', 'Prototype',
    'Agents have lists of old customers who went quiet. ReviveIQ writes friendly notes to wake them back up.',
    'Real-estate agents', ['Upload your old contact list', 'It writes a personal note for each person', 'You check them and press send'],
    desk('REVIVEIQ', ['Upload', 'Notes', 'Replies'], 1, row(
        lst([('Dana R.', 'looked at condos in 2024', 'DRAFT'), ('Chris P.', 'asked about selling, 2023', 'DRAFT'), ('Sam T.', 'went quiet after showing', 'DRAFT')], hl=0),
        col(H('Note to Dana', 'sample'), box('<div class="txt">Hi Dana, you were looking at condos near the park last year. Two just came up in that building. Want the details?</div>'),
            btns([('Approve', 1), ('Edit', 0)])), w=[1, 1.3])), 'desk')

add('list-iq', 'LISTIQ', '#FDE047', 'Prototype',
    'It figures out what a house is worth by comparing it to houses nearby, in 5 minutes instead of 3 hours.',
    'Real-estate agents getting ready to list a home', ['Type in the address', 'It finds similar houses that sold', 'You get a price and a ready presentation'],
    desk('LISTIQ', ['Comps', 'Price', 'Presentation'], 0, row(
        col(H('Similar homes that sold', 'sample'),
            table(['Address', 'Beds', 'Sold for'], [('14 Elm St', '3', '$512,000'), ('9 Birch Ave', '3', '$498,000'), ('22 Cedar Ln', '4', '$545,000')])),
        col(kpis([('Suggested price', '$505k-$520k')]), box('<div class="fl">WHY</div><div class="txt">Same size as Elm St. Smaller yard than Cedar Ln.</div>'),
            btns([('Make presentation', 1)])), w=[1.3, 1])), 'desk')

add('lease-reader', 'LEASE READER', '#93C5FD', 'Prototype',
    'Leases are long and boring. Lease Reader reads them and pulls out the important parts: rent, dates and rules.',
    'Small landlords and businesses that rent space', ['Upload the lease', 'It reads every page', 'You get the key facts on one card'],
    desk('LEASE READER', ['Upload', 'Key terms', 'Export'], 1, row(
        box('<div class="fl">LEASE.PDF · 48 PAGES</div>' + ''.join('<div class="gb" style="width:%d%%"></div>' % w for w in (95, 88, 92, 70, 96, 85, 90, 60, 93, 80, 87)), cls=''),
        col(field('Monthly rent', '$8,400, goes up 3% a year'), field('Lease ends', 'March 31, 2030'), field('Can they leave early?', 'Yes, after year 3, with 6 months notice'),
            field('Who fixes the roof?', 'Landlord')), w=[1, 1.2])), 'desk')

add('lease-concession-optimizer', 'LEASE CONCESSION OPTIMIZER', '#5EEAD4', 'Prototype',
    'Helps an office building owner pick what deal to offer a new renter, like free months or new paint, and shows three choices with prices.',
    'Owners of office buildings', ['Enter the building and the renter', 'It compares three deal options', 'You pick one and get talking points'],
    desk('LEASE CONCESSION OPTIMIZER', ['Space', 'Options', 'Negotiate'], 1, col(
        H('Three deals for Suite 400', 'sample'),
        row(*[box(f'<div class="fl">{t}</div><div class="kv" style="font-size:26px">{v}</div><div class="txt">{d}</div>') for t, v, d in [
            ('OPTION A', '4 free months', 'Fastest to sign'), ('OPTION B', '$60/sq ft build-out', 'Best for a 10-year lease'), ('OPTION C', '2 free months + paint', 'Keeps the most money')]]),
        banner('Talking point: start with Option C. Offer B only if they ask for a longer lease.'))), 'desk')

add('psie-corcoran', 'SELLER INTELLIGENCE ENGINE', '#FDA4AF', 'Prototype',
    'It guesses which homeowners might sell soon and says why, so an agent knows who to call first.',
    'Real-estate agents and brokerages', ['It looks at public information', 'It gives every home a "might sell" score', 'You call the top ones with a reason'],
    desk('SELLER INTELLIGENCE ENGINE', ['Ranked', 'Map', 'Outreach'], 0, col(
        row(H('Most likely to sell', 'sample neighborhood'), S, w=[4, 1]),
        table(['Home', 'Score', 'Why', 'What to say'], [('18 Maple Ct', '91', 'owned 22 yrs · kids moved out', 'Downsizing options'),
                                                     ('7 Ridge Rd', '84', 'second home · rent went up', 'Market check'),
                                                     ('40 Pine St', '77', 'new job far away', 'Fast, simple sale')], hl=0))), 'desk')

add('solar-lead-agent', 'COMMERCIAL SOLAR LEAD AGENT', '#FACC15', 'Prototype',
    'It looks at roofs from space, finds ones that are great for solar panels and helps you reach the owner.',
    'Companies that install solar on businesses', ['It scans roofs in pictures from space', 'It measures how many panels fit', 'It writes to the owner and follows up'],
    desk('COMMERCIAL SOLAR LEAD AGENT', ['Map', 'Roofs', 'Outreach'], 1, row(
        box('<div class="map" style="height:330px;display:grid;place-items:center"><div style="width:62%;height:56%;border:3px solid var(--acc);background:repeating-linear-gradient(90deg,color-mix(in srgb,var(--acc) 35%,transparent) 0 22px,transparent 22px 28px)"></div></div>', cls='flush'),
        col(H('Warehouse roof', 'sample'), kpis([('Fits', '420 panels'), ('Size', '170 kW')]), btns([('Write to owner', 1)])), w=[1.3, 1])), 'desk')

add('drone-compliance', 'DRONE COMPLIANCE', '#BEF264', 'Parked · council voted no',
    'Drone makers can win more government work if their parts are made in America. This proves where every part came from.',
    'Companies that build drones in the US', ['List every part in the drone', 'It finds proof of where each was made', 'It packs the proof into one folder'],
    desk('DRONE COMPLIANCE', ['Parts', 'Proof', 'Pack'], 0, col(
        row(H('Parts list · sample drone'), S, w=[4, 1]),
        table(['Part', 'Made in', 'Proof'], [('Frame', 'USA', tag('FOUND', 'ok')), ('Motors', 'USA', tag('FOUND', 'ok')),
                                            ('Camera', 'unknown', tag('MISSING', 'warn')), ('Battery', 'USA', tag('FOUND', 'ok'))]),
        row(gauge('Proof pack', .75, note='3 of 4 parts proven'), btns([('Ask supplier', 1)])))), 'desk')

add('ai-trading-firm', 'THE LAB', '#6CA8FF', 'Parked · paper only',
    'A notebook where you write your trading rules before you play, so you can\'t cheat later.',
    'People who test trading ideas', ['Write the rule down and lock it', 'Test it with fake money every day', 'Keep a record nobody can change'],
    reuse('lab', 3))

add('defense-intel', 'MUSTER', '#A3C644', 'Prototype',
    'A scoreboard that shows which companies the military actually paid.',
    'People who invest in defense companies', ['The government posts who got paid', 'MUSTER matches each payment to a company', 'You see who\'s winning real money'],
    reuse('muster', 0))
