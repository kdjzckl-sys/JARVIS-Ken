#!/usr/bin/env python3
"""HPD Lapse List - managing agent of record -> buildings -> registration end date.

Public data only (NYC Open Data, Socrata, no key):
  feu5-w2e2  HPD Registration Contacts      (type=Agent rows: firm, contact, business address)
  tesw-yqqr  HPD Multiple Dwelling Registrations (building address, BIN/BBL, registrationenddate)
Joined on registrationid. Same method as Mercedes 2026-09-21 (njny-pm-beachhead).

Usage
  python hpd_lapse.py build [--refresh] [--as-of YYYY-MM-DD] [--min 5] [--max 99]
      Pulls (or reuses cache <24h old), joins, writes into this folder:
        hpd_lapse_list.csv       one row per (in-band firm, building)
        hpd_lapse_lookup.json    {normalised_firm_key: {firm, contact(s), counts, buildings[]}}
        hpd_lapse_summary.json   headline counts + as-of + drift inputs
  python hpd_lapse.py firm "GATEWAY ARMS REALTY" [--expired-only] [--all-bands]
      One-firm lapse list, paste-ready, from the last build (any band with --all-bands,
      which re-reads the cache so firms outside 5-99 still resolve).

Raw cache lives OUTSIDE the repo (%LOCALAPPDATA%/auctus-hpd-cache) so the auto-commit
hook never versions ~50 MB of city data. Nothing here contacts anyone.
"""
import argparse, csv, datetime as dt, json, os, re, sys, time, urllib.parse, urllib.request
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(os.environ.get("LOCALAPPDATA", os.path.expanduser("~")), "auctus-hpd-cache")
BASE = "https://data.cityofnewyork.us/resource/{}.json"
PAGE = 50000
MDR_COLS = ["registrationid", "buildingid", "boro", "housenumber", "streetname", "zip",
            "block", "lot", "bin", "lastregistrationdate", "registrationenddate"]
AG_COLS = ["registrationid", "type", "corporationname", "firstname", "lastname",
           "businesshousenumber", "businessstreetname", "businesscity", "businessstate", "businesszip"]
BORO_CODE = {"MANHATTAN": "1", "BRONX": "2", "BROOKLYN": "3", "QUEENS": "4", "STATEN ISLAND": "5"}
# Mortgage servicers show up as "agent" on foreclosed stock; not PM prospects (Aston 09-22 exclusion).
SERVICERS = re.compile(r"\b(SHELLPOINT|FAY SERVICING|SELENE|MR\.? ?COOPER|NATIONSTAR|OCWEN|PHH|"
                       r"SPECIALIZED LOAN|CARRINGTON|RUSHMORE|NEWREZ|BSI FINANCIAL|SERVICING)\b")
SUFFIX = re.compile(r"\b(L\s?L\s?C|INC|INCORPORATED|CORP|CORPORATION|CO|COMPANY|LTD|LP|L\s?P|LLP|PLLC|THE)\b")


def norm(name):
    s = (name or "").upper().replace("&", " AND ")
    s = re.sub(r"[^A-Z0-9 ]", " ", s)
    s = SUFFIX.sub(" ", s)
    return re.sub(r"\s+", " ", s).strip()


def fetch(dataset, cols, where=None):
    rows, off = [], 0
    while True:
        q = {"$select": ",".join(cols), "$limit": PAGE, "$offset": off, "$order": ":id"}
        if where:
            q["$where"] = where
        url = BASE.format(dataset) + "?" + urllib.parse.urlencode(q)
        for attempt in range(4):
            try:
                with urllib.request.urlopen(url, timeout=180) as r:
                    page = json.loads(r.read().decode("utf-8"))
                break
            except Exception as e:  # noqa: BLE001
                if attempt == 3:
                    raise RuntimeError(f"{dataset} offset {off}: {e}")
                time.sleep(5 * (attempt + 1))
        rows.extend(page)
        print(f"  {dataset}: {len(rows):,} rows", file=sys.stderr)
        if len(page) < PAGE:
            return rows
        off += PAGE


def load(refresh):
    os.makedirs(CACHE, exist_ok=True)
    out = {}
    for key, ds, cols, where in (("mdr", "tesw-yqqr", MDR_COLS, None),
                                 ("ag", "feu5-w2e2", AG_COLS, "type='Agent'")):
        p = os.path.join(CACHE, f"{key}.json")
        fresh = os.path.exists(p) and time.time() - os.path.getmtime(p) < 86400
        if refresh or not fresh:
            data = fetch(ds, cols, where)
            with open(p, "w", encoding="utf-8") as f:
                json.dump(data, f)
        with open(p, encoding="utf-8") as f:
            out[key] = json.load(f)
        out[key + "_pulled"] = dt.datetime.fromtimestamp(os.path.getmtime(p)).isoformat(timespec="seconds")
    return out


