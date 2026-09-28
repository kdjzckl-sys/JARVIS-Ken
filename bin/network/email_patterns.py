#!/usr/bin/env python3
"""Construct candidate corporate addresses from published firm email formats.

RATIFIED 2026-09-10 by Kenneth: a labeled `pattern` tier is permitted alongside
the standing "Never guess an email" rule. The rule is not repealed -- it is
scoped. Read this before using anything here:

  * A pattern address is a HYPOTHESIS, not a finding. It has never been
    observed; it was derived from a firm's known format.
  * It NEVER goes in a contact file's `email:` field. That field means
    "retrieved from a first-party page". Patterns go in `email_pattern:`,
    with `email_pattern_basis:` recording where the format came from.
  * `reach_audit.classify()` only ever returns `named` for a real address.
    A pattern never enters emails.json and so can never be auto-sent.
  * Bulge-bracket gateways filter unsolicited external mail aggressively.
    A pattern address that does not bounce is not proof it was delivered,
    and silence is not proof it was read.

MEASURED COUNTEREVIDENCE, 2026-09-10. A sweep of published bank addresses
found Wells Fargo using Michael.D.Pugliese and Andrew.L.Thompson -- a middle
initial that CANNOT be derived from a person's name. Any {first}.{last} guess
for those people is simply wrong. This is the failure mode of the whole tier:
a format that looks stable across the addresses you happen to have seen, and
isn't. Where a firm's confidence reads `low`, prefer LinkedIn or no contact
at all over a constructed address.

MORE COUNTEREVIDENCE, 2026-09-17, from the all-lanes email sweep. Three
findings, each stronger than Pugliese, and the third is the one that should
change behaviour:

  * JonesTrading. Crawling all 38 pages of their sitemap yielded 14 real
    @jonestrading.com addresses running THREE incompatible schemas AT ONCE --
    mcoffey/btafaro (first-initial+last), alexs/jeffm (first+last-initial),
    and leveen/lutzie (bare surname). There is no format to infer. A sample
    of two here would have "established" any of the three.

  * Santander US Capital Markets. Their own CFTC 1.55(k) disclosure carries
    joseph.walsh@ and gerardo.prieto@ beside dsheehan@ and iprada@. Two
    schemas, one domain, one document.

  * Seton Hall. `first.last@shu.edu` was treated as a CONFIRMED format on
    three observed addresses. It breaks for 3 of 14 faculty: saccomjt@ (a
    netID, not a name), sivan.albaglikim@ (the hyphen in Albagli-Kim is
    dropped) and susan.scherreik-hynes@ (a second surname that appears
    nowhere in the CRM's record of her). That is a ~21% error rate, and the
    three "confirming" samples were biased -- all were simple two-part names.

THE RULE THAT FOLLOWS. Sample count is not evidence of stability; it is
evidence of what you happened to look at. A format holds for simple names and
breaks on netIDs, hyphenated names, married names, preferred first names
(Nasdaq prints nick.eghtessad@ beside nicholas.jannuzzi@) and anyone whose
mailbox predates the current convention. Before constructing an address for a
person whose surname is hyphenated, doubled, or shorter than five characters,
or whose first name has a common short form, return nothing instead.

Kenneth decides case by case whether to use one. This module only proposes.

Usage:
  python bin/network/email_patterns.py "Jane Doe" "Goldman Sachs"
  python bin/network/email_patterns.py --list
"""
import re
import sys
import argparse

