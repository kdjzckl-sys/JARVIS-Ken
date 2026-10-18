#!/usr/bin/env python3
"""
Guard tests for the phone enrichment lane. Class C -- no network, no LLM.

    python bin/enrich/test_phones.py

WHY THESE EXIST
---------------
Everything under test here decides one thing: whether a number that is not the
firm's can reach Kenneth's dial queue. bmw's rule is that a fabricated number is
the one unacceptable output, and these functions are the only thing standing
between a page of digits and a lead record. They had no tests, and two real
defects were sitting in them on 2026-09-11:

  * PHONE_RE had no leading boundary, so it matched inside long digit runs. A
    2.5MB listings page produced "(296) 556-8130" and "(250) 851-7181" -- both
    carved out of the middle of identifiers. The NJ/NY gate rejected those two
    by luck; an id containing 201 or 973 would have produced a plausible,
    dialable, entirely invented number attributed to a real firm.

  * discover.py's domain guesser reduced "New Jersey Mortgage Services" to the
    token 'mortgage' and guessed mortgage.com, which resolves and would have
    passed a naive host check.

Each test below pins the behaviour that closes one of those, plus the guards
that were already right and must stay right.
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _load(name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


ph = _load("phones")
dc = _load("discover")

FAILURES: list = []


def check(label: str, got, want) -> None:
    if got == want:
        print(f"  ok    {label}")
    else:
        print(f"  FAIL  {label}\n          got  {got!r}\n          want {want!r}")
        FAILURES.append(label)


def digits_of(text: str, tel: str = "", struct: str = ""):
    return ph.pick(ph.extract_phones(struct, tel, text))[0]


def note_of(text: str, tel: str = "", struct: str = ""):
    return ph.pick(ph.extract_phones(struct, tel, text))[1]


print("extraction boundaries")
check("plain NJ number is found", digits_of("Call (201) 960-9835 today"), "2019609835")
check("dotted format is found", digits_of("973.483.1300"), "9734831300")
check("+1 prefix is found", digits_of("+1-973-483-1300"), "9734831300")
# The regression that motivated the lookbehind.
check("no match inside a long id", digits_of("listing 12965568130456 ref"), None)
check("no match after a digit run", digits_of("SKU 8-201-555-1234"), None)
check("no match with trailing digits", digits_of("2019609835123"), None)

print("\nthe market gate (pivot 2026-10-16: whole US, Tri-State primary)")
check("unknown-state lead: out-of-Tri-State number refused", digits_of("call (415) 555-0134"), None)
check(
    "out-of-market says so",
    note_of("call (415) 555-0134"),
    "found 1 number(s), none local to the lead's market",
)
check("NY number is accepted", digits_of("call (718) 555-0134"), "7185550134")
check("CT number is now Tri-State", digits_of("call (203) 555-0134"), "2035550134")
pk = lambda text, st: ph.pick(ph.extract_phones("", "", text), st)[0]
check("CA lead takes a CA number", pk("call (415) 555-0134", "CA"), "4155550134")
check("CA lead refuses a TX number (franchise HQ shape)", pk("call (512) 555-0134", "CA"), None)
check("TX lead refuses a NJ number", pk("call (201) 555-0134", "TX"), None)
check("NJ lead takes a NY number (cross-river metro)", pk("call (212) 555-0134", "NJ"), "2125550134")
check("lead_state reads a structured hq_state", ph.lead_state({"hq_state": "tx"}), "TX")
check("lead_state reads a subtitle 'City, ST'", ph.lead_state({"subtitle": "Jane Doe · Austin, TX"}), "TX")
check("lead_state ignores notes", ph.lead_state({"notes": "vs the Austin, TX market"}), "")
check("lead_state ignores a non-state tag", ph.lead_state({"subtitle": "Acme, LLC"}), "")
check("tier primary", ph.market_tier("CT"), "primary")
check("tier secondary", ph.market_tier("TX"), "secondary")
check("tier unknown", ph.market_tier(""), "unknown")
check("all 50 states + DC mapped", len(ph.US_STATES), 51)
check(
    "toll-free alone is refused",
    note_of("call (800) 944-6242"),
    "only a toll-free number (likely the site vendor's, not the firm's)",
)
check(
    "local number wins over toll-free",
    digits_of("toll free (800) 944-6242 or local (973) 483-1300"),
    "9734831300",
)

print("\nthe fax guard")
check("a fax line is refused", digits_of("Fax: (201) 960-9835"), None)
check(
    "fax refusal is reported as such",
    note_of("Fax: (201) 960-9835"),
    "only fax numbers found",
)
check(
    "the voice line is picked over the fax",
    digits_of("Fax (201) 960-9835 Phone (201) 960-9836"),
    "2019609836",
)

print("\ntel: href precedence")
check(
    "a tel: href outranks body copy",
    digits_of("somewhere in the page (201) 111-2222", tel="+1 (201) 333-4444"),
    "2013334444",
)
check(
    "and is reported as the higher-precision source",
    note_of("body (201) 111-2222", tel="+1 (201) 333-4444"),
    "tel: link on the firm's own page",
)

print("\nstructured data (schema.org) is read and ranked first")
LD = (
    '<html><head><script type="application/ld+json">'
    '{"@type":"RealEstateAgent","name":"Alliance","telephone":"+1-201-451-6300"}'
    "</script></head><body>call our vendor at (800) 944-6242</body></html>"
)
_s, _t, _b = ph.split_html(LD)
check("a JSON-LD telephone survives script stripping", _s.strip(), "+1-201-451-6300")
check("and beats a toll-free in the body", ph.pick(ph.extract_phones(_s, _t, _b))[0], "2014516300")
check(
    "and is reported as structured data",
    ph.pick(ph.extract_phones(_s, _t, _b))[1],
    "declared in the site's own structured data (schema.org telephone)",
)
check(
    "structured data outranks a tel: href",
    digits_of("body (201) 111-2222", tel="(201) 333-4444", struct="(201) 555-6666"),
    "2015556666",
)
check(
    "an out-of-footprint structured number is still refused",
    digits_of("", struct="(415) 555-0134"),
    None,
)

print("\ndirectory / franchise blocklist")
for host in ("zoominfo.com", "www.yelp.com", "rmlsnj.com", "nystatemls.com",
             "www.nexthome.com", "remax.net", "jerseydigs.com", "realty.com"):
    check(f"{host} is refused", bool(ph.BAD_HOSTS.search(host)), True)
for host in ("vrihomes.com", "hudsononerealty.com", "piersonre.com", "matrix.com"):
    check(f"{host} is NOT refused", bool(ph.BAD_HOSTS.search(host)), False)

print("\nhost guards are anchored — they must not eat real firms as substrings")
# This has now bitten twice. `homes\.com` ate vrihomes.com; then `nj\.com` ate
# EIGHT New Jersey firms' own domains, which is close to the worst possible
# string to leave unanchored in a New Jersey pipeline. Third time is a pattern.
for host in ("realestatenj.com", "dwellrealtynj.com", "monarchtitlenj.com",
             "harrisonrealtynj.com", "lsrnj.com", "dispatchpatch.com", "miamny.com"):
    check(f"{host} is a firm, not a publisher", ph.is_directory(host), False)
for host in ("nj.com", "www.nj.com", "patch.com", "www.amny.com", "www.northjersey.com"):
    check(f"{host} is refused", ph.is_directory(host), True)
# The franchisor's national site is useless; ONE agent's subdomain on it is the
# local contact, and blocking the brand outright threw the second away with the first.
check("the franchisor's own site is refused", ph.is_directory("www.nexthome.com"), True)
check("an agent's subdomain on the brand is kept",
      ph.is_directory("lisatroyano-ascolese.evrealestate.com"), False)
check("a directory is still refused", ph.is_directory("zoominfo.com"), True)
check("the MLS roster is still refused", ph.is_directory("rmlsnj.com"), True)

print("\ndomain guessing keeps the brand")
check(
    "the full name is guessed first",
    dc.domain_guesses("New Jersey Mortgage Services")[0],
    "https://newjerseymortgageservices.com",
)
check(
    "it never collapses to a generic word",
    any("//mortgage.com" in u for u in dc.domain_guesses("New Jersey Mortgage Services")),
    False,
)
check(
    "legal suffixes come off",
    dc.domain_guesses("Coho Management LLC")[0],
    "https://cohomanagement.com",
)
check(
    "one trailing descriptor variant is offered",
    "https://newjerseymortgage.com" in dc.domain_guesses("New Jersey Mortgage Services"),
    True,
)
check("a name with no distinctive token is not guessed", dc.domain_guesses("The Realty Group"), [])

print("\nthe domain-verification gate")
check(
    "a redirect to an unrelated firm is refused",
    dc.belongs_to("<html>Smart Realty of America</html>", "https://smart-realty.com",
                  "Realty One Group Hudson LLC"),
    False,
)
check(
    "the firm's own site is accepted",
    dc.belongs_to("<html>New Jersey Mortgage Services — Tom Altieri</html>",
                  "https://newjerseymortgageservices.com", "New Jersey Mortgage Services"),
    True,
)
check(
    "a parked domain is refused",
    dc.belongs_to("<html>This domain is for sale — HugeDomains</html>",
                  "https://cohomanagement.com", "Coho Management LLC"),
    False,
)
check(
    "a missing distinctive token is refused",
    dc.belongs_to("<html>Bayonne Realty Partners</html>",
                  "https://hobokenrealtypartners.com", "Hoboken Realty Partners LLC"),
    False,
)

print("\nbot-challenge detection")
check(
    "a SiteGround captcha interstitial is a challenge",
    dc.is_challenge(
        '<html><head><meta http-equiv="refresh" content="0;/.well-known/sgcaptcha/?r=%2F">'
        "</meta></head></html>"
    ),
    True,
)
check(
    "a Cloudflare challenge is a challenge",
    dc.is_challenge("<html><title>Just a moment...</title></html>"),
    True,
)
check(
    "a real page is not a challenge",
    dc.is_challenge("<html><body>" + "Welcome to our brokerage. " * 200 + "</body></html>"),
    False,
)

print("\nthe searchable name of an address-shaped lead")
check(
    "the owner in parens comes first for an address",
    dc.searchable_names({"title": "35 Cottage Street (Namdar)"})[0],
    "Namdar",
)
check(
    "a normal firm name comes first for a brand",
    dc.searchable_names({"title": "Pierson Commercial (Woodbridge)"})[0],
    "Pierson Commercial",
)

print()
if FAILURES:
    print(f"{len(FAILURES)} FAILED: {', '.join(FAILURES)}")
    sys.exit(1)
print("all green")
