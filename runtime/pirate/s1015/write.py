import os, datetime
P = 'areas/network/alumni/'
CR = chr(13)
LF = chr(10)
CRLF = CR + LF


def rd(f):
    b = open(f, 'rb').read().decode('utf-8')
    return b, (CRLF if CRLF in b else LF)


def wr(f, s, nl):
    s = s.replace(CRLF, LF)
    if nl != LF:
        s = s.replace(LF, nl)
    open(f, 'wb').write(s.encode('utf-8'))


CK = "Mr. Mak, I'm an analyst at Seton Hall's Hall Street Fund ($155k student-managed). You manage EM debt for Non-Japan Asia at PGIM, down the road in Newark. 30-min Zoom with two of our analysts, Tue 12/1 or Thu 12/3, 6pm ET? 15 min works too; a no is fine. Kenneth Lionel"
CK2 = "Mr. Mak, one follow-up on a 30-min Zoom with two Hall Street Fund analysts, Tue 12/1 or Thu 12/3, 6pm ET. If December is full, a 15-min call in the spring works, or a no. Thanks either way. Kenneth Lionel"
CL = "John - Kenneth Lionel, analyst and PM at the Hall Street Fund, Seton Hall's student investment fund ($155k). 30 years in structured CRE at Guardian, now on HPS's investment team. 30-min Zoom with two of our analysts, Tue 12/1 or Thu 12/3, 6pm ET? 15 min works too. No is fine."
CL2 = "John - one follow-up on 30 minutes over Zoom with two Hall Street Fund analysts, Tue 12/1 or Thu 12/3 at 6pm ET, or 15 if easier. If now is the wrong time, I'll ask once in the spring."
n = {k: len(v) for k, v in dict(CK=CK, CK2=CK2, CL=CL, CL2=CL2).items()}
assert all(v <= 300 for v in n.values()), n
print(n)