def join(raw, as_of):
    cut1 = as_of - dt.timedelta(days=365)
    bld = {}
    for m in raw["mdr"]:
        rid = m.get("registrationid")
        if rid:
            bld.setdefault(rid, []).append(m)
    firms = defaultdict(lambda: {"names": defaultdict(int), "contacts": defaultdict(int),
                                 "individual": True, "buildings": {}})
    for a in raw["ag"]:
        corp = (a.get("corporationname") or "").strip()
        person = " ".join(x for x in ((a.get("firstname") or "").strip(), (a.get("lastname") or "").strip()) if x)
        display = corp or person
        if not display:
            continue
        key = norm(display) if corp else "IND " + norm(person)
        f = firms[key]
        f["names"][display] += 1
        if corp:
            f["individual"] = False
        if person:
            f["contacts"][person] += 1
        for m in bld.get(a["registrationid"], []):
            end = (m.get("registrationenddate") or "")[:10]
            try:
                end_d = dt.date.fromisoformat(end)
            except ValueError:
                end_d = None
            boro = m.get("boro", "")
            bbl = ""
            if m.get("block") and m.get("lot") and boro in BORO_CODE:
                bbl = BORO_CODE[boro] + m["block"].zfill(5) + m["lot"].zfill(4)
            addr = " ".join(x for x in (m.get("housenumber", ""), m.get("streetname", "")) if x)
            f["buildings"][m.get("buildingid") or m["registrationid"] + addr] = {
                "building_address": f"{addr}, {boro.title()} NY {m.get('zip', '')}".strip(),
                "boro": boro, "zip": m.get("zip", ""), "bin": m.get("bin", ""), "bbl": bbl,
                "registration_id": m["registrationid"], "registration_end_date": end,
                "expired_over_1yr": bool(end_d and end_d < cut1),
                "expired_any": bool(end_d and end_d < as_of),
                "agent_contact_name": person,
            }
    return firms


def firm_record(key, f):
    b = sorted(f["buildings"].values(), key=lambda r: (r["registration_end_date"], r["building_address"]))
    return {
        "key": key,
        "managing_agent_name": max(f["names"], key=f["names"].get),
        "name_variants": sorted(f["names"]),
        "agent_contacts": sorted(f["contacts"], key=f["contacts"].get, reverse=True),
        "is_individual": f["individual"],
        "possible_servicer": bool(SERVICERS.search(key)),
        "n_buildings": len(b),
        "n_expired_any": sum(r["expired_any"] for r in b),
        "n_expired_over_1yr": sum(r["expired_over_1yr"] for r in b),
        "buildings": b,
    }


