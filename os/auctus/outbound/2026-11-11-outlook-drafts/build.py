import json, os, sys
S = os.path.dirname(os.path.abspath(__file__)) + '/'
R = 'C:/Users/lionelke/Downloads/JARVIS/'
sys.path.insert(0, R + 'bin/outbound')
import human_voice as hv

NL = chr(10)
el = json.load(open(S + 'eligible.json'))
lines = json.load(open(S + 'lines.json', encoding='utf-8'))
ADDR = 'Auctus Systems & Ops, 923 Garden St, Apt 2, Hoboken, NJ 07030'
BOOK = 'https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=outlook&utm_content='
WORK = {
    're': 'how paperwork and agent questions move through your office',
    'pm': 'how leasing calls and maintenance requests move through your team',
    'title': 'how orders and closing prep move through your shop',
    'mort': 'how intake and document collection run for your loan officers',
    'cre': 'how deal paperwork and client follow-up run on your side',
    'fin': 'how the back office runs at {firm}',
    'cpa': 'how client intake and document chasing run at the firm',
    'plumb': "how calls, scheduling and quotes get handled while you're out on jobs",
    'ins': 'how renewals and client paperwork run at the agency',
    'log': 'how the office side runs around the warehouse floor',
}
SLOTS = ['Friday at 9am', 'Saturday at 11am', 'Friday at noon', 'Saturday at 1pm', 'Friday at 12:30', 'Saturday at 2:30pm', 'Friday at 5:30pm']
HELD = {
    11: 'no named decision-maker', 12: 'no named decision-maker', 13: 'no named decision-maker',
    19: 'wrong domain (corrected to tlc-loans.com, which is pattern-guessed)', 65: 'pattern-guessed address, notes say verify before send',
    22: 'team inbox, no named person', 25: 'broker associate, not the decision-maker',
    31: 'BMW tagged awareness-only, not a cold target', 32: 'BMW tagged awareness-only, not a cold target',
    33: 'BMW tagged awareness-only, not a cold target', 34: 'BMW tagged awareness-only, not a cold target',
    35: 'BMW tagged awareness-only, not a cold target', 38: 'BMW tagged awareness-only, not a cold target',
    39: 'notes say verify he is still president before outreach', 40: 'notes say verify role before outreach', 41: 'notes say verify role before outreach',
    49: 'role inbox (leads@), no named person', 50: 'decision-maker unconfirmed (verify BoR)',
    66: 'pattern-guessed address (RocketReach pattern)', 67: 'no named decision-maker', 68: 'no named decision-maker',
    69: 'no named decision-maker', 70: 'no named decision-maker', 71: 'no named decision-maker', 72: 'no named decision-maker',
    75: 'domain has no MX record, mail would bounce', 76: 'role inbox (leads@)',
    80: 'pattern-guessed address (firm pattern, hers never observed)', 81: 'pattern-guessed address (hers never observed)',
    94: 'second contact at Team Francesco, Francesco gets the email', 108: 'role inbox (development@)',
    110: 'decision-maker title unresolved', 115: 'pattern-guessed address (flagged 10-20)', 117: 'decision-maker name unparsed',
    122: 'template address (first_last@), not real', 123: 'template address (firstinitiallast@), not real',
    128: 'website disabled, business may be closed', 138: 'address belongs to a different person than the named DM',
    139: 'trading firm, held so it never collides with S&T recruiting', 140: 'held for OUTCRY (S&T collision list)',
    141: 'held for OUTCRY (S&T collision list)', 142: 'held for OUTCRY (S&T collision list)', 143: 'held for OUTCRY (S&T collision list)',
    156: 'notes say the published address may be stale', 167: 'role inbox (services@)', 172: 'role inbox (LetsMeet@)',
}
drafts, held, fails = [], [], []
n = 0
for i, c in enumerate(el):
    if i in HELD:
        held.append(dict(title=c['title'], dm=c['dm'], email=c['email'], reason=HELD[i]))
        continue
    if str(i) not in lines:
        held.append(dict(title=c['title'], dm=c['dm'], email=c['email'], reason='NO LINE WRITTEN'))
        continue
    first, firm, vert, fact = lines[str(i)]
    work = WORK[vert].format(firm=firm)
    slot = SLOTS[n % len(SLOTS)]
    v = n % 3
    n += 1
    link = BOOK + vert
    sub = 'Quick call about ' + firm
    if firm.startswith(('your', 'the ')) or len(sub.split()) > 6:
        sub = 'Quick call, ' + first + '?'
    subject = sub
    ident = [
        'Kenneth Lionel here. I run Auctus Systems & Ops in Hoboken, and we set up AI that takes busywork off teams like yours.',
        "I'm Kenneth Lionel, founder of Auctus Systems & Ops, an AI consultancy in Hoboken. We build AI tools that handle the repetitive work on small teams.",
        'My name is Kenneth Lionel and I run Auctus Systems & Ops, an AI operations firm in Hoboken.',
    ][v]
    ask = [
        "I'd love to get on the phone for 20 minutes to hear " + work + '. Would ' + slot + ' work? If not, any open time is here: ' + link,
        'Could we get on a quick call so I can hear ' + work + '? ' + slot[0].upper() + slot[1:] + ' is open on my end, or pick any time here: ' + link,
        "I'd like to hear " + work + ', and show you where AI could save your team hours. Do you have 20 minutes on ' + slot + '? Otherwise, my calendar is here: ' + link,
    ][v]
    body = NL.join([
        'Hi ' + first + ',', '',
        ident + ' ' + fact, '',
        ask, '',
        'Best,', 'Kenneth', '', '--', ADDR,
        "If you'd rather not hear from me, reply and I won't email again.",
    ])
    probs = hv.check_voice(subject, body, ADDR)
    if probs:
        fails.append((c['title'], probs))
    drafts.append(dict(lead_id=c['id'], title=c['title'], dm=c['dm'], to=c['email'], stage=c['stage'], evidence=c['conf'], subject=subject, body=body, voice=probs))
bp = hv.batch_boilerplate([d['body'] for d in drafts], ADDR)
json.dump(dict(drafts=drafts, held=held), open(S + 'drafts.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('drafts', len(drafts), 'held', len(held), 'voice fails', len(fails))
for f in fails[:12]:
    print(' ', f)
print('batch boilerplate:', str(bp)[:300])
import statistics
print('boilerplate median', round(statistics.median(bp), 2) if bp else None, 'max', round(max(bp), 2) if bp else None)
for k in (0, 1, 2):
    print(NL + drafts[k]['to'] + ' | ' + drafts[k]['subject'] + NL + drafts[k]['body'])