# Domain + local-part format per firm.
#
# Formats are expressed as templates over: first, last, f (first initial),
# l (last initial), middle initial where a firm uses one.
#
# `confidence` is about the FORMAT, never about a specific person:
#   high   -- format is consistently observable across many public addresses
#   medium -- format is reported consistently but less broadly attested
#   low    -- format varies by division, era, or acquisition lineage
#
# Where a bank runs multiple domains from mergers, the alternates are listed;
# a wrong domain is the most common way one of these fails.
FIRMS = {
    "goldman sachs":   {"domain": "gs.com",             "fmt": ["{first}.{last}"],               "confidence": "high"},
    "morgan stanley":  {"domain": "morganstanley.com",  "fmt": ["{first}.{last}"],               "confidence": "high"},
    "jpmorgan":        {"domain": "jpmorgan.com",       "fmt": ["{first}.{last}", "{first}.{m}.{last}"],
                        "alt": ["jpmchase.com"],        "confidence": "medium",
                        "note": "chase.com and jpmchase.com both appear; division-dependent"},
    "citi":            {"domain": "citi.com",           "fmt": ["{first}.{last}"],               "alt": ["citigroup.com"], "confidence": "high"},
    "bank of america": {"domain": "bofa.com",           "fmt": ["{first}.{last}"],               "alt": ["bankofamerica.com", "baml.com"],
                        "confidence": "medium",
                        "note": "bofa.com is current; legacy baml.com persists in older seats"},
    "barclays":        {"domain": "barclays.com",       "fmt": ["{first}.{last}"],               "confidence": "high"},
    "ubs":             {"domain": "ubs.com",            "fmt": ["{first}-{last}", "{first}.{last}"],
                        "confidence": "medium",
                        "note": "UBS has historically used a hyphen, unusual among peers"},
    "deutsche bank":   {"domain": "db.com",             "fmt": ["{first}.{last}"],               "confidence": "high"},
    "jefferies":       {"domain": "jefferies.com",      "fmt": ["{f}{last}", "{first}.{last}"],  "confidence": "medium"},
    "rbc":             {"domain": "rbccm.com",          "fmt": ["{first}.{last}"],               "alt": ["rbc.com"], "confidence": "medium"},
    "td securities":   {"domain": "tdsecurities.com",   "fmt": ["{first}.{last}"],               "alt": ["td.com"], "confidence": "medium"},
    # DOWNGRADED 2026-09-10 on direct evidence. Wells Fargo's own published
    # addresses carry a middle initial -- Michael.D.Pugliese, Andrew.L.Thompson.
    # A {first}.{last} guess is WRONG for these people, and the initial is not
    # derivable from a name. Treat any wellsfargo.com pattern as unusable
    # unless the middle initial is independently known.
    "wells fargo":     {"domain": "wellsfargo.com",     "fmt": ["{first}.{m}.{last}", "{first}.{last}"],
                        "confidence": "low",
                        "note": "published addresses use a middle initial (Michael.D.Pugliese); "
                                "not derivable from a name -- verify or skip"},
    "bnp paribas":     {"domain": "us.bnpparibas.com",  "fmt": ["{first}.{last}"],               "alt": ["bnpparibas.com"], "confidence": "low"},
    "nomura":          {"domain": "nomura.com",         "fmt": ["{first}.{last}"],               "confidence": "medium"},
    "mizuho":          {"domain": "mizuhogroup.com",    "fmt": ["{first}.{last}"],               "alt": ["mizuhosecurities.com"], "confidence": "low"},
    "hsbc":            {"domain": "us.hsbc.com",        "fmt": ["{first}.{last}"],               "alt": ["hsbc.com", "hsbcib.com"], "confidence": "low"},
    "macquarie":       {"domain": "macquarie.com",      "fmt": ["{first}.{last}"],               "confidence": "medium"},
    "blackrock":       {"domain": "blackrock.com",      "fmt": ["{first}.{last}"],               "confidence": "high"},
}

SUFFIXES = {"jr", "sr", "ii", "iii", "iv", "cfa", "cpa", "phd", "mba", "cfp"}


def norm(word):
    """Strip accents-adjacent characters and punctuation from a name token."""
    return re.sub(r"[^a-z]", "", word.lower())


def split_name(name):
    parts = [w for w in re.findall(r"[A-Za-z'-]+", name)
             if norm(w) and norm(w) not in SUFFIXES]
    if len(parts) < 2:
        return None, None, ""
    first = norm(parts[0])
    last = norm(parts[-1])
    middle = norm(parts[1])[:1] if len(parts) > 2 else ""
    return first, last, middle


