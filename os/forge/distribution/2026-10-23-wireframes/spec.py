"""Seven ventures x five wireframe variants. Sample data is labeled on every slide.
Real figures used: MUSTER GD $8.7B / $2.8B (founder-launch/checks/recheck_gd.json, window 04-12..07-10);
WARRANT CRA Art. 14 clocks 24h / 72h / 14d. Everything else is illustrative.
"""
from wf import *

S = tag('SAMPLE DATA', 'warn')

def desk(brand, items, a, body, right=''):
    return nav(brand, items, a, right) + f'<div class="body">{body}</div>'

V = []

# ---------------------------------------------------------------- KEEL
V.append(dict(
    id='keel', name='KEEL', acc='#2DD4BF',
    kicker='AI EXECUTIVE ASSISTANT',
    tagline='Push, never prompt.',
    problem='Every assistant waits for you to ask. Keel comes to you with the decision already drafted. You tap approve. Nothing moves without you.',
    stage='Concept. Nothing built.',
    ask='Comment the number. If you run a calendar that runs you, DM me "keel".',
    fine='',
    variants=[
        dict(title='The 7 a.m. push', form='phone', line='Three decisions on your lock screen. Each one already drafted.',
             notes=['Arrives at 7:00. You never open an app.', 'Every item is a finished draft, not a reminder.', 'Nothing sends until you tap.'],
             ui=col(H('Today', '3 things need you', size=30),
                    push('KEEL', 'Reply to the intro from Dana', 'Draft ready: accepts, offers Thu 2pm or Fri 10am.', [('Approve', 1), ('Edit', 0)], n=2),
                    push('KEEL', 'Thu 2pm clashes with your flight', 'Move the 1:1 to Wed 4pm? Both calendars are open.', [('Move it', 1), ('Leave', 0)]),
                    push('KEEL', 'Invoice 1042 is 12 days late', 'Polite nudge drafted to the client\'s AP inbox.', [('Send nudge', 1), ('Skip', 0)], n=3),
                    gap=12)),
        dict(title='The approval queue', form='desk', line='One inbox for everything Keel wants to do. Approve, edit or kill.',
             notes=['Every pending action, sorted by deadline.', 'See exactly what will go out, word for word.', 'Approval is the only button that acts.'],
             ui=desk('KEEL', ['Queue', 'Day', 'Ledger', 'Rules'], 0, row(
                 lst([('Reply: Dana / intro', 'Email · due today', 'EMAIL'), ('Move 1:1 to Wed 4pm', 'Calendar · conflict', 'CAL'),
                      ('Nudge invoice 1042', 'Email · 12 days late', 'AR'), ('Decline vendor demo', 'Email · low priority', 'EMAIL'),
                      ('Book dentist recall', 'Calendar · 6 mo due', 'CAL')], n=1, hl=0),
                 col(H('Reply to Dana', 'drafted 6:58 · your tone, from 40 sent emails'),
                     box('<div class="txt">Dana, thanks for the intro to Marcus. Happy to talk. Thursday at 2 or Friday at 10 both work on my end. Kenneth</div>', n=2),
                     btns([('Approve and send', 1), ('Edit', 0), ('Kill', 0)], n=3)),
                 w=[1, 1.35]), '5 waiting')),
        dict(title='The day map', form='desk', line='Your day, scored by what it costs you. Keel proposes the cuts.',
             notes=['Each block shows its attention cost.', 'Keel flags what to decline, shorten or hand off.', 'One tap applies the whole plan.'],
             ui=desk('KEEL', ['Queue', 'Day', 'Ledger', 'Rules'], 1, row(
                 box(''.join(f'<div class="blk {c}"><span>{t}</span><b>{m}</b></div>' for t, m, c in [
                     ('8:00 Deep work', 'protected', 'acc'), ('10:00 Vendor demo', 'decline?', 'warn'), ('11:00 Team standup', '15 min', ''),
                     ('12:30 Lunch', '', ''), ('2:00 Investor call', 'prep drafted', 'acc'), ('3:30 Weekly sync', 'shorten to 25?', 'warn'),
                     ('5:00 Training', 'protected', 'acc')]), n=1),
                 col(H('Proposed changes', '3 moves free up 85 minutes'),
                     lst([('Decline vendor demo', 'send polite no, offer a recording', 'SAVE 60'), ('Shorten weekly sync', 'agenda has 2 items', 'SAVE 25'),
                          ('Prep brief for investor call', 'their last 3 posts + your notes', 'READY')], n=2),
                     btns([('Apply all', 1), ('Pick', 0)], n=3)), w=[1, 1.1]), 'Thu')),
        dict(title='Text it like a person', form='phone', line='Keel texts you like a chief of staff would. Short, with the answer attached.',
             notes=['It starts the thread, not you.', 'It shows the work it already did.', 'You reply with one word.'],
             ui=col(H('Keel', 'chief of staff', size=26),
                    bubble('Dana wants the deck by Friday. I pulled last month\'s version, updated the numbers tab, and blocked 2 hours Thursday to review.', n=1),
                    bubble('Draft reply: "Friday works, you\'ll have it by noon." Send?', n=2),
                    bubble('yes', me=True, n=3),
                    bubble('Sent. Thursday block is on your calendar.'),
                    box('<span class="q">Message</span>', cls='search'), gap=12)),
        dict(title='The weekly ledger', form='desk', line='Every Friday: what Keel handled, what you approved, what it got wrong.',
             notes=['A receipt for the week, not a vibe.', 'Every miss logged so it learns your rules.', 'Your rules, editable in plain English.'],
             ui=desk('KEEL', ['Queue', 'Day', 'Ledger', 'Rules'], 2, col(
                 row(H('Week of Oct 19', 'sample week'), S, w=[4, 1]),
                 kpis([('Drafted', '41'), ('You approved', '33'), ('You edited', '6'), ('You killed', '2', 'logged as misses')], n=1),
                 row(lst([('Killed: reply to recruiter', 'too eager. rule added', 'MISS'), ('Edited: board update', 'cut 2 paragraphs', 'EDIT')], n=2),
                     box('<div class="fl">RULES</div><div class="txt">Never accept meetings before 9.<br>Recruiters get a reply in 48h, not same day.<br>Anything over $500 asks twice.</div>', n=3),
                     w=[1, 1])), 'Fri')),
    ]))

