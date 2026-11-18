"""Name the owner of a California contractor found on Google Maps, from the CSLB files the
leadsources lane already caches (%LOCALAPPDATA%/jarvis/leadsources/ca-cslb-master-v2/).

Match order:
  phone        the listing's phone = a live license's business phone (strong). Two live licenses on one
               phone: the one whose name also matches wins; otherwise the one in the listing's county;
               otherwise no match.
  name         the listing name, normalized, = a live license's business or DBA name, unique statewide
               and in the listing's county (or the county is unknown). Weaker: "confirm on the call".
  name+county  same, but the name exists statewide more than once and exactly one is in the listing's county.
Names normalize "&"/"and", drop Google's SEO tails ("ARA Heating & Air | HVAC Services in Irvine") and a
trailing city ("MAYDAY Heating and Air Conditioning Irvine"). A name match in ANOTHER county is refused:
"Alpha HVAC and Electrical" in Irvine is not the San Jose license of the same name.

Owner = the current human principal with the best CSLB title, ranked by the CSLB adapter's own
TITLE_RANK, and an RMO / LLC member who currently sits on 3+ licenses is a qualifier for hire, not the
owner (the adapter's HIRED_QUALIFIER rule), so "owner" means the same thing in both lanes.
Reads the cache only; never downloads. Class C.

The cache can be partial (the portal cuts transfers at ~150 s): a license past the personnel file's
cut has no principal on file, and one missing from the master can't be matched. stats() says how much.
"""
from __future__ import annotations

import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "leadsources"))
import ca_cslb_master_v2 as cslb  # noqa: E402
import common  # noqa: E402

# CSLB's two longest titles, said the way you'd say them on a call. Everything else passes through.
SHORT = {"Responsible Managing Officer/Chief Executive Officer/President": "CEO/President (RMO)",
         "Chief Executive Officer/President": "CEO/President"}
SEO_SPLIT = re.compile(r"\s+[|–—-]\s+|\s*\|\s*")  # "Name | HVAC Services in Irvine", "Name - Irvine"
_last: dict = {}


def key(name: str) -> str:
    """common.norm_key, minus 'and' (Google writes '&', CSLB writes 'AND', or the other way round)."""
    return " ".join(w for w in common.norm_key(name).split() if w != "and")


def listing_keys(name: str, city: str = "") -> list[str]:
    """Every key a Google listing name could match a license under, most literal first."""
    out = []
    head = SEO_SPLIT.split(name or "")[0]
    c = key(city)
    for v in (name, head):
        k = key(v)
        if v is head and len(k.split()) < 2:
            continue  # "A - 1 Plumbing" must not shrink to "a"
        if k and k not in out:
            out.append(k)
        if c and k.endswith(" " + c) and len(k.split()) - len(c.split()) >= 2:
            k2 = k[: -len(c) - 1].strip()
            if k2 not in out:
                out.append(k2)
    return out


def license_keys(bus: str, bus2: str, full: str) -> set[str]:
    ks = {key(bus), key(bus2)}
    m = re.search(r"\bDBA\b\s*(.+)$", full or "", re.I)
    if m:
        ks.add(key(m.group(1)))
    ks.discard("")
    return ks


def _prefix(lic_keys: set[str], mine: set[str]) -> bool:
    """'real time bros' vs 'real time bros heating air conditioning': one name opens the other (2+ words).
    Only a tie-breaker between licenses that already share the listing's phone, never a match by itself."""
    return any(len(a.split()) >= 2 and len(b.split()) >= 2 and (b.startswith(a + " ") or a.startswith(b + " "))
               for a in mine for b in lic_keys)


def stats() -> dict:
    """Coverage and match counts from the last lookup() call."""
    return dict(_last)


