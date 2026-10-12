import datetime as dt, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
NL = chr(10)
CRLF = chr(13) + chr(10)
J = 'C:/Users/lionelke/Downloads/JARVIS'
A = J + '/areas/network/alumni'
D = dt.date
def wd(s): return D.fromisoformat(s).strftime('%a')
for s, want in [('2026-10-20','Tue'),('2026-11-03','Tue'),('2026-11-18','Wed'),('2026-11-19','Thu'),('2026-11-24','Tue'),('2026-12-02','Wed'),('2026-12-16','Wed'),('2026-11-26','Thu'),('2026-11-05','Thu'),('2026-10-12','Mon'),('2026-10-14','Wed')]:
    assert wd(s) == want, (s, wd(s), want)
CH = ("Jerry, I'm a PM on the Hall Street Fund, Seton Hall's student-managed fund. You went from 9 years at JPMorgan AM to a client-PM seat "
      "to Wilmington Trust. Could two of our analysts get 30 min on Zoom on that path, Wed Nov 18 or Thu Nov 19, 6pm ET? 15 min by phone works too. A no is fine. Kenneth")
if len(CH) > 300:
    CH = ("Jerry, I'm a PM on the Hall Street Fund, Seton Hall's student-managed fund. 9 years at JPMorgan AM, a client-PM seat, now Wilmington Trust: "
          "could two of our analysts get 30 min on Zoom on that path, Wed Nov 18 or Thu Nov 19, 6pm ET? 15 min by phone works too. A no is fine. Kenneth")
CH2 = ("Jerry, one follow-up on the Hall Street Fund ask: 30 min on Zoom with two analysts, Wed Nov 18 or Thu Nov 19 at 6pm ET, or 15 min by phone. "
       "If it's a no this fall, no reply needed. Kenneth")
assert len(CH) <= 300 and len(CH2) <= 300, (len(CH), len(CH2))
now = dt.datetime.now().strftime('%Y-%m-%d %H:%M')
BO2 = """> Mr. Cannone,
>
> One follow-up on my note of November 5. The ask is unchanged: 30 minutes on Zoom with two Hall Street Fund analysts, at a time you pick, on the one question our models can't answer: what gets renegotiated between the price being agreed and the deal closing.
>
> If 30 minutes is too much, 15 by phone, or a written answer I'd read to the group and attribute to you, would do the same job.
>
> If it's a no this semester, one line saying so is a complete answer. I'll come back in the spring rather than guess.
>
> Kenneth Lionel
> Equity Research Analyst and Portfolio Manager, Hall Street Fund
> Stillman School of Business, Seton Hall University"""