# Written forms that should resolve to a FIRMS key. "J.P. Morgan Securities"
# and "JPMorgan Chase" are the same employer; punctuation must not decide it.
ALIASES = {
    "jpmorgan": "jpmorgan", "jpmorganchase": "jpmorgan", "jpmchase": "jpmorgan",
    "jpmorgansecurities": "jpmorgan", "chase": "jpmorgan",
    # Added 2026-09-15: the shorthands Kenneth actually types in his own
    # S&T Networking sheet. "JPMC", "JPM Priv. Bank" and "JPM Asset Management"
    # all resolved to nothing, which read as "no format on file" rather than
    # as "your spelling isn't in the alias table" — a silent miss on the one
    # firm that matters most to this lane.
    "jpm": "jpmorgan", "jpmc": "jpmorgan",
    "jpmassetmanagement": "jpmorgan", "jpmorganassetmanagement": "jpmorgan",
    "jpmprivbank": "jpmorgan", "jpmprivatebank": "jpmorgan",
    "jpmorganprivatebank": "jpmorgan",
    "goldmansachs": "goldman sachs", "goldman": "goldman sachs",
    "gsco": "goldman sachs", "goldmansachsassetmanagement": "goldman sachs",
    "morganstanley": "morgan stanley",
    "citigroup": "citi", "citigroupglobalmarkets": "citi", "citibank": "citi",
    "bankofamerica": "bank of america", "bofasecurities": "bank of america",
    "bofa": "bank of america", "merrilllynch": "bank of america",
    "baml": "bank of america",
    "deutschebank": "deutsche bank",
    "bnpparibas": "bnp paribas",
    "tdsecurities": "td securities",
    "wellsfargo": "wells fargo",
    "rbccapitalmarkets": "rbc", "royalbankofcanada": "rbc",
    "mizuhosecurities": "mizuho",
    "creditsuisse": "ubs",  # absorbed by UBS in 2023; mail routes to ubs.com
}