# ---------------------------------------------------------------- MUSTER
GD = [('Jul 10', 'GD', 'Electric Boat Corp', 'Navy', '$—', 'parent map'), ('Jul 09', 'HII', 'Newport News Shipbuilding', 'Navy', '$—', 'parent map'),
      ('Jul 09', 'LMT', 'Lockheed Martin Corp', 'Air Force', '$—', 'name'), ('Jul 08', 'RTX', 'Raytheon Co', 'Army', '$—', 'parent map'),
      ('Jul 08', 'NOC', 'Northrop Grumman Systems', 'Air Force', '$—', 'parent map'), ('Jul 07', 'LDOS', 'Leidos Inc', 'DISA', '$—', 'name')]
V.append(dict(
    id='muster', name='MUSTER', acc='#A3C644',
    kicker='DEFENSE CONTRACT INTELLIGENCE',
    tagline='Who got paid.',
    problem='Headlines report contract ceilings. The cash lands under subsidiary names with no ticker attached. MUSTER maps every DoD obligation to the public company it moves.',
    stage='Prototype on public data.',
    ask='Comment the number. Weekly tape: "MUSTER weekly tape" link in bio.',
    fine='Not investment advice. Public data runs about 90 days behind.',
    variants=[
        dict(title='The daily tape', form='desk', line='Every obligation, resolved to a ticker, with the source of every match.',
             notes=['Every obligation, with the ticker it moves.', 'How each match was made, so you can check it.', 'Every row links to the award itself.'],
             ui=desk('MUSTER', ['Tape', 'Tickers', 'Resolver', 'Alerts'], 0, col(
                 row(H('Tape · as of Jul 10, 2026', 'DoD obligations, usaspending.gov'), S, w=[4, 1]),
                 table(['Date', 'Ticker', 'Awardee (as filed)', 'Agency', 'Obligated', 'Match'],
                       [(d, f'<b class="acc">{t}</b>', a, g, o, tag(m)) for d, t, a, g, o, m in GD], n=1, hl=0),
                 row(box('<span class="fl">match = legal name or parent map</span>', n=2, cls='bare'), box('<span class="fl">every row links to the award</span>', n=3, cls='bare'))))),
        dict(title='The ticker page', form='desk', line='One company, two honest numbers: with and without the subsidiaries.',
             notes=['Same company, same 90 days, two totals.', 'Every entity that rolled up, listed.', 'Trend across 7 / 30 / 90 days.'],
             ui=desk('MUSTER', ['Tape', 'Tickers', 'Resolver', 'Alerts'], 1, col(
                 H('GD · General Dynamics', 'Apr 12 to Jul 10, 2026 · usaspending.gov', size=28),
                 row(kpis([('All entities', '$8.7B', 'shipyards included'), ('Name match only', '$2.8B', '"General Dynamics" in the name')], n=1),
                     chart('bar', h=150, label='obligations by week', seed=1, k=13, mark=9), w=[1.1, 1]),
                 tree([(0, 'General Dynamics Corp', 'GD'), (1, 'Electric Boat Corp', 'SUB'), (1, 'Bath Iron Works', 'SUB'),
                       (1, 'National Steel & Shipbuilding (NASSCO)', 'SUB'), (1, 'General Dynamics Land Systems', 'NAME')], n=2),
                 chips(['7D', '30D', '90D'], on=(2,), n=3)))),
        dict(title='The resolver', form='desk', line='Why a contract counts for a ticker. Every link shown, every guess flagged.',
             notes=['Search any awardee name.', 'The chain from legal entity to parent.', 'Confidence and source on every hop.'],
             ui=desk('MUSTER', ['Tape', 'Tickers', 'Resolver', 'Alerts'], 2, col(
                 search('Electric Boat', n=1),
                 tree([(0, 'ELECTRIC BOAT CORPORATION  (UEI on file)', 'AWARDEE'), (1, 'General Dynamics Marine Systems', 'SEGMENT'),
                       (2, 'General Dynamics Corp', 'PARENT'), (3, 'NYSE: GD', 'TICKER')], n=2),
                 table(['Hop', 'Evidence', 'Confidence'], [('Awardee → segment', '10-K subsidiary list', tag('HIGH', 'ok')),
                                                          ('Segment → parent', 'SAM.gov parent UEI', tag('HIGH', 'ok')),
                                                          ('JV split (if any)', 'not applicable', tag('N/A'))], n=3)))),
        dict(title='The weekly email', form='phone', line='The ten biggest moves of the week, in your inbox Monday at 6.',
             notes=['Free. One email a week.', 'Ranked by obligated dollars, not ceilings.', 'Tap through to the award itself.'],
             ui=col(email('MUSTER', 'Weekly tape: top 10 moves', n=1),
                    H('This week', 'sample layout', size=24),
                    lst([('1  GD', 'Electric Boat · Navy', '+$—'), ('2  HII', 'Newport News · Navy', '+$—'), ('3  LMT', 'Lockheed Martin · USAF', '+$—'),
                         ('4  RTX', 'Raytheon · Army', '+$—'), ('5  NOC', 'Northrop Grumman · USAF', '+$—')], n=2),
                    btns([('Open the full tape', 1)], n=3), gap=12)),
        dict(title='The watchlist alert', form='phone', line='Pick your tickers. Get pinged when real money lands, not when a ceiling is announced.',
             notes=['Your tickers, your threshold.', 'Obligations only. Ceilings are filtered out.', 'Mapped through subsidiaries.'],
             ui=col(H('Watchlist', '4 tickers · over $100M', size=26),
                    chips(['GD', 'HII', 'LDOS', 'KTOS', '+ add'], on=(0, 1, 2, 3), n=1),
                    push('MUSTER', 'HII · obligation over $100M', 'Newport News Shipbuilding, Navy. Mapped via parent. Ceiling excluded.', [('View award', 1)], n=2, time='6:14'),
                    push('MUSTER', 'GD · obligation over $100M', 'Electric Boat Corp, Navy. Counted in "all entities".', [('View award', 1)], n=3, time='Mon'),
                    gap=12)),
    ]))