def build(args):
    as_of = dt.date.fromisoformat(args.as_of)
    raw = load(args.refresh)
    firms = join(raw, as_of)
    recs = [firm_record(k, f) for k, f in firms.items()]
    band = [r for r in recs if args.min <= r["n_buildings"] <= args.max]
    cols = ["managing_agent_name", "firm_key", "is_individual", "possible_servicer", "firm_n_buildings",
            "agent_contact_name", "building_address", "boro", "zip", "bin", "bbl", "registration_id",
            "registration_end_date", "expired_over_1yr", "expired_any"]
    with open(os.path.join(HERE, "hpd_lapse_list.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        for r in sorted(band, key=lambda r: r["managing_agent_name"]):
            for b in r["buildings"]:
                w.writerow({"managing_agent_name": r["managing_agent_name"], "firm_key": r["key"],
                            "is_individual": r["is_individual"], "possible_servicer": r["possible_servicer"],
                            "firm_n_buildings": r["n_buildings"], **{c: b[c] for c in cols if c in b}})
    with open(os.path.join(HERE, "hpd_lapse_lookup.json"), "w", encoding="utf-8") as fh:
        json.dump({"as_of": args.as_of, "band": [args.min, args.max],
                   "firms": {r["key"]: r for r in band}}, fh, separators=(",", ":"))

    def stats(rs):
        return {"firms": len(rs), "buildings": sum(r["n_buildings"] for r in rs),
                "expired_any": sum(r["n_expired_any"] for r in rs),
                "expired_over_1yr": sum(r["n_expired_over_1yr"] for r in rs),
                "firms_with_any_over_1yr": sum(1 for r in rs if r["n_expired_over_1yr"])}
    cur = lambda r: r["n_buildings"] > r["n_expired_any"]  # >=1 building registered past as_of
    corp = [r for r in recs if not r["is_individual"]]
    b10 = [r for r in corp if 10 <= r["n_buildings"] <= 99]
    all_b = {}
    for m in raw["mdr"]:
        all_b[m.get("buildingid")] = (m.get("registrationenddate") or "")[:10]
    cut1 = (as_of - dt.timedelta(days=365)).isoformat()
    summary = {
        "as_of": args.as_of, "band": [args.min, args.max],
        "pulled": {"tesw-yqqr": raw["mdr_pulled"], "feu5-w2e2": raw["ag_pulled"]},
        "raw_rows": {"tesw-yqqr": len(raw["mdr"]), "feu5-w2e2_agent": len(raw["ag"])},
        "citywide_buildings": len(all_b),
        "citywide_expired_any": sum(1 for v in all_b.values() if v and v < args.as_of),
        "citywide_expired_over_1yr": sum(1 for v in all_b.values() if v and v < cut1),
        "distinct_agent_keys": len(recs),
        "band_all": stats(band),
        "band_corporate": stats([r for r in band if not r["is_individual"]]),
        "band_individual": stats([r for r in band if r["is_individual"]]),
        "band_corporate_ex_servicer": stats([r for r in band if not r["is_individual"] and not r["possible_servicer"]]),
        "corp_10_99": stats(b10),
        "corp_10_99_currently_filing": len([r for r in b10 if cur(r)]),
        "partial": False,
    }
    with open(os.path.join(HERE, "hpd_lapse_summary.json"), "w", encoding="utf-8") as fh:
        json.dump(summary, fh, indent=2)
    print(json.dumps(summary, indent=2))


def firm(args):
    if args.all_bands:
        raw = load(False)
        firms = {r["key"]: r for r in (firm_record(k, f) for k, f in join(raw, dt.date.fromisoformat(args.as_of)).items())}
        as_of = args.as_of
    else:
        with open(os.path.join(HERE, "hpd_lapse_lookup.json"), encoding="utf-8") as fh:
            lk = json.load(fh)
        firms, as_of = lk["firms"], lk["as_of"]
    q = norm(args.name)
    hits = [firms[q]] if q in firms else [r for k, r in firms.items() if q and q in k]
    if not hits:
        print(f"No managing agent matching '{args.name}' (key '{q}')."
              + ("" if args.all_bands else " Try --all-bands (firm may sit outside the build band)."))
        return 1
    if len(hits) > 1:
        print(f"{len(hits)} matches - rerun with the exact name:")
        for r in sorted(hits, key=lambda r: -r["n_buildings"])[:25]:
            print(f"  {r['managing_agent_name']}  ({r['n_buildings']} bldgs, {r['n_expired_over_1yr']} >1yr expired)")
        return 2
    r = hits[0]
    print(f"{r['managing_agent_name']} - HPD managing agent of record, as of {as_of}")
    print(f"Agent contact(s) on file: {', '.join(r['agent_contacts'][:3]) or 'n/a'}")
    if r["possible_servicer"]:
        print("WARNING: name matches a mortgage-servicer pattern - not a PM prospect.")
    print(f"{r['n_buildings']} buildings | {r['n_expired_any']} registration expired | "
          f"{r['n_expired_over_1yr']} expired more than 1 year\n")
    rows = [b for b in r["buildings"] if b["expired_any"]] if args.expired_only else r["buildings"]
    for b in rows:
        flag = "EXPIRED >1YR" if b["expired_over_1yr"] else ("expired" if b["expired_any"] else "current")
        print(f"  {b['building_address']:<55} ends {b['registration_end_date']}  {flag}  (reg {b['registration_id']}, BIN {b['bin']})")
    print("\nSource: NYC HPD Multiple Dwelling Registrations (tesw-yqqr) + Registration Contacts "
          "(feu5-w2e2), data.cityofnewyork.us. The city file can lag a recent filing.")
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest="cmd", required=True)
    b = sp.add_parser("build")
    b.add_argument("--refresh", action="store_true")
    b.add_argument("--as-of", default=dt.date.today().isoformat())
    b.add_argument("--min", type=int, default=5)
    b.add_argument("--max", type=int, default=99)
    f = sp.add_parser("firm")
    f.add_argument("name")
    f.add_argument("--expired-only", action="store_true")
    f.add_argument("--all-bands", action="store_true")
    f.add_argument("--as-of", default=dt.date.today().isoformat())
    a = ap.parse_args()
    sys.exit(build(a) if a.cmd == "build" else firm(a))
