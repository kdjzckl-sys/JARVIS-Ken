# pirate — 2026-10-02 — The Forum is dated, and the sitemap sweep

**Run type:** source + draft (daily alumni pass, Hall Street Fund)
**Date run:** Friday 2026-10-02 (weekday checked)
**Files written:** `areas/network/alumni/pipeline.md` · `areas/network/alumni/events.md` · `areas/network/alumni/unverified.md`
(`areas/network/pirate/state.md` is left to the parent, per the launching instruction)
**Entities (no wiki pages exist yet; plain text so no dangling links):** Hall Street Fund · Seton Hall University · Stillman School of Business

---

## Headline

**2 net-new verified, 6 net-new unverified, 8 refusals/exclusions, 1 unverified row updated, 2 drafts (each with a follow-up; BZ also has a
post-acceptance message).** Below the 5–10 target. About 6,500 firm bios across 30+ firms produced 14 Seton Hall hits, and only 2 cleared the
gate. Nothing was padded.

**The event finding matters more than the sourcing:** Seton Hall's **Finance Networking Forum is Tuesday, October 27, 2026, 6:30–8:30pm, Jubilee
Hall Atrium.** The CRM has carried it since August as "early October, unconfirmed". It's the one dated event this fall that needs no room
booking. Alumni are already coming to it for free, and the fund has zero names attached. Both drafts work backward from it.

**The constraint, stated once: `0 sent`, eleventh consecutive week.**

## What entered the pipeline (2)

| Name | Seat | Tie | Year handling |
|---|---|---|---|
| **John Ogrodnick** | **Executive Director, Investment Team, HPS Investment Partners, New York.** 30 years at Guardian Life (structured CRE investments, CRE loan production, CRE asset management; Senior Director), joined HPS 2024. Tier 4 | BS Accounting, SHU, printed by HPS | **~1994, derived** from the HPS-printed 30-year Guardian career ending 2024. FINRA's only John Ogrodnick is a Michigan retail rep, refused as a namesake |
| **Cathleen C. Mack** | **Chief Compliance Officer, Solomon Partners, NYC.** UBS Securities 15 yrs (ED, business risk management), Merrill Lynch before that. Tier 5 | BS Physics, SHU, printed by Solomon | **~1998–99, derived**: FINRA CRD 3171923, Series 7 3/26/1999, first registration Merrill Lynch 3/29/1999, which matches the bio |

**No draft asserts either year.**

## The door: sitemap-first bulk bio sweeps

Pull `sitemap.xml` (or the nested people sitemap), keep the bio URLs, fetch everything, grep once. Positive control on every batch: in the largest
one, 3,421 of 4,785 pages carry "universit", so a zero means zero. **Closed with real zeros:** Brown Advisory 769, Cohen & Steers 65, Allspring 283,
Oppenheimer 286, Lazard 419, Mesirow 334, Warburg 459, Stone Point 238, Moelis 208 (the sitemap gets past what blocked the 10-01 run), PWP 141,
Siguler Guff 151, Golub 135, Kelso 70, Fortress 62, Ladenburg 49, Drexel Hamilton 36, Peapack Private 23, NYLIM/Principal 40. **Hits:** HPS,
Solomon, KKR ×2, General Atlantic ×2, Ramirez AM ×2, Tradeweb, DWS, Loop, Stephens, Olden Lane. **Partial, not closed:** William Blair 286/639. **Weak
zero:** BNY Investments/Pershing (JS shell). **Blocked:** Carlyle, Centerview, D.A. Davidson, Gabelli, MSIM (403); Neuberger (429); Guggenheim, KBW (no
sitemap); BBH (login).

**Yield, measured:** ~14 Seton Hall hits per 6,500 bios at national managers and banks, and about 1 in 7 of those clears both seat and gate. The big-
firm bio estate is now near-exhausted for this school. The next door has to be NJ-dense (bank treasury/ALM desks, NJ RIAs' firm-hosted 2Bs), not
bigger national rosters.

## Refused (recorded so nobody re-derives them)

**Louis A. Sarno** is phrase-first false positive #11, with a new mechanism: the search engine **stitched two adjacent bios**. Sarno is Fordham; the
Seton Hall MBA on that page belongs to CCO Sigismondi. **Kenneth Windheim:** the search claimed a tie, but Marketscreener shows GWU/NYU. Also the
FINRA Ogrodnick namesake, and on seat: Bersch (KKR corporate real estate), Bexiga (DWS board), Carpenter (GA security), Wright Harris (Loop HR),
Taitt (Stephens marketing).

## Unverified (6), each blocked on class year

Finck (Ramirez AM fixed-income client service, B.S. Finance), Sigismondi (Ramirez CCO, Stillman MBA), Naik (General Atlantic, Head of Credit
Investment Ops, Stillman MBA), Longo (KKR Private Markets Finance, B.S. Accounting; one anchor only), Bennett (HPS ED, SHU Law), Prezioso (Olden Lane
Partner, SHU Law). Friedman (Tradeweb) is updated in place: now CLO.

## Drafts (2), both anchored to the Forum, Tue Oct 27

**The gap that set priority:** the Forum is the only dated event in the next eight weeks that doesn't depend on Bethany Hall 118 (unbooked, ninth
run), and the fund has zero confirmed alumni for anything. Warm-before-cold had nothing to act on: zero sends means zero replies, and the structural
warm doors are closed by the file's own rules (Zanzalari is extro's; O'Brien and D'Alessandro need Advancement, which would be a sixth internal door; Mak
is under the PGIM one-note lock; Galan has a freshness flag).

| Draft | Target | Channel | Send | Ask | Fallback | Follow-up |
|---|---|---|---|---|---|---|
| **BZ** | John Ogrodnick, HPS | LinkedIn **295/300** (URL published by HPS) | **Wed 2026-10-07** | 20 min with two analysts at the Forum, 6:30pm, Tue 10-27 | 30-min Zoom Wed 11-18 / Thu 11-19 6pm, or 15 | BZ2 (211/300) Wed 10-14 |
| **CA** | Cathleen C. Mack, Solomon Partners | Email to the firm-published address | **Thu 2026-10-08** | 20 min with two analysts at the Forum, Tue 10-27 | same Zoom slots, or 15 | CA2 Wed 10-14 |

Why them: Ogrodnick sees the **loan** side of the CRE exposure the equity book only sees from the equity side. Mack can tell analysts who publish
research and trade a real book **where the compliance lines sit** (MNPI, personal trading, restricted lists), and she got there from a physics degree.
Both drafts are in `pipeline.md` under the 2026-10-02 block.

## Also found on the SHU events feed (intel, not asks)

- **Stillman Alumni Networking Reception NYC, Thu 10-29, 6pm, Le District, 225 Liberty St** ($15 young alumni / $25). It's an alumni event, and nothing
  says students attend. No draft points at it.
- **Blue Owl Capital campus panel, Thu 10-15, 5:30–7pm, Jubilee Atrium**, on 2027 internships. That's recruiting intel for hunter/outcry.

## For Kenneth (one check, two sends)

1. Before BZ/CA go out, confirm how an outside alum registers for the Oct 27 Forum (Career Center desk or Handshake). It's a check, not an email.
2. Send BZ Wed 10-07 and CA Thu 10-08. If either slips past Wed 10-14, the Forum lead time is gone and the ask becomes Zoom-only.

**Zero sends, zero automation, no LinkedIn action, no login, no constructed email.** Auctus / Alt. Ego: none noted.
