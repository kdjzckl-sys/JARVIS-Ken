"""Kenneth 2026-11-12: "I want the emails to have more value to them and have an interesting header".

Rewrites the 62 signal-backed Auctus drafts in SHU Drafts:
  - Subject: a per-lead, signal-specific line of 7 words or fewer, replacing "Quick call about X".
  - Body: short identity line, then the signal line (kept as is), then ONE value line chosen by
    signal type that says which concrete work we take off their plate. No invented stats, results or
    case studies. Then the existing day/time ask with the Calendly link, trimmed.
Sources: the bodies as they now sit in Outlook (smb signal-update.json, smb promote.json,
10mm signal-update.json). `expect` = the signal line, so a hand-edited draft is skipped by the ps1.
Class C, no model, no send.
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
R = HERE.parents[3]
NL = chr(10)
sys.path.insert(0, str(R / 'bin' / 'outbound'))
from human_voice import check_voice  # noqa: E402

OB = R / 'os' / 'auctus' / 'outbound'
SRC = (json.load(open(OB / '2026-11-12-signal-filter-smb' / 'signal-update.json', encoding='utf-8'))['update']
       + json.load(open(OB / '2026-11-12-signal-filter-smb' / 'promote.json', encoding='utf-8'))['promote']
       + json.load(open(OB / '2026-11-12-outlook-drafts-10mm' / 'signal-update.json', encoding='utf-8'))['update'])

VALUE = {
    'hire': "Before that seat is filled, I can show you which parts of the job, like data entry, intake and status updates, AI can already take off the new hire's plate.",
    'merger': "The slow part after a deal is usually two sets of files and staff re-keying the same client data, and that is exactly the work we hand to AI.",
    'office': "Every new location repeats the same intake, scheduling and paperwork, and we set up AI that runs those steps the same way at each one.",
    'move': "A move is a good moment to clean up how files, intake and approvals run, and that is the work we hand to AI.",
    'exec': "Most new leaders inherit a stack of manual reports and approvals, and in 20 minutes I can point out the two or three that AI can take over first.",
    'fund': "More deals means more data requests, portfolio reporting and diligence back and forth, and that is the work we hand to AI so your team doesn't have to.",
    'growth': "Growth usually means more intake, conflict checks and reporting before headcount catches up, and that is the work we hand to AI.",
    'reg': "That is a lot of dates, inspections and notices to track across every unit, and we set up AI that tracks them and drafts the paperwork.",
    'hpd': "Registrations, renewals and violations across that many buildings are easy to lose track of, and we set up AI that watches every deadline and drafts the filings.",
    'ai': "Since you're already putting time into AI, I can show you the two or three workflows where a firm your size gets hours back first.",
    'calls': "We set up AI that answers, quotes and books those calls when the office is busy or closed, so no job goes to voicemail.",
    'floor': "Once the floor is automated, the office side around it, like orders, scheduling and carrier emails, is the next place AI takes work off people.",
}

# to -> (type, subject). Subjects stay specific to the signal and at or under 7 words.
LEAD = {
    'ksherlock@archerlaw.com': ('hire', 'Before you hire the legal assistants'),
    'agioffre@cuddyfeder.com': ('ai', 'After the AI Intensive'),
    'cwarren@frblaw.com': ('ai', 'The Newark AI office'),
    'jdamiano@saxadvisorygroup.com': ('merger', 'Three firms in one January'),
    'glennjpacc@thalleindustries.com': ('ai', 'A quarry in the AI Intensive'),
    'briant@investmenttitle.com': ('hire', 'Before you fill the closing role'),
    'mark@blueislandhomesny.com': ('office', 'Greenvale plus a commercial division'),
    'james.pellen@hertzherson.com': ('merger', 'Two client file systems, one firm'),
    'pmorris@signaturepremier.com': ('office', 'Office 23, same paperwork'),
    'mcohen@tworiverstitle.com': ('hire', 'Before you hire for order entry'),
    'gschor@protegrityadvisors.com': ('move', 'New HQ, old workflows?'),
    'jsweeney@parkmadisonpartners.com': ('growth', 'Growing capital advisory without more admin'),
    'johnvarghese@firstflagrealty.com': ('reg', "New Hyde Park's yearly permit rule"),
    'edmcniffjr@mcniffrealestate.com': ('reg', "Poughkeepsie's lead certificate rule"),
    'kzama@aol.com': ('office', 'KZA in Westchester'),
    'vanessa@bluewolfcapital.com': ('exec', 'Your first months as CFO'),
    'sreilly@oneilllogistics.com': ('floor', '24 robots, then the office'),
    'pfallon@csgpartners.com': ('growth', 'More ESOP clients, same team?'),
    'droth@rrbb.com': ('merger', 'After the Gail Rosen merger'),
    'steveb@botwinick.com': ('merger', 'Rochelle Park, Boca Raton, one back office'),
    'samah@megatitle.com': ('hire', 'That AccuTitle job posting'),
    'rguzior@bstco.com': ('merger', 'Gallagher Flynn, three months in'),
    'jpavlis732@aol.com': ('reg', "Eatontown's new CO rule"),
    'katora@katorarealty.com': ('reg', 'Bradley Beach lead inspections'),
    'mark@paschrealestate.com': ('reg', 'The new Bradley Beach lead chapter'),
    'cvasquez@cornellpace.com': ('reg', "New Rochelle's lead registry"),
    'ar@guardhill.com': ('hire', 'Before you hire the next processor'),
    'esther@silverarealtyco.com': ('reg', 'Eatontown CO rule and your rentals'),
    'dbrus@riserealestatenj.com': ('reg', 'South Amboy turnover inspections'),
    'lrose@fleetwoodrealty.com': ('reg', "Mount Vernon's lead registry"),
    'doublecrealty@aol.com': ('reg', 'Yonkers lead registry, unit by unit'),
    'shawsold@gmail.com': ('reg', 'Yonkers inspections every three years'),
    'dallingrealestate@gmail.com': ('reg', 'Mount Vernon pre-1980 rentals'),
    'joncarrealty@yahoo.com': ('reg', "Beacon's Good Cause rules"),
    'gregberardi@berardirealty.com': ('reg', "Kingston's two new rental rules"),
    'amodiorealestate@gmail.com': ('reg', 'Kingston lead certificates'),
    'jordan@kaled.com': ('hpd', 'Two lapsed HPD registrations'),
    'dwollman@gumleyhaft.com': ('hpd', '58 buildings, two lapsed registrations'),
    'dion@blueowlglobal.com': ('hpd', 'One lapsed HPD registration'),
    'jgagliardi@mspc.cpa': ('hire', 'Before you hire the staff accountant'),
    'doug@lanzoplumbingandsewer.com': ('calls', 'Calls that go to voicemail'),
    'jrallo@efhutton.com': ('exec', 'Building out ops at E.F. Hutton'),
    'cbernstein@cbtitlegroup.com': ('hire', 'That production specialist opening'),
    'tknych@fustcharles.com': ('merger', 'Latham, and the next practice'),
    'mrollins@krscpas.com': ('hire', 'Before you hire the bookkeeper'),
    'azuckerman@soundcorecap.com': ('fund', 'Fund III and the add-ons'),
    'amantel@truarcpartners.com': ('fund', 'Fund V, same back office?'),
    'skapoor@moderawealth.com': ('exec', 'Your first months as COO'),
    'dave@northstartitle.com': ('exec', "North Star's new GM"),
    'laurelio@kinderhook.com': ('fund', 'Platform six in Fund 8'),
    'iliya@dbdinvestmentbank.com': ('office', 'Four offices, one back office'),
    'adam@modlingroup.com': ('growth', 'Modlin and Knight Frank'),
    'annie.shick@leedsequity.com': ('fund', 'Fund VIII and the back office'),
    'cbloise@courtsquare.com': ('fund', 'CallTower and the next one'),
    'dave@stonegoff.com': ('fund', '5Q, One11 and the paperwork'),
    'weiss@stellapoint.com': ('fund', 'TRX and the next deal'),
    'davis.briones@kislakrealty.com': ('move', 'The new Woodbridge headquarters'),
    'rlamparello@chasanlaw.com': ('exec', 'Two co-managing partners at Chasan'),
    'scharney@pecklaw.com': ('office', 'Denver, and the back office'),
    'acifaldi@wilentz.com': ('move', 'Woodbridge through 2042'),
    'bresler@sewkis.com': ('growth', 'Ten lawyers from McDermott'),
    'scooperman@morrisoncohen.com': ('growth', 'The new Independent Sponsors practice'),
}

IDENT = ["I'm Kenneth Lionel and I run Auctus Systems & Ops in Hoboken.",
         "Kenneth Lionel here, founder of Auctus Systems & Ops in Hoboken.",
         "This is Kenneth Lionel from Auctus Systems & Ops in Hoboken."]
DT = re.compile(r'((?:Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday) at (?:noon|\d{1,2}(?::\d{2})?\s?(?:am|pm)?))')
URL = re.compile(r'https://calendly\.com/\S+')
SENT = re.compile(r'(?<=[.!?])\s+')


def split_intro(p1):
    parts = SENT.split(p1.strip())
    i = next(n for n, s in enumerate(parts) if 'Hoboken' in s)
    if i + 1 < len(parts) and parts[i + 1].startswith('We '):
        i += 1
    return ' '.join(parts[i + 1:])


def main():
    out, flags, n = [], 0, 0
    for s in SRC:
        to = s['to'].lower()
        typ, subj = LEAD[to]
        paras = s['body'].split(NL + NL)
        line = split_intro(paras[1])
        dt = DT.search(paras[2]).group(1)
        url = URL.search(paras[2]).group(0)
        ask = [f"Do you have 20 minutes on {dt}? If not, any open time is here: {url}",
               f"Could we talk for 20 minutes on {dt}? Otherwise, pick a time here: {url}",
               f"{dt[0].upper() + dt[1:]} is open on my end for a 20 minute call, or grab any time here: {url}"][n % 3]
        body = (NL + NL).join([paras[0], IDENT[n % 3] + ' ' + line + ' ' + VALUE[typ], ask] + paras[3:])
        n += 1
        bad = check_voice(subj, body)
        if bad:
            flags += 1
            print('VOICE', to, bad)
        out.append({'to': to, 'subject': subj, 'body': body, 'expect': line, 'old_subject': s['subject'], 'old_body': s['body']})
    missing = set(LEAD) - {o['to'] for o in out}
    if missing:
        print('unused', missing)
    json.dump({'update': out, 'hold': []}, open(HERE / 'signal-update.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    print(len(out), 'staged,', flags, 'voice flags')
    for i in (0, 16, 49):
        print('---', out[i]['subject']); print(out[i]['body'].split('--')[0])


if __name__ == '__main__':
    main()