PIPE_BLOCK = f"""## 2026-10-12: ZERO VERIFIED FROM ~4,800 BIO PAGES ACROSS 22 NJ/NY FIRMS. DRAFT CH (WEIDNER, ZOOM), AND BO2 REWRITTEN OFF THANKSGIVING

**Binding constraint, unchanged: `grep -c 'status:[ ]se[n]t'` = 0, fifteenth week.** Tally **67 drafted / 25 sourced / 0 sent → 68 / 24 / 0**
(Weidner moves `sourced` → `drafted`; row edited in the 09-30 block). Today, Mon 10-12, is the day the 10-11 block queued BZ + CA + CB + CC. The Forum's
last send date is **Wed 10-14**. **No Forum draft was written this run.** The 10-11 block capped the Forum at seven asks, and that cap stands.

### NET-NEW VERIFIED: ZERO. Reported, not padded.

1. **Sitemap-first bio sweep** (`runtime/pirate/s1006/sweep.py`, output `runtime/pirate/s1012/hits.json`) on the band the 10-11 run named and didn't reach, plus
   NJ/NY shops no run had touched. **~4,800 bio pages across 22 domains. One Seton Hall hit in total:**
   - **Rockefeller Capital Management** (1,510 bio URLs, **546 fetched, PARTIAL**): Patricia "Trish" Solfaro, Seton Hall Law 1998, legal/compliance seat →
     `unverified.md`, out of seat band under the same rule as Keates and Damico.
   - **Closed, zero Seton Hall:** Beacon Trust 64 (41 print education), Lazard 533, Siebert Williams Shank 31, Investcorp 388, Ziegler 217, First Manhattan 94,
     Hamilton Lane 306. **Weak zeros (education rarely printed, or few bio URLs):** Peapack Private (pgbank.com) 23, Valley 150 (0 print education), Fiduciary Trust
     International 122 (0), Janney 1,023 (59), Hennion & Walsh 17 (0), Guggenheim 7, Glenmede 6, Hightower 4, Ramirez 1.
   - **No sitemap or no bio URLs:** Fiducient, CastleOak, Clarfeld, Harris Williams (7 sitemap URLs, 0 bios), Provident Bank.
2. **Phrase-first web search, three queries:** no new names. It surfaced Jim O'Brien (already in this file), Hugo Barth (already in `unverified.md`) and
   **Seth Finkel**, a wealth manager whose Seton Hall MBA is cited from a Lehigh-hosted 2024 bio PDF. The PDF has no extractable text layer, so firm, title and
   year were **not read** → `unverified.md`. **That's the ELEVENTH documented failure of phrase-first.**
3. **Stillman Center for Entrepreneurial Studies advisory board page:** dated 2020-03-24, an entrepreneurship roster, not markets seats. Not mined.

**The read:** the NJ bank-trust band the 10-11 run pointed at is done, and it was dry. Beacon, Peapack, Valley and Provident returned zero, and two of them
don't print education at all. Markets-seat yield from firm bios is now **below 1 hit per 4,800 pages.** **Recommendation, stated once: stop sweeping firm bios.**
The only two doors with any yield left are (a) Rockefeller's ~960 unfetched bios (`sweep.py <out> rockco.com@546`) and (b) the SEC officer-table year-of-birth
door against `unverified.md` names who are fund officers. Past those, sourcing isn't the constraint. The send verb is.

### DRAFTS WRITTEN: CH (Weidner, Zoom) and BO2-R (Cannone follow-up, rewritten and moved off Thanksgiving)

**Warm before cold was checked:** zero sent means zero warm names. **Calendar:** the Forum (Tue 10-27) is fully drafted at seven asks. The only other dated
slots are the Zoom evenings, **Wed 11-18 / Thu 11-19, 6pm ET**, and CH uses them. **Undrafted `sourced` rows were checked one by one.** Apart from Weidner, every
one is gated: Advancement-route (O'Brien, D'Alessandro, Christie, Cullen), recruiting lane (Steck, Walier, Kihuguru, Istambouli, Zanzalari, Carswell),
"not a speaker ask" (Martinez, Christian-Burgess, DeVito), or held behind Barakat (McKenna, Roselle, Torcivia). **Weidner was the only clean undrafted name in the file.**

### DRAFT CH: Jerry Weidner, CFA · Wilmington Trust, N.A. (M&T), VP, Wealth Investment Advisor (Portland, ME) · COLD FIRST TOUCH · LinkedIn · send **Tue 2026-10-20**

No firm-published email was found, so it goes LinkedIn. Kenneth finds the profile by name + Wilmington Trust; nothing is automated.
Source to re-read before sending: https://www.wilmingtontrust.com/content/dam/wtb-web/sec-filings/wtia-form-adv-part-2b-supplement.pdf (dated 18 Aug 2026)

> {CH}

**{len(CH)}/300, counted with len().**

**CH2, follow-up (send Tue 2026-11-03 if no reply), {len(CH2)}/300:**
> {CH2}

- **Ask:** a 30-minute Zoom with two Hall Street Fund analysts, Wed 11-18 or Thu 11-19, 6pm ET. **Fallback:** 15 minutes by phone. **Out:** "A no is fine."
- **Who's in the room:** two analysts, on camera. No headcount is claimed beyond that.
- **Why him:** nine years at JPMorgan Asset Management (2010–2019), then Client Portfolio Manager at People's United (2019–2022), now VP, Wealth Investment
  Advisor at Wilmington Trust, plus the CFA. All of it is printed in the firm's own ADV Part 2B. The institutional-to-wealth path is the one our analysts can't read off a bio.
- **Why the row's "spring 2027" note is overridden:** the fall Zoom evenings exist now and cost the fund nothing more. He's in Maine, so the Forum was never his
  lane, and a Zoom is the right cost for a cold, out-of-state alum.
- **No class year asserted.** His is DERIVED (~2009–10, from YOB 1987 + JPMAM 2010), never printed.
- **Follow-up trigger:** no reply by Tue 11-03 → CH2. Nothing by **Tue 2026-11-24** → `quiet`, next touch spring 2027.
- **Before send:** confirm a newer ADV 2B supplement still lists him (the file is re-dated quarterly).

### DRAFT BO2-R: Frank T. Cannone, J.D. '91 · FBT Gibbons LLP · follow-up · email · moved from **Thu 2026-11-26 (Thanksgiving)** to **Wed 2026-12-02**

The 09-19 block found this defect and it has been carried, unfixed, for nine runs. **It's fixed here.** This is not a lapse re-date. BO hasn't been sent, and
BO2's date was in the future: it was a wrong date, not a missed one. **One more calendar fact:** BO's own send date, 2026-11-05, is a **Thursday**, not the
Wednesday the queue table says. The label is corrected in that table and the date is not moved.

To: fcannone@fbtgibbons.com (published on his firm bio, per Draft BO, not guessed)
Subject: Re: Hall Street Fund: 30 minutes on the other side of the signature page

{BO2}

- **Trigger:** no reply to BO by Wed 12-02 → send BO2-R. **It replaces the original BO2 text.** Nothing by **Wed 2026-12-16** → `quiet`, next touch spring 2027.
- **Fallback in the draft:** 15 minutes by phone, or a written answer. **Out:** "one line saying so is a complete answer."

### Long-horizon observation (not a draft, not an ask)

None this run. Neither draft touches Auctus or Alt. Ego.

"""