# ---------------------------------------------------------------- WARRANT
V.append(dict(
    id='warrant', name='WARRANT', acc='#F05252',
    kicker='AI SECURITY OPS · EU CYBER RESILIENCE ACT',
    tagline='24 hours to warn. 14 days to prove it\'s fixed.',
    problem='Since 11 September 2026, makers selling software into the EU owe an early warning within 24 hours of an actively exploited bug. Tools track the clock. Someone still has to beat it.',
    stage='Concept. No customers, no product code.',
    ask='Comment the number. "WARRANT: get notified" link in bio.',
    fine='Not legal advice. Your representatives file every report.',
    variants=[
        dict(title='The clock', form='desk', line='One case, three deadlines, four steps. You always know which one is next.',
             notes=['The three Article 14 clocks, live.', 'Triage, warn, fix, prove.', 'The one next action, in plain words.'],
             ui=desk('WARRANT', ['Cases', 'Products', 'Components', 'Reports'], 0, col(
                 row(H('Case 0007 · sample', 'Gateway X200 firmware 3.2.1 · component: example-lib'), S, w=[4, 1]),
                 row(timer('EARLY WARNING', '18:42:10', 'running · 24h', n=1), timer('NOTIFICATION', '66:42:10', 'running · 72h'),
                     timer('FINAL REPORT', '—', 'starts when a fix exists')),
                 steps(['Triage', 'Warn', 'Fix', 'Prove'], 1, n=2),
                 banner('Next: your representative reviews the drafted early warning and files it. WARRANT never files.', n=3)))),
        dict(title='The triage call', form='desk', line='AI checks the evidence and drafts the call. A person confirms it.',
             notes=['Is it actually being exploited?', 'Is it actually in the build you shipped?', 'A drafted verdict. A human decides.'],
             ui=desk('WARRANT', ['Cases', 'Products', 'Components', 'Reports'], 0, row(
                 col(H('New vulnerability · sample'),
                     field('Exploitation evidence', 'Listed in a known-exploited catalog', n=1, ok=True),
                     field('In shipped build?', 'example-lib 1.4.2 found in firmware 3.2.1', n=2, ok=True),
                     field('Reachable?', 'used by the update service, exposed on LAN', ok=False)),
                 col(box('<div class="fl">DRAFTED CALL</div><div class="txt">Likely actively exploited and present in Gateway X200 3.2.1. Recommend starting the 24-hour early warning.</div>', n=3),
                     btns([('Confirm', 1), ('Reject with reason', 0)]),
                     bars(3)), w=[1.2, 1]))),
        dict(title='The early-warning draft', form='desk', line='The report your representative files, already filled in for review.',
             notes=['Every field pre-filled from the case.', 'Gaps flagged, not guessed.', 'Your named rep files it themselves.'],
             ui=desk('WARRANT', ['Cases', 'Products', 'Components', 'Reports'], 3, row(
                 col(H('Early warning · draft', 'for review by your named representative'),
                     field('Product', 'Gateway X200', n=1), field('Vulnerability', 'example-lib remote code execution'),
                     field('Member states where sold', 'needs your input', n=2, ok=False), field('Mitigation available?', 'Not yet')),
                 col(banner('WARRANT never files on your behalf. Copy, review, and submit through the official platform.', n=3),
                     btns([('Copy fields', 1), ('Export PDF', 0)]), bars(4)), w=[1.3, 1]))),
        dict(title='The proof pack', form='desk', line='Day 14: the fix, the tests, and the evidence that it\'s closed. One folder.',
             notes=['The fix, linked to the commit.', 'Regression tests that ran against your product.', 'One export for the final report.'],
             ui=desk('WARRANT', ['Cases', 'Products', 'Components', 'Reports'], 3, col(
                 H('Final report pack · Case 0007', 'sample'),
                 lst([('Fix: example-lib 1.4.3 in firmware 3.2.2', 'commit linked · build reproducible', 'DONE'),
                      ('Regression suite: 212 checks', 'ran against the shipped config', 'PASS'),
                      ('Exploit check: original proof of concept', 'no longer reproduces', 'CLOSED'),
                      ('Customer advisory', 'draft ready for review', 'REVIEW')], n=1),
                 row(gauge('Pack completeness', .75, n=2, note='3 of 4 items done'), btns([('Export pack', 1)], n=3))))),
        dict(title='The on-call page', form='phone', line='A match comes in at 2 a.m. You get the evidence, not just the alarm.',
             notes=['Only matches against what you ship.', 'Triage already drafted when you open it.', 'One tap to start the case.'],
             ui=col(H('WARRANT', 'on call', size=26),
                    push('WARRANT', 'Possible match: example-lib', 'Found in Gateway X200 firmware 3.2.1. Exploitation evidence attached. Triage drafted.', [('Review triage', 1), ('Snooze 15m', 0)], n=1, time='2:07'),
                    box('<div class="fl">WHAT WE CHECKED</div><div class="txt">Known-exploited catalog: listed<br>Your SBOM: present<br>Reachable: needs a person</div>', n=2),
                    btns([('Start case', 1)], n=3), gap=12)),
    ]))

