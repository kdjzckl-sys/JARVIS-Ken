"""Kenneth 2026-11-12: "I want the emails to have more value to them and have an interesting header",
then, after the read test (READ-TEST.md): "ok do that for the drafts about Auctus" (apply all 5 fixes).

v2 builds every signal-backed Auctus draft in SHU Drafts from its pre-rewrite source:
  - Subject: per-lead and signal-specific, 7 words or fewer. Risky subjects softened, weak ones sharpened.
  - Body: short identity line + signal line + ONE value line by signal type (contracted, phrasing varied;
    the role-mismatch drafts get their own framing). No invented stats, results or case studies.
  - Close: an A/B split. Arm "call" = the day/time ask; arm "offer" = offer to send the list first, with the
    day/time as the fallback. The arms are written to ab-arms.json so replies can be scored by arm later.
  - Footer: the Auctus signature block (same as signature_apply.ps1), address and unsubscribe kept.
  - HOLD: drafts where the email goes to the wrong person (no verified address for the right one yet).
Sources: smb signal-update.json, smb promote.json, 10mm signal-update.json (the pre-value bodies).
`expect` = the signal line, so the ps1 skips any draft Kenneth edited by hand. Class C, no send.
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
    'merger': "The slow part after a deal is usually two sets of files and staff re-keying the same client data, and that's exactly what we set AI up to do.",
    'office': "Every new location repeats the same intake, scheduling and paperwork, and we set up AI that runs those steps the same way at each one.",
    'move': "A move is a good moment to clean up how files, intake and approvals run, and a lot of that is work AI can take off your team.",
    'exec': "Most new leaders inherit a stack of manual reports and approvals, and in 20 minutes I can point out the two or three that AI can take over first.",
    'fund': "More deals means more data requests, portfolio reporting and diligence back and forth, and we set up AI to handle that so your team doesn't have to.",
    'growth': "Growth tends to bring more intake, onboarding and reporting before headcount catches up, and that's the kind of work AI handles well.",
    'reg': "That's a lot of dates, inspections and notices to track across every unit, and we set up AI that tracks them and drafts the paperwork.",
    'hpd': "Registrations, renewals and violations across that many buildings are easy to lose track of, and we set up AI that watches every deadline and drafts the filings.",
    'ai': "Since you're already putting time into AI, I can show you the two or three workflows where a firm your size gets hours back first.",
    'calls': "We set up AI that answers, quotes and books those calls when the office is busy or closed, so no job goes to voicemail.",
    'floor': "Once the floor is automated, the office side around it, like orders, scheduling and carrier emails, is the next place AI takes work off people.",
    # role-mismatch fixes from the read test: framed for the person who actually gets the email
    'newgm': "With a new GM coming in, it's a good time to look at which orders, searches and closing paperwork AI could take off the team.",
    'buildout': "While Geoffrey builds out operations and compliance, I can show you the two or three workflows AI could take over first.",
    'comanage': "With two of you running the firm, I can show you which intake and matter paperwork AI could take off the staff first.",
}

# to -> (type, subject)
LEAD = {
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
    'kzama@aol.com': ('office', 'Bronx to Westchester'),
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
    'jordan@kaled.com': ('hpd', 'Keeping 52 HPD registrations current'),
    'dwollman@gumleyhaft.com': ('hpd', "Keeping 58 buildings' registrations current"),
    'dion@blueowlglobal.com': ('hpd', 'Keeping 46 HPD registrations current'),
    'jgagliardi@mspc.cpa': ('hire', 'Before you hire the staff accountant'),
    'doug@lanzoplumbingandsewer.com': ('calls', "Catching calls while you're on a job"),
    'jrallo@efhutton.com': ('buildout', 'Building out ops at E.F. Hutton'),
    'cbernstein@cbtitlegroup.com': ('hire', 'That production specialist opening'),
    'tknych@fustcharles.com': ('merger', 'After the Stephen Flood practice joined'),
    'mrollins@krscpas.com': ('hire', 'Before you hire the bookkeeper'),
    'azuckerman@soundcorecap.com': ('fund', 'Fund III and the add-ons'),
    'amantel@truarcpartners.com': ('fund', 'Fund V, same back office?'),
    'skapoor@moderawealth.com': ('exec', 'Your first months as COO'),
    'dave@northstartitle.com': ('newgm', "North Star's new GM"),
    'laurelio@kinderhook.com': ('fund', 'Platform six in Fund 8'),
    'iliya@dbdinvestmentbank.com': ('office', 'Four offices, one back office'),
    'adam@modlingroup.com': ('growth', 'Knight Frank and your back office'),
    'annie.shick@leedsequity.com': ('fund', 'Fund VIII and the back office'),
    'cbloise@courtsquare.com': ('fund', 'After the CallTower deal'),
    'dave@stonegoff.com': ('fund', '5Q, One11 and the paperwork'),
    'weiss@stellapoint.com': ('fund', 'After the TRX Services investment'),
    'rlamparello@chasanlaw.com': ('comanage', 'Two co-managing partners at Chasan'),
    'scharney@pecklaw.com': ('office', 'Denver, and the back office'),
    'acifaldi@wilentz.com': ('move', 'Woodbridge through 2042'),
    'bresler@sewkis.com': ('growth', 'Ten lawyers from McDermott'),
    'scooperman@morrisoncohen.com': ('growth', 'The new Independent Sponsors practice'),
}
# read test: the email reaches someone who doesn't own the signal's decision, and no verified address
# exists for the person who does. Held (reversible) until re-targeted.
HOLD = {'ksherlock@archerlaw.com': 'goes to an IP/data attorney; the signal is admin hiring (re-target to office admin or managing partner)',
        'davis.briones@kislakrealty.com': 'goes to a Hudson County sales agent; the signal is the firm HQ move (re-target to leadership, e.g. CEO Jason Pucci)'}
# softened signal line (the old one pointed at customer complaints)
LINE_OVERRIDE = {'doug@lanzoplumbingandsewer.com': "I saw a couple of reviews mention slow callbacks, which happens when everyone's out on jobs."}

IDENT = ["I'm Kenneth Lionel and I run Auctus Systems & Ops, an AI consultancy in Hoboken.",
         "Kenneth Lionel here, founder of Auctus Systems & Ops, an AI consultancy in Hoboken.",
         "This is Kenneth Lionel from Auctus Systems & Ops, an AI consultancy in Hoboken."]
OLD_FOOT = 'Auctus Systems & Ops, 923 Garden St, Apt 2, Hoboken, NJ 07030'
NEW_FOOT = NL.join(['Kenneth Lionel', 'Founder, Auctus Systems & Ops', 'AI consultancy for small and mid-market firms',
                    'auctussystemsops.com', '923 Garden St, Apt 2, Hoboken, NJ 07030'])
DT = re.compile(r'((?:Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday) at (?:noon|\d{1,2}(?::\d{2})?\s?(?:am|pm)?))')
URL = re.compile(r'https://calendly\.com/\S+')
SENT = re.compile(r'(?<=[.!?])\s+')


def split_intro(p1):
    parts = SENT.split(p1.strip())
    i = next(n for n, s in enumerate(parts) if 'Hoboken' in s)
    if i + 1 < len(parts) and parts[i + 1].startswith('We '):
        i += 1
    return ' '.join(parts[i + 1:])


def close(arm, n, dt, url):
    if arm == 'call':
        return [f"Do you have 20 minutes on {dt}? If not, any open time is here: {url}",
                f"Could we talk for 20 minutes on {dt}? Otherwise, pick a time here: {url}",
                f"{dt[0].upper() + dt[1:]} is open on my end for a 20 minute call, or grab any time here: {url}"][n % 3]
    return [f"Want me to send a short list of what I'd automate first? If you'd rather talk, I'm free {dt}: {url}",
            f"Happy to send a short list of where I'd start. Or if a call is easier, {dt} works on my end: {url}",
            f"Should I send over a short list of what I'd start with? If it's easier to just talk, grab {dt} or any time here: {url}"][n % 3]


def main():
    out, hold, arms, flags, n = [], [], {}, 0, 0
    for s in SRC:
        to = s['to'].lower()
        if to in HOLD:
            hold.append(to)
            continue
        typ, subj = LEAD[to]
        paras = s['body'].split(NL + NL)
        line = split_intro(paras[1])
        new_line = LINE_OVERRIDE.get(to, line)
        dt = DT.search(paras[2]).group(1)
        url = URL.search(paras[2]).group(0)
        arm = 'call' if n % 2 == 0 else 'offer'
        rest = [p.replace(OLD_FOOT, NEW_FOOT) for p in paras[3:]]
        body = (NL + NL).join([paras[0], IDENT[n % 3] + ' ' + new_line + ' ' + VALUE[typ], close(arm, n // 2, dt, url)] + rest)
        n += 1
        # the signature block sits below the standard "--" separator; it's not copy, so check the text above it
        bad = check_voice(subj, body.split(NL + '--' + NL)[0])
        if bad:
            flags += 1
            print('VOICE', to, bad)
        arms[to] = arm
        out.append({'to': to, 'subject': subj, 'body': body, 'expect': line, 'arm': arm,
                    'old_subject': s['subject'], 'old_body': s['body']})
    missing = set(LEAD) - {o['to'] for o in out}
    if missing:
        print('unused', missing)
    json.dump({'update': out, 'hold': hold}, open(HERE / 'signal-update.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    json.dump({'built': '2026-11-12', 'note': 'A/B close arm per draft; score replies by arm once sent', 'arms': arms, 'held': HOLD},
              open(HERE / 'ab-arms.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    print(len(out), 'staged,', len(hold), 'to hold,', flags, 'voice flags | arms:',
          sum(1 for a in arms.values() if a == 'call'), 'call /', sum(1 for a in arms.values() if a == 'offer'), 'offer')
    for i in (1, 38):
        print('---', out[i]['subject']); print(out[i]['body'])


if __name__ == '__main__':
    main()