# ---- pipeline
s, nl = rd(P + 'pipeline.md')
old = "| sourced | — | **NOT drafted this run, deliberately** — one net-new cold touch was the cap and it went to Harnischfeger on geography. **Most senior of the three undrafted PGIM seats; draft next run** |"
assert s.count(old) == 1, 'mak row'
s = s.replace(old, "| drafted (CK, 2026-10-15, **HELD behind the PGIM one-note lock**) | — | **CK written 2026-10-15, not sendable until BU or BW resolves** (reply, decline or `quiet`). Earliest send Thu 2026-10-29. Re-check the title conflict the week of send; CK asserts no title, only the printed EM-debt / Non-Japan Asia responsibility |")
old2 = "| drafted | — | **Draft BZ**, LinkedIn 295/300, **send Wed 2026-10-07** |"
assert s.count(old2) == 1, 'ogrodnick row'
s = s.replace(old2, "| drafted | — | **Draft BZ**, LinkedIn 295/300, **send Wed 2026-10-07**. **2026-10-15: BZ's Forum ask died with the 10-14 window. If BZ was never sent, CL (Zoom-only, Wed 10-28) replaces it. If BZ went out, CL is void and BZ2 stands** |")
s = s.rstrip(LF + CR) + f"""

---

## 2026-10-15: ZERO VERIFIED AGAIN (~627 NEW BIO PAGES, ~65 SEARCHES, TWO WORKERS). DRAFTS CK (MAK, HELD) AND CL (OGRODNICK, FORUM-TO-ZOOM CONVERSION)

**Binding constraint, unchanged: `grep -c 'status:[ ]se[n]t'` = 0, sixteenth week.** The Forum's last send date was yesterday, Wed 10-14. Any Forum ask
still unsent is now dead *as a Forum ask*. Its Zoom fallback line still works. Tally: Mak moves `sourced` → `drafted` (held).

### NET-NEW VERIFIED: ZERO. Reported, not padded.

1. **Bio sweep** (`runtime/pirate/s1006/sweep.py` → `runtime/pirate/s1015/`), 13 NJ/NY domains no run had touched: Academy Securities 23 bios, Drexel Hamilton 9,
   Cabrera Capital 9, Brown Advisory 270 of 935, Royce 51, Clear Street 43, Marex 162 (0 print education), TP ICAP 51. **0 Seton Hall hits.** No sitemap or 0 bio
   URLs: KBRA, MacKay Shields, Argent, WisdomTree, Egan-Jones. Rockefeller resumed at offset 1044: the sitemap now carries 523 bio URLs, not 1,515, so the
   offset overran it and **0 were fetched. Rockefeller is still PARTIAL.**
2. **Press-release worker** (~37 searches and fetches across wires, phrase variants, trade press, STANY, Securities Finance Symposium, ADV 2B): 1 net-new near-miss
   (Toscano → `unverified.md`) and 10 already-known re-hits. **John Melvin (HIMCO) is a false lead:** the Lehigh PDF prints NYU Stern and Lehigh, not Seton Hall.
3. **Speaker-bio worker** (~28 searches and fetches across conference pages, podcasts, PM prospectus bios, Regents pages, Stillman news): 1 net-new (Keim → `unverified.md`,
   out of seat band), 9 re-hits. Opal and Markets Group speaker pages aren't indexed by the search tool, so this surface needs a direct sitemap fetch or interactive
   browsing, not more free-text search.
4. **BrokerCheck identity check on Toscano:** the only "Anthony John Toscano" record (CRD 2153019) was at retail brokers from 1991 to 1994 and is not currently
   registered. It doesn't connect to the Deutsche Bank / MUFG securities-lending career, so it **can't date him**.

### THE COLD BENCH, CHECKED AGAIN: EMPTY UNDER THIS FILE'S OWN RULES

Every undrafted `sourced` row is gated: Advancement-only (O'Brien, D'Alessandro, Christie, Cullen), the recruiting lane (Steck, Walier, Kihuguru, Istambouli,
Zanzalari, Carswell), the wealth band (McKenna, Torcivia, Tangarife, Roselle, Barakat, DeVito), or the PGIM one-note lock (Mak). No warm names exist: zero sends means
zero replies. So this run's two drafts are (a) Mak, written now and held, so it's ready the day the lock clears, and (b) a lane conversion for the strongest Forum ask
the 10-14 deadline killed. **09-19 precedent: BR/BS.** This isn't a re-dating. BZ keeps its date. CL is a different ask in a different lane, and it's valid only
if BZ never went out.

## Drafts written 2026-10-15: CK, CK2, CL, CL2. NOTHING HAS BEEN SENT. Kenneth sends every one.

**Slot.** The Wed 11-18 / Thu 11-19 evenings already hold CH, CI and CJ plus seven Forum fallbacks, so both drafts go to **Tue 12-01 / Thu 12-03, 6pm ET**, the
slot CE (Rucker) opened on 10-06. After these two it holds three of four seats. If a fourth and fifth yes arrive, open Tue 12-08 6pm before double-booking.
Dec 1 is a Tuesday and Dec 3 a Thursday (calendar script). Both evenings are clear of Thanksgiving week.

### Draft CK: Johnny Mak, PGIM (Newark, NJ), EM debt, Non-Japan Asia. 30-min Zoom with two analysts. **HELD.**

- **Channel:** LinkedIn connection note, **{n['CK']}/300**. No email or LinkedIn URL is published. Kenneth finds the profile himself. **Nothing constructed.**
- **Send:** **HELD** until BU or BW (the open PGIM note) resolves. **Earliest Thu 2026-10-29.** CK2 goes 14 days after CK. If CK2 gets no reply within 14 days, he's `quiet` and the
  next touch is spring 2027.
- **Why him:** he runs hard- and local-currency EM debt for Non-Japan Asia. The fund owns US large caps with Asian revenue and prices that exposure from the equity side only.
  He prices the sovereign and the currency. He is also the closest verified markets seat to campus in this file.
- **Fallback (cheaper):** a 15-minute call. **The out:** "a no is fine." **Title:** none asserted, because of the logged title conflict (Executive Director vs Principal).

```
{CK}
```

**CK2** (follow-up, {n['CK2']}/300):

```
{CK2}
```

### Draft CL: John Ogrodnick, HPS Investment Partners (NYC), Investment Team. 30-min Zoom. **Forum-to-Zoom conversion; void if BZ was sent.**

- **Channel:** LinkedIn connection note, **{n['CL']}/300**. HPS publishes his LinkedIn URL in its own bio record. No email is published, so none is guessed.
- **Send:** **Wed 2026-10-28**, but **only if BZ never went out.** If it did, use BZ2 and discard CL. No reply by Wed 11-11 → CL2. No reply by Wed 11-25 → `quiet`, next touch
  spring 2027.
- **Why him:** 30 years underwriting structured CRE debt, now on a private-credit investment team. When the fund looks at a REIT or a bank with CRE exposure it sees
  the equity. He sees the loan. The 10-27 Forum was the cheaper room. With that gone, a 30-min Zoom is the right cost for a cold alum.
- **Fallback:** 15 minutes. **The out:** "No is fine."
- **Freshness check before send:** the HPS team-culture page still carries his bio and title.

```
{CL}
```

**CL2** (follow-up, Wed 2026-11-11, {n['CL2']}/300):

```
{CL2}
```
"""
wr(P + 'pipeline.md', s, nl)

