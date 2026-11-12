"""Rewrite the 48 kept SMB drafts so the one plain line after the intro is the lead's strong signal.

Kenneth 2026-11-12: "make sure for the leads there is a strong signal". The 48 drafts that passed the
signal filter still opened on whatever general fact they were drafted with. This swaps that line for
the dated signal (sources: bmw signal field in deals.json, or the 2026-11-12 own-site careers/news scan).
Everything else in the draft (greeting, intro, ask, day/time, Calendly link, footer) stays as drafted.

Writes signal-update.json {update:[{to,subject,body,expect}], hold:[...unchanged]} for signal_update.ps1.
`expect` is the old line: the ps1 skips any draft whose current Outlook body no longer contains it
(Kenneth edited it by hand), so a hand edit is never overwritten. Class C, no model, no send.
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
R = HERE.parents[3]
NL = chr(10)
sys.path.insert(0, str(R / 'bin' / 'outbound'))
from human_voice import check_voice, batch_boilerplate, MAX_BATCH_SHARE  # noqa: E402

# keyed by recipient address; each line is built only from the lead's recorded signal
LINE = {
    'ksherlock@archerlaw.com': "I saw Archer & Greiner is hiring legal administrative assistants in Princeton and Voorhees.",
    'agioffre@cuddyfeder.com': "I saw Cuddy & Feder is in the first cohort of the Business Council of Westchester's AI Intensive this year.",
    'cwarren@frblaw.com': "I saw you opened the firm's Newark office in May to run as its AI-native incubator.",
    'jdamiano@saxadvisorygroup.com': "I saw SAX brought in Scheidel, Sullivan & Lanni, Sierra Financial and Owen J. Flanagan in January.",
    'glennjpacc@thalleindustries.com': "I noticed Thalle signed up for the first cohort of the Westchester Business Council's AI Intensive.",
    'briant@investmenttitle.com': "I saw Investment Title has a closing and customer service role open right now.",
    'mark@blueislandhomesny.com': "I saw you opened the Greenvale office in May and started a commercial division in July.",
    'james.pellen@hertzherson.com': "I saw Coopersmith Simon & Vogel joined Hertz Herson in January and is moving into a new Garden City office.",
    'pmorris@signaturepremier.com': "I saw Signature Premier opened its 23rd Long Island office, in Roslyn, back in May.",
    'mcohen@tworiverstitle.com': "I saw Two Rivers is hiring an order entry coordinator and a disbursement officer.",
    'gschor@protegrityadvisors.com': "I saw Protegrity moved its headquarters in June and has a paralegal role open.",
    'jsweeney@parkmadisonpartners.com': "I saw Park Madison announced in July that it's growing capital advisory under Brian Di Salvo.",
    'johnvarghese@firstflagrealty.com': "I saw New Hyde Park passed a law in August that turns every rental occupancy permit into a one-year renewal.",
    'edmcniffjr@mcniffrealestate.com': "Poughkeepsie is on the state lead rental registry now, so older multi-unit rentals there need a lead-safe certificate every three years.",
    'kzama@aol.com': "I saw KZA is expanding into Westchester.",
    'vanessa@bluewolfcapital.com': "I saw you took the CFO seat at Blue Wolf this year, with Anne Bailey and Paul Claro joining on the operating side too.",
    'sreilly@oneilllogistics.com': "I saw O'Neill is putting 24 Robust.AI Carter robots to work in Monroe and Savannah this quarter.",
    'pfallon@csgpartners.com': "I saw CSG rolled out its post-transaction ESOP services in April and brought on Steve Suckow to run client services.",
    'droth@rrbb.com': "I saw Gail Rosen's practice joined RRBB last December, along with two new partners in Somerset.",
    'steveb@botwinick.com': "I saw Abrams & McKeever joined Botwinick this year, and that you grew Rochelle Park and opened Boca Raton.",
    'samah@megatitle.com': "I saw Mega Title has a production role posted that asks for AccuTitle experience.",
    'rguzior@bstco.com': "I saw the Gallagher Flynn merger closed in August, and that the integration includes technology upgrades.",
    'jpavlis732@aol.com': "I saw Eatontown rewrote its certificate of occupancy rules in August, and a broker now can't rent a unit until the CO is issued.",
    'katora@katorarealty.com': "I saw Bradley Beach passed a lead paint ordinance in May that puts landlords and their agents on the hook for an inspection every three years.",
    'mark@paschrealestate.com': "Bradley Beach's new lead paint chapter from May makes the rental agent responsible for a lead inspection every three years.",
    'cvasquez@cornellpace.com': "I saw New Rochelle is on the state's new lead rental registry, so pre-1980 rentals there need a lead inspection every three years.",
    'ar@guardhill.com': "I saw GuardHill is hiring processors and underwriters.",
    'esther@silverarealtyco.com': "Eatontown's new CO ordinance from August names the broker as liable on any rental that changes hands without a certificate.",
    'dbrus@riserealestatenj.com': "I saw South Amboy passed a lead paint ordinance in June that requires an inspection at every tenant turnover, with the agent liable.",
    'lrose@fleetwoodrealty.com': "Westchester County told Mount Vernon landlords in August to register pre-1980 rentals with Lead Safe NY and pass an inspection every three years.",
    'doublecrealty@aol.com': "I saw the county's August notice that Yonkers landlords have to register older rentals on the state lead registry.",
    'shawsold@gmail.com': "Yonkers is one of the ZIPs on the state lead rental registry, so owners there now owe a lead inspection every three years on pre-1980 units.",
    'dallingrealestate@gmail.com': "I saw the August notice that Mount Vernon rentals built before 1980 now go on the state lead registry.",
    'joncarrealty@yahoo.com': "I saw Beacon opted into Good Cause Eviction, so landlords there need a stated reason to evict or turn down a renewal.",
    'gregberardi@berardirealty.com': "I saw Kingston rentals now need a lead certificate every three years under the state registry, on top of Good Cause Eviction.",
    'amodiorealestate@gmail.com': "Kingston landlords picked up two new rules this year, the state lead registry and the Good Cause Eviction cap.",
    'jordan@kaled.com': "I saw HPD shows two of the 52 buildings Kaled manages with registrations that lapsed and weren't renewed.",
    'dwollman@gumleyhaft.com': "I saw HPD shows two of the 58 buildings Gumley Haft manages with registrations that lapsed.",
    'dion@blueowlglobal.com': "I saw HPD shows one of the 46 buildings Blue Owl manages with a registration that lapsed and wasn't renewed.",
    'jgagliardi@mspc.cpa': "I saw MSPC is hiring a staff accountant.",
    'doug@lanzoplumbingandsewer.com': "I saw the office runs 9 to 5 on weekdays, and a few customers last fall said they had trouble getting a call back.",
    'jrallo@efhutton.com': "I saw E.F. Hutton made Geoffrey Liddy COO in June to build out operations and compliance.",
    'cbernstein@cbtitlegroup.com': "I saw CB Title is hiring a title production and settlement specialist.",
    'tknych@fustcharles.com': "I saw Stephen J. Flood's Latham practice joined FustCharles in January.",
    'mrollins@krscpas.com': "I saw Kreinces Rollins & Shanker is hiring a bookkeeper.",
    'azuckerman@soundcorecap.com': "I saw Soundcore closed Fund III at $450M in February, with TreeServe and Reliable Energy Partners both adding on.",
    'amantel@truarcpartners.com': "I saw TruArc closed Fund V at $1.2B in July, above the $1.1B target.",
    'skapoor@moderawealth.com': "I saw you joined Modera as COO in July, the same summer as the NorthStar and Ferrentino deals.",
}

SENT = re.compile(r'(?<=[.!?])\s+')


def split_intro(p1):
    """Intro = sentences up to the one naming Hoboken, plus a following 'We ...' sentence. Rest = old line."""
    parts = SENT.split(p1.strip())
    i = next(n for n, s in enumerate(parts) if 'Hoboken' in s)
    if i + 1 < len(parts) and parts[i + 1].startswith('We '):
        i += 1
    return ' '.join(parts[:i + 1]), ' '.join(parts[i + 1:])


def main():
    src = Path(sys.argv[1])  # keep48.json: the 48 kept drafts as drafted (to, subject, body)
    rows = json.load(open(src, encoding='utf-8'))
    spec_p = HERE / 'signal-update.json'
    spec = json.load(open(spec_p, encoding='utf-8'))
    upd, msgs, fails = [], [], 0
    for o in rows:
        line = LINE[o['to']]
        paras = o['body'].split(NL + NL)
        intro, old = split_intro(paras[1])
        paras[1] = intro + ' ' + line
        body = (NL + NL).join(paras)
        upd.append({'to': o['to'], 'subject': o['subject'], 'body': body, 'expect': old})
        msgs.append(body)
        bad = check_voice(o['subject'], body)
        if bad:
            fails += 1
            print('VOICE', o['to'], bad)
    for o, sh in zip(rows, batch_boilerplate(msgs)):
        if sh > MAX_BATCH_SHARE:
            fails += 1
            print('BATCH %.0f%%' % (sh * 100), o['to'])
    missing = set(LINE) - {o['to'] for o in rows}
    if missing:
        print('unused lines', missing)
    spec['update'] = upd
    json.dump(spec, open(spec_p, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    print(len(upd), 'rewrites staged,', fails, 'voice/batch flags')


if __name__ == '__main__':
    main()