# ---------------------------------------------------------------- TRADING LAB
V.append(dict(
    id='lab', name='THE LAB', acc='#6CA8FF',
    kicker='AI-NATIVE TRADING RESEARCH',
    tagline='Rules first. Data second. Every trade on the record.',
    problem='Most backtests are tuned until they look good. This lab writes the rules down before seeing the data, then keeps a forward record nobody can edit. Built for my own research first.',
    stage='Research lab. Paper only. No outside capital.',
    ask='Comment the number. Would you run your own research in something like this?',
    fine='Not investment advice. Not an offer. Paper trading only.',
    variants=[
        dict(title='The pre-registration', form='desk', line='Write the rule, lock it, then run it. Change the rule and it counts as a new trial.',
             notes=['Each trial locked with a date before the data is seen.', 'Every trial counts, including the failures.', 'Edits create a new trial, never overwrite.'],
             ui=desk('LAB', ['Trials', 'Ledger', 'Regimes', 'News'], 0, col(
                 row(H('Trials', 'locked before data'), S, w=[4, 1]),
                 table(['Trial', 'Rule (summary)', 'Locked', 'Status'],
                       [('T1', 'Trend, 12-month lookback', 'Oct 09', tag('PAPER', 'ok')), ('T2', 'Rates carry, curve slope', 'Oct 09', tag('REJECTED')),
                        ('T3', 'Trend + volatility target', 'Oct 09', tag('REJECTED')), ('T4', 'Uncertainty premium', 'Oct 09', tag('REJECTED')),
                        ('T5', 'News regime filter', 'Oct 09', tag('FORWARD ONLY', 'warn'))], n=1, hl=0),
                 row(box('<span class="fl">trial count is part of every result</span>', n=2, cls='bare'), btns([('New trial', 1)], n=3))))),
        dict(title='The paper ledger', form='desk', line='A hash-chained record. Every entry seals the one before it. No silent edits.',
             notes=['Append-only. Nothing gets deleted.', 'Each row carries the hash of the last.', 'Anyone can verify the chain.'],
             ui=desk('LAB', ['Trials', 'Ledger', 'Regimes', 'News'], 1, col(
                 row(H('Paper ledger', 'forward record'), S, w=[4, 1]),
                 table(['Date', 'Trial', 'Signal', 'Hash', 'Prev'],
                       [('Oct 22', 'T1', 'hold', 'a3f9…', '7c21…'), ('Oct 21', 'T1', 'hold', '7c21…', 'e08d…'),
                        ('Oct 20', 'T1', 'rebalance', 'e08d…', '19b4…'), ('Oct 19', 'T1', 'hold', '19b4…', 'c55a…')], n=1, hl=0, acc_col=3),
                 row(btns([('Verify chain', 1)], n=3), box('<span class="fl">chain intact · 14 entries</span>', n=2, cls='bare'))))),
        dict(title='The regime board', form='desk', line='Where each premium stands today: trend, carry, uncertainty.',
             notes=['One gauge per documented premium.', 'Plain-language read, no forecast.', 'History shows when the regime flipped.'],
             ui=desk('LAB', ['Trials', 'Ledger', 'Regimes', 'News'], 2, col(
                 row(H('Regimes', 'today'), S, w=[4, 1]),
                 row(gauge('TREND', .68, n=1, note='trending'), gauge('RATES CARRY', .41, note='flat curve'), gauge('UNCERTAINTY', .77, note='elevated')),
                 chart('line', h=210, label='trend regime, 24 months', seed=2, mark=17, n=3),
                 banner('Read: trend signals are on. Carry is weak. This is a description, not a forecast.', n=2)))),
        dict(title='The after-close card', form='phone', line='One card after the close. The signal, the reason, and who places the order: me.',
             notes=['Shows up after 4:15 ET.', 'The rule that fired, in one line.', 'Signals only. A person places every order.'],
             ui=col(H('After close', 'Oct 22 · sample', size=26),
                    push('LAB', 'T1 · hold', 'Trend rule unchanged. No rebalance. Ledger entry a3f9… sealed.', [('Open ledger', 1)], n=1, time='4:16'),
                    box('<div class="fl">WHY</div><div class="txt">12-month return above the threshold locked on Oct 9. Nothing else moved.</div>', n=2),
                    banner('No broker connection. Signals only.', n=3), gap=12)),
        dict(title='The news archive', form='desk', line='Headlines stored with the time they were seen, so a test can\'t cheat with hindsight.',
             notes=['Timestamped when collected, not when published.', 'Scored the same way every day.', 'The clock started Oct 9. It can\'t be backfilled.'],
             ui=desk('LAB', ['Trials', 'Ledger', 'Regimes', 'News'], 3, col(
                 row(H('News archive', 'point in time'), S, w=[4, 1]),
                 table(['Seen at', 'Source', 'Headline', 'Tone'],
                       [('16:02', 'wire', 'Oil holds above $100 after supply attack', tag('-0.4')), ('14:47', 'wire', 'Fed minutes show split on next move', tag('-0.1')),
                        ('11:20', 'wire', 'Treasury auction demand firm', tag('+0.2')), ('09:05', 'wire', 'Jobs data revised lower', tag('-0.3'))], n=1, hl=0),
                 row(chart('bar', h=120, seed=5, k=20, n=2), banner('Forward only since Oct 9, 2026.', n=3))))),
    ]))