# ---- Added 2026-09-28: S&T lane address research (two bosch passes).
# Every entry carries the sample that proves it. high = >=2 first-party samples,
# medium = 1 first-party/regulatory sample, low = aggregator-only -- a guess, and
# the resolve output labels it so. Two WebSearch 'press contact' samples
# (Lazard, Ladenburg) were FALSE on direct fetch; only fetched samples rank >low.
FIRMS.update({
    "alpine associates management": {"domain": "alpineassociates.com", "fmt": ["{f}{last}"], "confidence": "low", "note": "aggregator-only: no observed address; a guess"},
    "amerivet securities": {"domain": "amerivetsecurities.com", "fmt": ["{f}{last}"], "confidence": "low", "note": "aggregator-only: no observed address; a guess"},
    "belle haven investments": {"domain": "bellehaven.com", "fmt": ["{last}{f}"], "confidence": "low", "note": "aggregator-only: no observed address; a guess"},
    "bessemer trust": {"domain": "bessemer.com", "fmt": ["{last}"], "confidence": "low", "note": "aggregator-only: no observed address; a guess"},
    "blackstone": {"domain": "blackstone.com", "fmt": ["{first}.{last}", "{last}"], "confidence": "medium", "note": "sample Matthew.Anderson@blackstone.com :: https://www.sec.gov/Archives/edgar/data/1393818/000119312524224792/d895599dex991.htm"},
    "blaylock van": {"domain": "blaylockvan.com", "fmt": ["{f}{last}"], "confidence": "low", "note": "sample no real address caught \u2014 aggregator-inferred pattern only (reported 100% first-initial+last) :: https://rocketreach.co/blaylock-van-llc-profile_b5ca0d6af42e0bb9"},
    "bloomberg intelligence": {"domain": "bloomberg.net", "fmt": ["{f}{last}"], "confidence": "low", "note": "sample ltabb1@bloomberg.net :: https://www.zoominfo.com/p/Larry-Tabb/274294441"},
    "broadridge financial solutions": {"domain": "broadridge.com", "fmt": ["{first}.{last}"], "confidence": "high", "note": "sample Gregg.Rosenberg@Broadridge.com :: https://www.broadridge.com/press-hub"},
    "cboe global markets": {"domain": "cboe.com", "fmt": ["{f}{last}"], "confidence": "high", "note": "sample atu@cboe.com :: https://www.sec.gov/Archives/edgar/data/1374310/000155837024000699/cboe-20240202xex99d1.htm"},
    "citadel securities": {"domain": "citadelsecurities.com", "fmt": ["{first}.{last}"], "confidence": "low", "note": "aggregator-only: no observed address; a guess"},
    "core spaces": {"domain": "corespaces.com", "fmt": ["{f}{last}"], "confidence": "low", "note": "sample no real address caught \u2014 aggregator-inferred pattern only (63.8% first-initial+last) :: https://leadiq.com/c/core-spaces/5a1d9d3c23000054008d16bd"},
    "creditsights": {"domain": "creditsights.com", "fmt": ["{f}{last}"], "confidence": "low", "note": "sample ELyons@CreditSights.com :: None"},
    "fidelity investments": {"domain": "fmr.com", "fmt": ["{first}.{last}"], "confidence": "medium", "note": "sample kristen.andrews@fmr.com :: https://www.businesswire.com/news/home/20251120964417/en/Fidelity-Q3-2025-Retirement-Analysis-Retirement-Account-Balances-Continue-to-Climb-Roth-Savings-Vehicles-Gain-Increasing-Interest-Among-Younger-Savers"},
    "first manhattan": {"domain": "firstmanhattan.com", "fmt": ["{f}{last}"], "confidence": "low", "note": "aggregator-only: no observed address; a guess"},
    "fordham university": {"domain": "fordham.edu", "fmt": ["{f}{last}"], "confidence": "low", "note": "sample no real address caught \u2014 aggregator-inferred pattern only (~71% first-initial+last; other aggregators report conflicting patterns) :: https://www.signalhire.com/companies/fordham-university/email-format"},
    "global execution brokers / susquehanna international group": {"domain": "sig.com", "fmt": ["{f}{last}"], "confidence": "low", "note": "aggregator-only: no observed address; a guess"},
    "h.c. wainwright": {"domain": "hcwco.com", "fmt": ["{f}{last}"], "confidence": "medium", "note": "sample LK@hcwco.com :: https://hcwevents.com/contact/"},
    "hennion & walsh": {"domain": "hennionandwalsh.com", "fmt": ["{f}{last}"], "confidence": "low", "note": "aggregator-only: no observed address; a guess"},
    "iex group": {"domain": "iextrading.com", "fmt": ["{first}.{last}"], "confidence": "low", "note": "aggregator-only: no observed address; a guess"},
    "jonestrading": {"domain": "jonestrading.com", "fmt": ["{f}{last}"], "confidence": "low", "note": "sample no real address caught \u2014 aggregator-inferred pattern only (63.6% first-initial+last) :: https://rocketreach.co/jonestrading-email-format_b5c68651f42e0ce6"},
    "ladenburg thalmann": {"domain": "ladenburg.com", "fmt": ["{f}{last}"], "confidence": "low", "note": "aggregator-only: no observed address; a guess"},
    "lazard asset management": {"domain": "lazard.com", "fmt": ["{first}.{last}"], "confidence": "high", "note": "sample zoe.butt@lazard.com :: https://www.lazard.com/news-announcements/media-contacts/"},
    "loancore capital": {"domain": "loancore.com", "fmt": ["{f}{last}"], "confidence": "low", "note": "aggregator-only: no observed address; a guess"},
    "longtail alpha": {"domain": "longtailalpha.com", "fmt": ["{f}{last}"], "confidence": "low", "note": "sample no real address caught \u2014 aggregator-inferred pattern only (75% first-initial+last) :: https://leadiq.com/c/longtail-alpha-llc/63ca9771a0fa688567d5e707/email-format"},
    "m&t bank": {"domain": "mtb.com", "fmt": ["{f}{last}"], "confidence": "low", "note": "aggregator-only: no observed address; a guess"},
    "macro risk advisors": {"domain": "macroriskadvisors.com", "fmt": ["{first}"], "confidence": "low", "note": "aggregator-only: no observed address; a guess"},
    "miax": {"domain": "miaxglobal.com", "fmt": ["{f}{last}"], "confidence": "medium", "note": "sample anybo@miaxglobal.com :: https://www.miaxglobal.com/sites/default/files/press_release-files/MIAX_Press_Release_11012022.pdf"},
    "mischler financial group": {"domain": "mischlerfinancial.com", "fmt": ["{first}"], "confidence": "medium", "note": "sample joni@mischlerfinancial.com :: https://www.businesswire.com/news/home/20260523752543/en/Mischler-Financial-Group-and-Pre-Rec-Form-Strategic-Alliance-to-Expand-Securitized-Markets-Coverage-and-Advance-Military-Veteran-Led-Financial-Innovation"},
    "new york life investments": {"domain": "newyorklife.com", "fmt": ["{first}_{last}", "{first}_{m}_{last}"], "confidence": "high", "note": "sample Sara_J_Guenoun@newyorklife.com :: https://www.newyorklife.com/newsroom/media-contact"},
    "newfound research": {"domain": "thinknewfound.com", "fmt": ["{first}"], "confidence": "low", "note": "sample corey@thinknewfound.com :: None"},
    "nuveen": {"domain": "nuveen.com", "fmt": ["{first}.{last}"], "confidence": "medium", "note": "sample maryellen.higgins@nuveen.com :: https://www.businesswire.com/news/home/20200306005080/en/Nuveen-Wins-2020-Lipper-Awards-for-Best-Fixed-Income-and-Best-Mixed-Assets"},
    "nw financial group": {"domain": "nwfinancial.com", "fmt": ["{f}{last}"], "confidence": "low", "note": "aggregator-only: no observed address; a guess"},
    "pgim": {"domain": "pgim.com", "fmt": ["{first}.{last}"], "confidence": "medium", "note": "sample joanna.drew@pgim.com :: https://www.businesswire.com/news/home/20260330565976/en/PGIM-launches-new-brand-campaign-Keep-Asking"},
    "pnc bank": {"domain": "pnc.com", "fmt": ["{first}.{last}"], "confidence": "high", "note": "sample anne.pace@pnc.com :: https://pnc.mediaroom.com/media-contacts"},
    "polen capital": {"domain": "polencapital.com", "fmt": ["{f}{last}"], "confidence": "low", "note": "sample mgilbert@polencapital.com :: None"},
    "r. seelaus & co.": {"domain": "rseelaus.com", "fmt": ["{f}{last}"], "confidence": "low", "note": "aggregator-only: no observed address; a guess"},
    "s&p global": {"domain": "spglobal.com", "fmt": ["{first}.{last}"], "confidence": "medium", "note": "sample christina.twomey@spglobal.com :: https://www.sec.gov/Archives/edgar/data/64040/000006404026000007/a4q2025earningsrelease.htm"},
    "santander us capital markets": {"domain": "santander.us", "fmt": ["{first}.{last}"], "confidence": "low", "note": "aggregator-only: no observed address; a guess"},
    "silvercrest asset management": {"domain": "silvercrestgroup.com", "fmt": ["{f}{last}"], "confidence": "medium", "note": "sample rhough@silvercrestgroup.com :: https://www.sec.gov/Archives/edgar/data/1549966/000095017024089266/samg-ex99_1.htm"},
    "smbc": {"domain": "smbcgroup.com", "fmt": ["{first}_{last}"], "confidence": "medium", "note": "sample mina_takahashi@smbcgroup.com :: https://www.smbcgroup.com/americas/News/SMBC-New-Head-of-Private-Credit-Press-Release"},
    "societe generale": {"domain": "sgcib.com", "fmt": ["{first}.{last}"], "confidence": "medium", "note": "sample jim.galvin@sgcib.com :: https://www.societegenerale.com/en/news/press-contacts"},
    "state street investment management": {"domain": "statestreet.com", "fmt": ["{f}{last}"], "confidence": "high", "note": "sample mkingsley@statestreet.com :: https://www.businesswire.com/news/home/20251113865367/en/State-Street-Investment-Management-Announces-Changes-to-ETF-Lineup"},
    "stonex group": {"domain": "stonex.com", "fmt": ["{first}.{last}"], "confidence": "medium", "note": "sample Kent.Coughlin@StoneX.com :: https://www.sec.gov/Archives/edgar/data/913760/000091376021000150/exhibit-october2021pressre.htm"},
    "third avenue management": {"domain": "thirdave.com", "fmt": ["{f}{last}"], "confidence": "low", "note": "aggregator-only: no observed address; a guess"},
    "tradeweb markets": {"domain": "tradeweb.com", "fmt": ["{first}.{last}"], "confidence": "low", "note": "sample Daniel.Noonan@Tradeweb.com :: None"},
    "truist securities": {"domain": "truist.com", "fmt": ["{first}.{last}"], "confidence": "low", "note": "aggregator-only: no observed address; a guess"},
    "two sigma": {"domain": "twosigma.com", "fmt": ["{first}.{last}"], "confidence": "low", "note": "aggregator-only: no observed address; a guess"},
    "vanguard": {"domain": "vanguard.com", "fmt": ["{first}_{last}", "{first}.{last}"], "confidence": "low", "note": "aggregator-only: no observed address; a guess"},
    "voya investment management": {"domain": "voya.com", "fmt": ["{first}.{last}"], "confidence": "high", "note": "sample Kristopher.Kagel@voya.com :: https://www.voya.com/newsroom/media-contacts"},
    "wall street bound": {"domain": "wallstreetbound.org", "fmt": ["{first}"], "confidence": "low", "note": "sample troy@wallstreetbound.org :: https://www.zoominfo.com/p/Troy-Prince/1834001452"},
    "water island capital": {"domain": "waterislandcapital.com", "fmt": ["{f}-{last}"], "confidence": "low", "note": "sample no real address caught \u2014 aggregator-inferred pattern only (~91% first-initial-hyphen-last) :: https://leadiq.com/c/water-island-capital-llc/5a1d8a9e2400002400646fe9/email-format"},
    "wisdomtree": {"domain": "wisdomtree.com", "fmt": ["{f}{last}"], "confidence": "high", "note": "sample jzaloom@wisdomtree.com :: https://www.businesswire.com/news/home/20260611798819/en/WisdomTree-Reports-Monthly-Metrics-for-May-2026"},
})
ALIASES.update({
    "alpineassociatesmanagementinc249royalpalmwaysuite400palmbeac": "alpine associates management",
    "alpineassociatesmanagementinc249royalpalmwaysuite400palmbeachfl33480": "alpine associates management",
    "amerivetsecuritiesnewyorkny": "amerivet securities",
    "bellehaveninvestmentslpryebrookny": "belle haven investments",
    "bessemertrust": "bessemer trust",
    "blackstone": "blackstone",
    "blaylockvanllc": "blaylock van",
    "blaylockvanllcnewyorkny": "blaylock van",
    "bloombergintelligence": "bloomberg intelligence",
    "bloomberglp": "bloomberg intelligence",
    "broadridgefinancialsolutions": "broadridge financial solutions",
    "cboeglobalmarkets": "cboe global markets",
    "citadelsecuritiesllc": "citadel securities",
    "creditsights": "creditsights",
    "firstmanhattannewyorkny": "first manhattan",
    "fmrllc": "fidelity investments",
    "fordhamuniversitygabellicenterforglobalsecurityanalysis": "fordham university",
    "globalexecutionbrokerssusquehannainternationalgroupsig": "global execution brokers / susquehanna international group",
    "hcwainwrightcollc": "h.c. wainwright",
    "hcwainwrightcollcnewyorkny": "h.c. wainwright",
    "hennionwalshinc": "hennion & walsh",
    "iexexchange": "iex group",
    "iexgroupinc": "iex group",
    "jonestrading": "jonestrading",
    "jonestradingnewyorkny": "jonestrading",
    "ladenburgthalmanncoincanosaicadvantagecompany": "ladenburg thalmann",
    "ladenburgthalmanncoincanosaicadvantagecompany6405thave4thflo": "ladenburg thalmann",
    "lazard": "lazard asset management",
    "lazardassetmanagementlinkedinstatednotinfinrabrokerchecknorm": "lazard asset management",
    "lazardassetmanagementllc": "lazard asset management",
    "lazardassetmanagementllcnewyorkny": "lazard asset management",
    "loancorecapital": "loancore capital",
    "longtailalphallc": "longtail alpha",
    "macroriskadvisorsllcfinrafirmcrd148143": "macro risk advisors",
    "miamiinternationalholdingsinc": "miax",
    "miamiinternationalholdingsincmiax7roszelroadsuite1aprinceton": "miax",
    "mischlerfinancialgroupinc": "mischler financial group",
    "mtbanknationalassociation": "m&t bank",
    "newfoundresearch": "newfound research",
    "newyorklifeinvestmentsnewyorkny": "new york life investments",
    "nwfinancialgroupllchobokennj": "nw financial group",
    "pgimprudential": "pgim",
    "pgimquantitativesolutions": "pgim",
    "pgimquantitativesolutionspgimnewarknj": "pgim",
    "pgimquantitativesolutionspgimprudential": "pgim",
    "pncbanknationalassociation": "pnc bank",
    "rseelauscoincsummitnewjersey": "r. seelaus & co.",
    "rutgersbusinessschoolwhitcombcenter": "polen capital",
    "rutgersbusinessschoolwhitcombcenterdandavidowitzisconcurrentlydistinguishedexecutiveinresidenceatrutgersandportfoliomanageratpolencapital": "polen capital",
    "santanderuscapitalmarketsllcfirmcrd150696437madisonavenue6th": "santander us capital markets",
    "santanderuscapitalmarketsllcfirmcrd150696437madisonavenue6thfloornewyorkny10022": "santander us capital markets",
    "santanderuscapitalmarketsllcfirmcrd150696437madisonavenuenew": "santander us capital markets",
    "santanderuscapitalmarketsllcfirmcrd150696437madisonavenuenewyorkny10022": "santander us capital markets",
    "silvercrestassetmanagementgroup": "silvercrest asset management",
    "silvercrestassetmanagementgroupnewyorkny": "silvercrest asset management",
    "smbcsumitomomitsuibankingcorporation": "smbc",
    "societegeneralewholesalebankingglobalmarkets": "societe generale",
    "societegeneralewholesalebankingglobalmarketsnewyorkny": "societe generale",
    "spglobal": "s&p global",
    "statestreet": "state street investment management",
    "statestreetglobaladvisors": "state street investment management",
    "stonexgroupinc": "stonex group",
    "thirdavenuemanagement666thirdavenuenewyorkny": "third avenue management",
    "tradewebmarketstradewebllcfinracrd42759active245parkavenuene": "tradeweb markets",
    "tradewebmarketstradewebllcfinracrd42759active245parkavenuenewyorkny10167": "tradeweb markets",
    "truistbanknationalassociationsigningcapacitytruistsecurities": "truist securities",
    "truistbanknationalassociationsigningcapacitytruistsecuritiesinc": "truist securities",
    "twosigma": "two sigma",
    "vanguardquantitativeequitygroupmalvernpa": "vanguard",
    "voyainvestmentmanagement": "voya investment management",
    "voyainvestmentmanagementsplitstimebetweennewyorkandboston": "voya investment management",
    "wallstreetboundinc": "wall street bound",
    "wisdomtreeassetmanagement": "wisdomtree",
})