# ---- unverified
u, nl = rd(P + 'unverified.md')
u = u.rstrip(LF + CR) + """

## 2026-10-15: pirate daily pass. Two to unverified, one false lead logged

| Name | What we have | Missing | Source |
|---|---|---|---|
| **Anthony "Tony" Toscano** | MUFG Investor Services, **Head of Global Securities Lending Solutions**. *"currently manages the entire GSLS North American team"*. Formerly co-head, Deutsche Bank Agency Securities Lending, Americas (Global Custodian). Quote: *"Tony received a Bachelor of Arts degree from Seton Hall University"* … *"a Masters in Business Administration from the W. Paul Stillman School of Business at Seton Hall University."* Seat: market structure / securities finance, tier 5, under-asked | **Class year.** A search snippet cites a 2014 PSERS memo giving him 22 years of experience (~1992 start), but the memo URL is dead, so nothing could be quoted. The one BrokerCheck "Anthony John Toscano" (CRD 2153019, retail brokers 1991-94, not registered now) **doesn't connect to this career**, so it can't date him. NYC location comes only from an aggregator | https://www.securitiesfinancetimes.com/securitiesfinancesymposiumus/securities-finance-technology-symposium-spring-speakers.php (event 2026-05-05) |
| **James Keim** | **M.B.A. '00 (Stillman) / J.D. '01 (Seton Hall Law), printed.** EY: 25 years; led the Americas Transaction Tax practice and the East Region International Tax and Transactions practice. His gifts funded the **Stillman Trading Room renovation**; former chair of the Dean's Advisory Council; Keim Family Applied Learning Endowed Fund (2025) | **Exact current title** (paraphrased only). **Out of seat band:** transaction tax, not markets. **Not a cold ask.** He's the trading room's donor, so any contact goes through Advancement (Draft AA's door), not a new internal door | https://www.shu.edu/news/alumnus-advances-experiential-learning-at-seton-hall.html (2026-08-20) |

**Ruled out / false leads, so nobody re-chases them:** John Melvin (HIMCO): a search summary borrowed Barth's Seton Hall MBA. The Lehigh bio prints NYU Stern MBA 1996
and Lehigh B.S. 1991. "Seton Securities" (Traders Magazine) is an unrelated broker-dealer. Quentin Pace and Stephen Landry: LinkedIn-only snippets with no seat,
so they fail the gate and haven't been chased.
"""
wr(P + 'unverified.md', u, nl)

# ---- events
e, nl = rd(P + 'events.md')
anchor = "## 2026-10-13 — THE BINDING CONSTRAINT, IN ONE LINE"
assert e.count(anchor) == 1, 'events anchor'
blk = """## 2026-10-15: THE BINDING CONSTRAINT, IN ONE LINE

**Still the send verb: `grep -c 'status:[ ]se[n]t'` = 0, sixteenth week.** The Forum (Tue 10-27) send window closed yesterday with **0 confirmed of the 2 it
needs.** Any unsent Forum ask is dead as a Forum ask. **The Forum is now a show-up event for Kenneth, not a speaker slot.** The calendar's open lanes are the
two Zoom pairs below.

### What changed on the roster this run

```
### Finance Networking Forum (Career Center / Stillman) — 2026-10-27   [WINDOW CLOSED 2026-10-15]
need (fund's own): 2 · confirmed: none · invited: BZ, CA, CB, CC, CD, CF, CG (status unknown; none logged sent)
the first follow-up that lands moves to that alum's Zoom fallback; no new Forum ask is possible

### Zoom evenings A — 2026-11-18 (Wed) / 2026-11-19 (Thu), 6pm ET   [UNCHANGED]
invited (unsent): Weidner (CH), Caron (CI), Kruk (CJ) + seven Forum fallbacks · 4 seats

### Zoom evenings B — 2026-12-01 (Tue) / 2026-12-03 (Thu), 6pm ET   [UPDATED 2026-10-15]
format: 30-min Zoom, two Hall Street Fund analysts per alum · 4 seats
invited (drafts, unsent): Rucker (CE, Fri 10-16) · NEW Ogrodnick (CL, Wed 10-28, only if BZ never went out)
                          · NEW Mak (CK, HELD behind the PGIM one-note lock, earliest Thu 10-29)
at risk: (1) the send verb; (2) a 4th+ yes -> open Tue 2026-12-08 6pm before double-booking
```

Calendar check, run with a script: Oct 28 Wed, Oct 29 Thu, Nov 11 Wed, Nov 25 Wed, Dec 1 Tue, Dec 3 Thu. Nov 26 is Thanksgiving, and nothing lands on it.

---

"""
e = e.replace(anchor, blk + anchor)
wr(P + 'events.md', e, nl)