# ---------------------------------------------------------------- PROPSIGNAL
V.append(dict(
    id='propsignal', name='PROPSIGNAL', acc='#F59E42',
    kicker='DISTRESSED-PROPERTY SIGNALS',
    tagline='See the sale before the listing.',
    problem='Pre-foreclosures, tax liens, code violations and vacancies sit in public records months before a house hits the market. PropSignal scores them and drops anything already listed.',
    stage='Prototype. No paying customers yet.',
    ask='Comment the number. Investors and agents: DM me "signal" for a look.',
    fine='',
    variants=[
        dict(title='The signal map', form='desk', line='Your farm area, scored. Hot pins are the owners most likely to sell.',
             notes=['Pins colored by distress score.', 'Already-listed homes are filtered out.', 'Click a pin, get the file.'],
             ui=desk('PROPSIGNAL', ['Map', 'Lists', 'Outreach', 'Alerts'], 0, row(
                 mapbox([(20, 30, 'hot'), (35, 55, ''), (48, 22, 'hot'), (62, 66, ''), (70, 35, 'warm'), (28, 72, 'warm'), (80, 58, ''), (55, 45, 'hot'), (14, 50, '')], n=1, h=470),
                 col(chips(['Pre-foreclosure', 'Tax lien', 'Code', 'Vacant'], on=(0, 1), n=2),
                     banner('Listed homes excluded'),
                     lst([('1234 Sample Ave', 'score 82 · 3 signals', 'HOT'), ('88 Example St', 'score 77 · 2 signals', 'HOT'), ('19 Test Rd', 'score 64', 'WARM')], n=3, hl=0)),
                 w=[1.5, 1]))),
        dict(title='The property file', form='desk', line='Everything public about one property, and why it scored the way it did.',
             notes=['One score, every signal behind it.', 'The date each record was filed.', 'Off-market check, every refresh.'],
             ui=desk('PROPSIGNAL', ['Map', 'Lists', 'Outreach', 'Alerts'], 0, row(
                 col(box('<div class="ph1">PHOTO</div>', cls='flush'), kpis([('Distress score', '82'), ('Owner', 'absentee'), ('Equity est.', 'high')], n=1)),
                 col(H('1234 Sample Ave', 'sample property'),
                     lst([('Lis pendens filed', 'county record · 41 days ago', 'FILED'), ('Property tax delinquent', '2 years', 'LIEN'),
                          ('Code violation: exterior', 'open', 'CODE'), ('Mail returned', 'possible vacancy', 'VACANT')], n=2),
                     field('Listing status', 'not listed for sale or rent', n=3, ok=True)), w=[1, 1.3]))),
        dict(title='The morning list', form='phone', line='New signals in your area, every morning, before anyone else calls.',
             notes=['Only new since yesterday.', 'Sorted by score.', 'Save to a list in one swipe.'],
             ui=col(H('This morning', '12 new signals · sample', size=26),
                    lst([('1234 Sample Ave', 'pre-foreclosure + tax lien', '82'), ('88 Example St', 'tax lien + vacant', '77'),
                         ('402 Mock Blvd', 'code violation', '61'), ('7 Demo Ct', 'probate filing', '58'), ('55 Draft Ln', 'tax lien', '52')], n=1, hl=0),
                    chips(['All', 'Over 70', 'Saved'], on=(1,), n=2),
                    btns([('Save top 3', 1)], n=3), gap=12)),
        dict(title='The score breakdown', form='desk', line='No black box. See how much each signal pushed the score.',
             notes=['Each signal\'s weight, shown.', 'Why this one beat the house next door.', 'Tune weights to your strategy.'],
             ui=desk('PROPSIGNAL', ['Map', 'Lists', 'Outreach', 'Alerts'], 1, row(
                 col(H('Why 82?', '1234 Sample Ave'),
                     box(''.join(f'<div class="hb"><span>{t}</span><div><i style="width:{v}%"></i></div><b>+{v//3}</b></div>' for t, v in
                                 [('Pre-foreclosure', 90), ('Tax delinquency', 66), ('Absentee owner', 45), ('Code violation', 30), ('Long hold', 24)]), n=1)),
                 col(H('Compared to', 'same street'), lst([('1236 Sample Ave', 'score 31 · 1 signal'), ('1230 Sample Ave', 'score 12 · no signals')], n=2),
                     box('<div class="fl">YOUR WEIGHTS</div>' + ''.join(f'<div class="sl"><span>{t}</span><i></i></div>' for t in ['Foreclosure', 'Tax', 'Vacancy']), n=3)), w=[1.3, 1]))),
        dict(title='The outreach board', form='desk', line='From signal to conversation. Letters and scripts drafted, you send.',
             notes=['Every lead moves left to right.', 'A drafted letter per property.', 'You approve every send.'],
             ui=desk('PROPSIGNAL', ['Map', 'Lists', 'Outreach', 'Alerts'], 2, col(
                 kanban([('New', ['*1234 Sample Ave', '88 Example St', '402 Mock Blvd']), ('Letter sent', ['7 Demo Ct', '55 Draft Ln']),
                         ('Talking', ['19 Test Rd']), ('Under contract', [])], n=1),
                 row(box('<div class="fl">DRAFT LETTER · 1234 SAMPLE AVE</div><div class="txt">Hi, I buy homes in your neighborhood and noticed yours may need work. If selling ever makes sense, I can make it simple...</div>', n=2),
                     btns([('Approve letter', 1), ('Edit', 0)], n=3), w=[2, 1])))),
    ]))