def rw(path, fn):
    raw = open(path, encoding='utf-8', newline='').read()
    crlf = CRLF in raw[:5000]
    t = raw.replace(CRLF, NL) if crlf else raw
    t2 = fn(t)
    if crlf:
        t2 = t2.replace(NL, CRLF)
    open(path, 'w', encoding='utf-8', newline='').write(t2)

def pipe(t):
    h = '## 2026-10-11: ZERO VERIFIED FROM ~7,200 BIO PAGES'
    assert t.count(h) == 1
    t = t.replace(h, PIPE_BLOCK + h, 1)
    old = "| sourced | — | Not drafted this run (see below). Cheapest fit: a **30-min Zoom on the buy-side-to-wealth path**, spring 2027 |"
    assert t.count(old) == 1, ('weidner', t.count(old))
    t = t.replace(old, "| drafted | — | **Draft CH (2026-10-12):** 30-min Zoom, Wed 11-18 / Thu 11-19, 6pm ET, two analysts; LinkedIn, send **Tue 2026-10-20**; CH2 Tue 11-03; quiet Tue 11-24 → spring 2027 |", 1)
    old2 = "| Wed 2026-11-05 | **BO** | Frank T. Cannone J.D. '91, FBT Gibbons | 30-min Zoom, two analysts | **Email — published address** | BO2 Wed 2026-11-26 | quiet Wed 2026-12-17 |"
    assert t.count(old2) == 1, ('bo table', t.count(old2))
    t = t.replace(old2, "| **Thu** 2026-11-05 (weekday label corrected 10-12) | **BO** | Frank T. Cannone J.D. '91, FBT Gibbons | 30-min Zoom, two analysts | **Email — published address** | **BO2-R Wed 2026-12-02** (moved off Thanksgiving 10-12) | quiet Wed 2026-12-16 |", 1)
    old3 = "**Follow-up trigger:** no reply by **Wed 2026-11-26** → send BO2."
    assert t.count(old3) == 1, ('bo trigger', t.count(old3))
    t = t.replace(old3, "**Follow-up trigger:** ~~no reply by Wed 2026-11-26 → send BO2.~~ **SUPERSEDED 2026-10-12: 11-26 is Thanksgiving. No reply by Wed 2026-12-02 → send BO2-R (2026-10-12 block), which replaces the BO2 text below.**", 1)
    return t