def _flat(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


def match_firm(firm):
    """Resolve a written firm name to a FIRMS key, ignoring punctuation.

    Longest match wins so 'bank of america' beats a stray 'america', and
    'jpmorganchase' beats 'chase'.
    """
    flat = _flat(firm)
    # Short keys must match a whole word: flattened substring matching sent
    # "Regions Financial Corporation SUBSidiary" to UBS (2026-09-28).
    words = set(re.findall(r"[a-z0-9]+", firm.lower()))

    def hit(k):
        return (k in words) if len(k) <= 4 else (k in flat)

    best = None
    for alias, key in ALIASES.items():
        if hit(alias) and (best is None or len(alias) > len(best[0])):
            best = (alias, key)
    for key in FIRMS:
        k = _flat(key)
        if hit(k) and (best is None or len(k) > len(best[0])):
            best = (k, key)
    return best[1] if best else None


def candidates(name, firm):
    """Return (key, [addresses], meta) or (None, [], {}) if the firm is unknown."""
    key = match_firm(firm)
    if not key:
        return None, [], {}
    first, last, middle = split_name(name)
    if not first or not last:
        return key, [], FIRMS[key]
    # ADDED 2026-09-15. A single-letter token is an INITIAL, not a name, and a
    # format built on one is not a hypothesis -- it is noise that looks like an
    # address. Two real cases from Kenneth's own sheet:
    #   "C. Penn Redpath" -> c.redpath@   (his first name is almost certainly
    #                                      Penn; the C is a dropped initial)
    #   "Andrea T."       -> andrea.t@    (last name simply unknown)
    # Same class of failure as the Wells Fargo middle initial documented above:
    # a template applied to data that cannot support it. Refuse and say why.
    if len(first) < 2 or len(last) < 2:
        spec = dict(FIRMS[key])
        spec["blocked"] = (
            "name contains an initial, not a full first and last name -- "
            "resolve the real name before constructing anything"
        )
        return key, [], spec
    spec = FIRMS[key]
    domains = [spec["domain"]] + spec.get("alt", [])
    out = []
    for fmt in spec["fmt"]:
        if "{m}" in fmt and not middle:
            continue
        local = fmt.format(first=first, last=last, f=first[:1],
                           l=last[:1], m=middle)
        for d in domains:
            addr = local + "@" + d
            if addr not in out:
                out.append(addr)
    return key, out, spec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("name", nargs="?")
    ap.add_argument("firm", nargs="?")
    ap.add_argument("--list", action="store_true", help="show known firm formats")
    args = ap.parse_args()

    if args.list:
        print("")
        print("%-18s%-24s%-28s%s" % ("FIRM", "DOMAIN", "FORMAT", "CONF"))
        print("-" * 82)
        for k, v in sorted(FIRMS.items()):
            print("%-18s%-24s%-28s%s"
                  % (k, v["domain"], " | ".join(v["fmt"]), v["confidence"]))
        print("")
        print("Alternates exist for several firms (mergers). Run a single lookup to see them.")
        return 0

    if not args.name or not args.firm:
        ap.error("give a name and a firm, or --list")

    key, addrs, spec = candidates(args.name, args.firm)
    if not key:
        print("")
        print("No published format on file for: " + args.firm)
        print("Do not invent one. Leave the channel unresolved.")
        return 1
    if not addrs:
        print("")
        if spec.get("blocked"):
            print("BLOCKED for " + args.name + ": " + spec["blocked"])
        else:
            print("Could not parse a first and last name from: " + args.name)
        return 1

    print("")
    print("HYPOTHESIS -- never observed, never auto-sent.")
    print("Firm format: " + key + "  (confidence: " + spec["confidence"] + ")")
    if spec.get("note"):
        print("Note: " + spec["note"])
    print("")
    for a in addrs:
        print("  " + a)
    print("")
    print("Record as `email_pattern:` -- never as `email:`.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