# ---------------------------------------------------------------- WALL STREET OS
V.append(dict(
    id='wallstreet-os', name='WALL STREET OS', acc='#D9B44A',
    kicker='AI M&A DEAL ORIGINATION',
    tagline='Find the owner who\'s ready to sell.',
    problem='Boutique banks and search funds spend most of their week hunting for owners ready to sell. Wall Street OS reads the signals and hands you the short list, with the reason attached.',
    stage='Prototype. Never deployed.',
    ask='Comment the number. Bankers and searchers: DM me "origination".',
    fine='',
    variants=[
        dict(title='The origination feed', form='desk', line='Private companies ranked by how ready the owner looks to sell.',
             notes=['Ranked by readiness, not size.', 'The "why now" behind every rank.', 'Filtered to your buy box.'],
             ui=desk('WALL STREET OS', ['Feed', 'Targets', 'Buy box', 'Pipeline'], 0, col(
                 row(H('Feed · your buy box', 'industrial services · $2-10M EBITDA · Northeast'), S, w=[4, 1]),
                 table(['Company', 'Sector', 'Revenue band', 'Why now', 'Ready'],
                       [('Northline Fasteners', 'Industrial', '$20-40M', tag('founder 60+') + tag('no successor'), tag('HIGH', 'ok')),
                        ('Harbor Mechanical', 'HVAC services', '$10-20M', tag('PE hold 6 yrs'), tag('HIGH', 'ok')),
                        ('Keystone Fleet Svc', 'Fleet repair', '$10-20M', tag('CFO hired'), tag('MED', 'warn')),
                        ('Pioneer Coatings', 'Specialty chem', '$40-60M', tag('debt maturing'), tag('MED', 'warn'))], n=1, hl=0),
                 row(box('<span class="fl">sample companies</span>', n=2, cls='bare'), chips(['Northeast', 'Founder-owned', '$2-10M EBITDA'], on=(0, 1, 2), n=3))))),
        dict(title='The target dossier', form='desk', line='One page per company: who owns it, what changed, and the warmest way in.',
             notes=['Ownership and tenure at a glance.', 'Every signal dated and sourced.', 'The warmest path in, if one exists.'],
             ui=desk('WALL STREET OS', ['Feed', 'Targets', 'Buy box', 'Pipeline'], 1, row(
                 col(H('Northline Fasteners', 'sample · industrial distribution'),
                     kpis([('Founded', '1987'), ('Owner tenure', '37 yrs'), ('Employees', '~120')], n=1),
                     lst([('Founder turned 64', 'public record', 'AGE'), ('No family in management', 'company site', 'SUCCESSION'),
                          ('Facility lease ends 2027', 'county filing', 'TIMING')], n=2)),
                 col(box('<div class="fl">WAY IN</div><div class="txt">Their outside accountant sits on a board with a partner at your firm.</div>', n=3),
                     btns([('Send to banker', 1), ('Draft intro', 0)]), bars(4)), w=[1.4, 1]))),
        dict(title='The buy box', form='desk', line='Tell it what you buy. It tells you how many owners fit, today.',
             notes=['Plain criteria, no query language.', 'Live count as you change it.', 'Saved boxes refresh nightly.'],
             ui=desk('WALL STREET OS', ['Feed', 'Targets', 'Buy box', 'Pipeline'], 2, row(
                 col(H('Buy box', 'search fund · sample'),
                     field('Sectors', 'Industrial services, HVAC, fleet', n=1), field('EBITDA', '$2M to $10M'),
                     field('Geography', 'NY, NJ, PA, CT'), field('Ownership', 'Founder or family')),
                 col(kpis([('Companies that fit', '214'), ('Ready: high', '18')], n=2),
                     chart('bar', h=170, label='fits by state', seed=4, k=8, mark=1),
                     btns([('Save and watch', 1)], n=3)), w=[1.2, 1]))),
        dict(title='The deal pipeline', form='desk', line='Sourced to LOI on one board. Every stage dated, nothing lost in email.',
             notes=['Every target, every stage.', 'Days in stage, flagged when stale.', 'Hand off to the banker in one click.'],
             ui=desk('WALL STREET OS', ['Feed', 'Targets', 'Buy box', 'Pipeline'], 3, col(
                 kanban([('Sourced', ['*Northline Fasteners', 'Pioneer Coatings', 'Atlas Packaging']), ('Outreach', ['Harbor Mechanical', 'Keystone Fleet']),
                         ('NDA', ['Summit Electric']), ('IOI', ['Granite Logistics']), ('LOI', [])], n=1),
                 row(banner('Keystone Fleet: 21 days in Outreach. Follow-up drafted.', n=2), btns([('Hand off', 1)], n=3), w=[2, 1])))),
        dict(title='The Monday ten', form='phone', line='The ten best new targets for your box, every Monday. Nothing else.',
             notes=['Ten, not a thousand.', 'One line on why each one made it.', 'Pass or pursue in one tap.'],
             ui=col(email('Wall Street OS', 'Your Monday ten', n=1),
                    lst([('Northline Fasteners', 'founder 64, no successor', 'NEW'), ('Harbor Mechanical', 'PE hold 6 years', 'NEW'),
                         ('Summit Electric', 'second location for sale', ''), ('Atlas Packaging', 'CFO hired from PE-backed peer', ''),
                         ('Granite Logistics', 'debt matures 2026', '')], n=2, hl=0),
                    btns([('Pursue', 1), ('Pass', 0)], n=3), gap=12)),
    ]))