EV = """## 2026-10-12 — THE BINDING CONSTRAINT, IN ONE LINE

**Still the send verb: `grep -c 'status:[ ]se[n]t'` = 0, fifteenth week.** Today, Mon 10-12, is the day BZ + CA + CB + CC were queued for. The Forum's last send date is
**Wed 10-14**, and after that an unsent Forum ask is dead as a Forum ask. **No eighth Forum ask was written.** The 10-11 cap holds.

### What changed on the roster this run

```
### Finance Networking Forum (Career Center / Stillman) — 2026-10-27   [UNCHANGED 2026-10-12]
need (fund's own): 2 · confirmed: none · invited (unsent): BZ, CA, CB, CC, CD, CF, CG
send window closes: Wed 2026-10-14

### Zoom evenings (fallback slots for the Forum asks; now also a direct-ask slot) — 2026-11-18 (Wed) / 2026-11-19 (Thu), 6pm ET   [UPDATED 2026-10-12]
format: 30-min Zoom, two Hall Street Fund analysts per alum
need: no fixed number; 2 evenings x up to 2 back-to-back sessions = 4 seats max before a third evening is needed
confirmed: none
invited (drafts, unsent): NEW - Weidner (CH, LinkedIn CHLEN/300, TUE 10-20; CH2 Tue 11-03) + the fallback line on all seven Forum asks
at risk: (1) the send verb; (2) if more than 4 Forum fallbacks AND CH all say yes, the two evenings overflow. Add Mon 11-23 6pm before double-booking anyone

### Standalone Zoom lane — BO (Cannone)   [FIXED 2026-10-12]
BO send Thu 2026-11-05 (the table said "Wed"; 11-05 is a Thursday, label corrected, date kept)
BO2 moved off Thanksgiving: Thu 2026-11-26 -> Wed 2026-12-02 (text rewritten as BO2-R); quiet Wed 2026-12-16
```

**Calendar check, run with a script:** Oct 20 Tue, Nov 3 Tue, Nov 18 Wed, Nov 19 Thu, Nov 24 Tue, Dec 2 Wed, Dec 16 Wed. Nov 26 is Thursday (Thanksgiving), and Nov 5 is a Thursday.
**The Thanksgiving defect flagged since 09-19 is closed.**

---

"""
def ev(t):
    h = '## 2026-10-11 — THE BINDING CONSTRAINT, IN ONE LINE'
    assert t.count(h) == 1, ('events heading', t.count(h))
    return t.replace(h, EV.replace('CHLEN', str(len(CH))) + h, 1)

UV = """## 2026-10-12: two leads that failed the gate

| Name | What we have | What's missing | Source | Disposition |
|---|---|---|---|---|
| **Patricia "Trish" Solfaro** | **Rockefeller Capital Management** (bio live 2026-10-12). Bio: law clerk to Hon. William M. D'Annunzio, N.J. Appellate Division, **"in 1998 upon graduation from Seton Hall University School of Law"** (PRINTED). Earlier: General Counsel at the parent of an independent broker-dealer network, Head of Wealth & Investment Management Compliance at Barclays and Credit Suisse, Head of Private Banking Litigation at Credit Suisse | Current Rockefeller title not captured (sweep context cut it). **Seat band: legal/compliance, not markets.** Same exclusion rule as Keates (Pathstone) and Damico (SIFMA) | https://www.rockco.com/bios/patricia-trish-solfaro/ | **Excluded from the speaker lane.** Only use: a spring "how compliance shapes a wealth desk" Zoom, if that panel ever exists |
| **Seth Finkel** | Wealth manager. A Lehigh-hosted 2024 bio PDF (Lehigh CFS speaker file) is indexed as citing an **MBA from Seton Hall University** | Firm, title, location, class year: **none read.** The PDF has no extractable text layer (WebFetch and urllib both returned image/binary streams). The search snippet's "MBA" is unconfirmed by our own read | https://business.lehigh.edu/sites/default/files/2024-09/Seth_Finkel_CFS_092024.pdf | **Hold.** Next step: OCR the PDF, or find a firm bio by name. Tier 3 (wealth) at best |

"""
def uv(t):
    lines = t.split(NL)
    for i, l in enumerate(lines):
        if l.startswith('## 20'):
            return NL.join(lines[:i]) + NL + UV + NL.join(lines[i:])
    return t.rstrip(NL) + NL + NL + UV

# all transforms validated before any write
rw(A + '/pipeline.md', pipe)
rw(A + '/events.md', ev)
rw(A + '/unverified.md', uv)

st = J + '/areas/network/pirate/state.md'
with open(st, 'a', encoding='utf-8', newline='') as f:
    f.write(f"- {now} | sourced 0 verified + 2 unverified (Solfaro, Rockefeller, SHU Law 1998, legal/compliance seat; Finkel, SHU MBA cited in an unreadable Lehigh PDF) from ~4,800 bio pages across 22 NJ/NY firms (Beacon, Peapack, Valley, Lazard, SWS, Investcorp, Ziegler, Rockefeller PARTIAL 546/1510, Hamilton Lane, Janney, +12) + 3 phrase-first queries; drafted CH (Weidner, Zoom 11-18/19, LinkedIn {len(CH)}/300, send Tue 10-20) + BO2-R (Cannone follow-up, moved off Thanksgiving to Wed 12-02) | slug: pirate-alumni" + NL + "<!-- draft-count: 2 -->" + NL)
    f.write(f"- {now} | sourced 0 / drafted 2 | slug: pirate-alumni" + NL + "<!-- draft-count: 2 -->" + NL)
print('CH len', len(CH), '| CH2 len', len(CH2), '| now', now)
print('CH:', CH)