def lookup(targets: dict) -> dict[str, dict]:
    """targets: {key: (phone10, company name[, city])} -> {key: {name, title, license, match, rank}}."""
    master = cslb.CACHE_DIR / "MasterLicenseData.csv"
    people_f = cslb.CACHE_DIR / "PersonnelData.csv"
    _last.clear()
    if not (master.exists() and people_f.exists()) or not targets:
        _last["error"] = "CSLB cache missing" if targets else "no targets"
        return {}
    t = {k: (v[0], v[1], v[2] if len(v) > 2 else "") for k, v in targets.items()}
    by_phone: dict[str, list[str]] = {}
    for k, (ph, _, _) in t.items():
        if ph:
            by_phone.setdefault(ph, []).append(k)
    by_name: dict[str, list[str]] = {}
    for k, (_, nm, city) in t.items():
        for nk in listing_keys(nm, city):
            if cslb._distinctive(nk):  # "Heating & Air Conditioning" names nobody in particular
                by_name.setdefault(nk, []).append(k)

    phone_hits: dict[str, list[tuple[int, str, set[str]]]] = {}  # target -> [(lic, county, keys)]
    name_hits: dict[str, list[tuple[int, str]]] = {}              # target -> [(lic, county)]
    city_county: dict[str, Counter] = {}
    header, rows = cslb._rows(master)
    ix = {h: i for i, h in enumerate(header)}
    n_lic = 0
    for row in rows:
        g = lambda c: (row[ix[c]] or "").strip()  # noqa: E731
        lic_s = g("LicenseNo")
        if not lic_s.isdigit():
            continue
        n_lic += 1
        if g("PrimaryStatus") != "CLEAR":
            continue
        county = g("County")
        if g("State") == "CA" and g("City") and county:
            city_county.setdefault(g("City").upper(), Counter())[county] += 1
        lic = int(lic_s)
        ph = common.phone10(g("BusinessPhone"))
        ks = license_keys(g("BusinessName"), g("BUS-NAME-2"), g("FullBusinessName"))
        for k in by_phone.get(ph, ()) if ph else ():
            phone_hits.setdefault(k, []).append((lic, county, ks))
        for nk in ks:
            for k in by_name.get(nk, ()):
                name_hits.setdefault(k, []).append((lic, county))

    def county_of(city: str) -> str:
        c = city_county.get((city or "").upper())
        return c.most_common(1)[0][0] if c else ""

    lic_for: dict[str, tuple[int, str]] = {}
    refused = Counter()
    for k, (ph, nm, city) in t.items():
        cty = county_of(city)
        ph_l = {lic: (cn, ks) for lic, cn, ks in phone_hits.get(k, [])}
        if len(ph_l) == 1:
            lic_for[k] = (next(iter(ph_l)), "phone")
            continue
        if len(ph_l) > 1:  # a shared line: let the name, then the county, break the tie
            mine = set(listing_keys(nm, city))
            pick = [lic for lic, (cn, ks) in ph_l.items() if ks & mine] or \
                   [lic for lic, (cn, ks) in ph_l.items() if _prefix(ks, mine)] or \
                   [lic for lic, (cn, ks) in ph_l.items() if cty and cn == cty]
            if len(pick) == 1:
                lic_for[k] = (pick[0], "phone")
                continue
            refused["shared phone"] += 1
        hits = {lic: cn for lic, cn in name_hits.get(k, [])}
        if not hits:
            continue
        if len(hits) == 1:
            lic, cn = next(iter(hits.items()))
            if not cty or cn == cty:
                lic_for[k] = (lic, "name")
            else:
                refused["name in another county"] += 1
            continue
        local = [lic for lic, cn in hits.items() if cty and cn == cty]
        if len(local) == 1:
            lic_for[k] = (local[0], "name+county")
        else:
            refused["name not unique"] += 1

    want = {lic: k for k, (lic, _) in lic_for.items()}
    best: dict[int, tuple[int, str, str]] = {}
    seats: Counter = Counter()
    cand: list[tuple[int, str, list[str], str]] = []  # (lic, seq, current titles, raw name)
    header, rows = cslb._rows(people_f)
    ix = {h: i for i, h in enumerate(header)}
    last_lic = 0
    for row in rows:
        lic_s = row[ix["LIC-NO"]].strip()
        if not lic_s.isdigit():
            continue
        last_lic = max(last_lic, int(lic_s))
        titles, dis = cslb._pipes(row[ix["EMP-Titl-CDE"]]), cslb._pipes(row[ix["DIS-ASSN-DT"]])
        cur = [x for i, x in enumerate(titles) if x and not (dis[i] if i < len(dis) else "")]
        seq = row[ix["SEQ-NO"]].strip()
        if any(x in ("Responsible Managing Officer", "LLC Member") for x in cur):
            seats[seq] += 1  # counted over the whole file: a qualifier for hire sits on many licenses
        if int(lic_s) in want and not row[ix["Name-TP"]].strip().startswith("Business"):
            cand.append((int(lic_s), seq, cur, row[ix["Name"]]))
    for lic, seq, cur, raw in cand:
        cur = [x for x in cur if x not in cslb.NOT_DM]
        if not cur:
            continue
        rank = cslb._rank({"cur": cur, "seq": seq}, seats)
        if rank >= 9:
            continue
        first, last = cslb._person_name(raw)
        if not first:
            continue
        title = min(cur, key=lambda x: cslb.TITLE_RANK.get(x, 9))
        if lic not in best or rank < best[lic][0]:
            best[lic] = (rank, common.person(first, last), title)
    out = {}
    for lic, (rank, name, title) in best.items():
        k = want[lic]
        out[k] = {"name": name, "title": SHORT.get(title, title), "license": lic, "match": lic_for[k][1], "rank": rank}
    meta = cslb._meta(cslb.CACHE_DIR / "PersonnelData.meta.json") or {}
    _last.update(targets=len(t), licensed=len(lic_for), named=len(out), master_rows=n_lic,
                 personnel_complete=bool(meta.get("complete")), personnel_last_lic=meta.get("last_lic") or last_lic,
                 no_principal=sorted(lic for lic in want if lic not in best), refused=dict(refused))
    return out