# ---- brief
os.makedirs('JARVIS/wiki/raw/agents/pirate', exist_ok=True)
bp = 'JARVIS/wiki/raw/agents/pirate/2026-10-15-pirate-alumni.md'
open(bp, 'w', encoding='utf-8').write(f"""---
agent: pirate
date: 2026-10-15
slug: pirate-alumni
mode: source + draft
---

# Pirate alumni pass, 2026-10-15

**Mode: source + draft.** **Under-delivered on sourcing: 0 net-new verified, against a target of 5 to 10.** Two drafts written (CK, CL), plus follow-ups. **Still 0 sent, sixteenth week.**

## The binding constraint

The send verb. `pipeline.md` holds about 70 drafted asks and zero `sent` statuses. The Finance Networking Forum (Tue 10-27) send window closed 10-14 with 0 of 2
speakers confirmed. More drafting doesn't move that number. Kenneth sending CE (Rucker, due **tomorrow, Fri 10-16**) and CH (Weidner, Tue 10-20) does.

## Sourcing: zero verified, and why

- **About 627 bio pages across 13 NJ/NY firms no prior run had swept:** Academy, Drexel Hamilton, Cabrera, Brown Advisory, Royce, Clear Street, Marex, TP ICAP, plus KBRA,
  MacKay, Argent, WisdomTree and Egan-Jones, which had no sitemap or no bios. **0 Seton Hall hits.**
- **About 65 web searches and fetches across two workers** (press releases and wires, conference, podcast and PM bios, Regents pages, Stillman news). Each new name
  either already sat in the files (about 19 re-hits) or failed the gate.
- **Unverified:** Tony Toscano (MUFG, Head of Global Securities Lending; SHU BA plus Stillman MBA printed; no class year) and James Keim (EY; MBA '00 / JD '01; the
  Trading Room donor; out of seat band).
- **The diagnosis.** The free-text and sitemap veins are close to exhausted for this CRM. What's left is (1) conference speaker pages that render in JavaScript or
  aren't indexed (Opal, Markets Group, CFANY, SIFMA, FIA), which need a direct sitemap fetch or an interactive session Kenneth drives, and (2) the Securities
  Finance Times speaker and interview archive, where Toscano came from.

## Drafts

- **CK: Johnny Mak (PGIM EM debt, Newark).** 30-min Zoom on Tue 12-01 or Thu 12-03, 6pm ET. LinkedIn {n['CK']}/300. **HELD** behind the PGIM one-note lock; earliest send Thu 10-29.
- **CL: John Ogrodnick (HPS, NYC).** Converts BZ's Forum ask to a 30-min Zoom on Tue 12-01 or Thu 12-03. LinkedIn {n['CL']}/300. Send Wed 10-28 **only if BZ never went out**.
- CK2 is {n['CK2']}/300 and CL2 is {n['CL2']}/300. Full text and triggers are in `areas/network/alumni/pipeline.md` under the 2026-10-15 block.

## Long-horizon observation (not an ask)

James Keim paid for the Stillman Trading Room renovation and endowed an applied-learning fund for conferences and competitions. That fund is the plausible sponsor for
Hall Street Fund competition travel, for example the CFA Research Challenge. The route is Advancement (Draft AA's door), and it's for the fund, not for any company of Kenneth's.

## Handoffs

None. No pirate contact is a 1:1 relationship yet. Tony Toscano's seat, securities lending, is also recruiting intel for outcry/hunter. It's noted here, not routed.
""")

# ---- state
st = 'areas/network/pirate/state.md'
t, nl = rd(st)
now = datetime.datetime.now().strftime('%Y-%m-%d %H:%M')
t = t.rstrip(LF + CR) + LF + f"- {now} | sourced 0 / drafted 2 | slug: pirate-alumni" + LF + "<!-- draft-count: 2 -->" + LF
wr(st, t, nl)
print('written', now)