# ---------------------------------------------------------------- REV ENGINE
V.append(dict(
    id='rev-engine', name='REV ENGINE', acc='#A78BFA',
    kicker='VERIFIED LEAD GENERATION',
    tagline='The decision-maker. Their phone. Checked.',
    problem='Lead lists sell you names. Half the phones are wrong and the "owner" left two years ago. Rev Engine sells leads that cleared a verification gate: the right person, a direct phone, a real email.',
    stage='Prototype. Demo data only.',
    ask='Comment the number. If you buy leads today, DM me "verified".',
    fine='',
    variants=[
        dict(title='The verified list', form='desk', line='Every row passed the gate. Every check visible.',
             notes=['Decision-maker, not a gatekeeper.', 'Phone and email each verified.', 'How each one was checked, on hover.'],
             ui=desk('REV ENGINE', ['Leads', 'Segments', 'Gate', 'Exports'], 0, col(
                 row(H('HVAC owners · NJ', '48 verified · demo data'), S, w=[4, 1]),
                 table(['Name', 'Title', 'Company', 'Phone', 'Email', 'Gate'],
                       [('J. Rivera', 'Owner', 'Sample Heating Co', tag('✓ direct', 'ok'), tag('✓', 'ok'), tag('PASS', 'ok')),
                        ('M. Chen', 'President', 'Example Air LLC', tag('✓ direct', 'ok'), tag('pattern', 'warn'), tag('PASS', 'ok')),
                        ('A. Patel', 'Owner', 'Demo Mechanical', tag('✓ direct', 'ok'), tag('✓', 'ok'), tag('PASS', 'ok')),
                        ('R. Okafor', 'GM', 'Test Comfort Inc', tag('✓ direct', 'ok'), tag('✓', 'ok'), tag('PASS', 'ok'))], n=1, hl=0),
                 row(box('<span class="fl">phone = direct line, not the main number</span>', n=2, cls='bare'), box('<span class="fl">source per field</span>', n=3, cls='bare'))))),
        dict(title='The segment builder', form='desk', line='Pick industry, place and size. See the verified count before you pay.',
             notes=['Plain filters.', 'Verified count, not raw count.', 'You pay per verified lead only.'],
             ui=desk('REV ENGINE', ['Leads', 'Segments', 'Gate', 'Exports'], 1, row(
                 col(H('New segment'), field('Industry', 'Independent insurance agencies', n=1), field('Where', 'NJ, NY, CT'),
                     field('Size', '2 to 10 staff'), field('Must have', 'direct phone + email')),
                 col(kpis([('Raw matches', '1,940'), ('Expected verified', '~610', 'estimate')], n=2),
                     gauge('Verification rate, this segment', .31, note='based on past runs'), btns([('Run it', 1)], n=3)), w=[1.2, 1]))),
        dict(title='The verification gate', form='desk', line='What got cut and why. You see the rejects, not just the keepers.',
             notes=['Every lead runs the same five checks.', 'Rejects shown with the reason.', 'Nothing padded to hit a count.'],
             ui=desk('REV ENGINE', ['Leads', 'Segments', 'Gate', 'Exports'], 2, row(
                 col(H('Gate · last run', 'demo data'),
                     box(''.join(f'<div class="hb"><span>{t}</span><div><i style="width:{v}%"></i></div><b>{c}</b></div>' for t, v, c in
                                 [('Sourced', 100, '200'), ('Right person', 72, '144'), ('Direct phone', 49, '98'), ('Email checks', 38, '76'), ('Do-not-call clear', 31, '62')]), n=1)),
                 col(H('Rejected', 'top reasons'), lst([('Owner left company', '41 leads', 'CUT'), ('Main line, not direct', '46 leads', 'CUT'), ('On do-not-call list', '14 leads', 'CUT')], n=2),
                     banner('62 shipped. 138 cut. No padding.', n=3)), w=[1.2, 1]))),
        dict(title='The lead card', form='phone', line='One lead, everything you need to call in the next minute.',
             notes=['Who, what, and the direct line.', 'Why they fit your offer.', 'Call or log in one tap.'],
             ui=col(H('J. Rivera', 'Owner · Sample Heating Co · demo', size=26),
                    field('Direct phone', '(555) 010-0000', n=1, ok=True), field('Email', 'verified', ok=True),
                    box('<div class="fl">WHY THEY FIT</div><div class="txt">8 techs, sells service agreements, no online booking on their site.</div>', n=2),
                    btns([('Call', 1), ('Log outcome', 0)], n=3), gap=12)),
        dict(title='The handoff', form='desk', line='Push verified leads straight into the CRM or dialer you already use.',
             notes=['Map fields once.', 'Only verified rows go out.', 'Every export logged, so nothing gets called twice.'],
             ui=desk('REV ENGINE', ['Leads', 'Segments', 'Gate', 'Exports'], 3, row(
                 col(H('Export to', ''), lst([('CSV', 'any tool'), ('Your CRM', 'connect'), ('Your dialer', 'connect')], n=1, hl=0)),
                 col(H('Field map'), table(['Rev Engine', '→', 'Your CRM'], [('name', '→', 'Contact name'), ('phone_direct', '→', 'Phone'),
                                                                              ('email', '→', 'Email'), ('why_fit', '→', 'Notes')], n=2),
                     row(banner('62 verified rows · 0 already exported'), btns([('Export', 1)], n=3), w=[2, 1])), w=[1, 1.5]))),
    ]))
