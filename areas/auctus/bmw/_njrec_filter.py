import re, json, os, csv, glob, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WIKI = os.path.join(HERE, "..", "..", "..", "JARVIS", "wiki", "raw", "agents", "bmw")

COUNTY = {}


def add(cty, towns):
    for t in towns:
        COUNTY[t.upper()] = cty


add("Bergen", "Allendale;Alpine;Bergenfield;Bogota;Carlstadt;Cliffside Park;Closter;Cresskill;Demarest;Dumont;East Rutherford;Edgewater;Elmwood Park;Emerson;Englewood;Englewood Cliffs;Fair Lawn;Fairview;Fort Lee;Franklin Lakes;Garfield;Glen Rock;Hackensack;Harrington Park;Hasbrouck Heights;Haworth;Hillsdale;Ho-Ho-Kus;Ho Ho Kus;Leonia;Little Ferry;Lodi;Lyndhurst;Mahwah;Maywood;Midland Park;Montvale;Moonachie;New Milford;North Arlington;Northvale;Norwood;Oakland;Old Tappan;Oradell;Palisades Park;Paramus;Park Ridge;Ramsey;Ridgefield;Ridgefield Park;Ridgewood;River Edge;River Vale;Rochelle Park;Rockleigh;Rutherford;Saddle Brook;Saddle River;South Hackensack;Teaneck;Tenafly;Teterboro;Upper Saddle River;Waldwick;Wallington;Westwood;Woodcliff Lake;Wood-Ridge;Wood Ridge;Wyckoff;Township Of Washington".split(";"))
add("Essex", "Belleville;Bloomfield;Caldwell;Cedar Grove;East Orange;Essex Fells;Fairfield;Glen Ridge;Irvington;Livingston;Maplewood;Millburn;Short Hills;Montclair;Upper Montclair;Newark;North Caldwell;Nutley;Orange;Roseland;South Orange;Verona;West Caldwell;West Orange".split(";"))
add("Morris", "Boonton;Butler;Chatham;Chester;Denville;Dover;East Hanover;Florham Park;Whippany;Cedar Knolls;Harding;Green Village;New Vernon;Jefferson;Oak Ridge;Lake Hopatcong;Kinnelon;Lincoln Park;Long Hill;Gillette;Millington;Stirling;Madison;Mendham;Brookside;Mine Hill;Montville;Towaco;Pine Brook;Morris Plains;Morristown;Convent Station;Mountain Lakes;Mount Arlington;Mount Olive;Budd Lake;Flanders;Netcong;Parsippany;Lake Hiawatha;Pequannock;Pompton Plains;Randolph;Riverdale;Rockaway;Roxbury;Succasunna;Ledgewood;Kenvil;Landing;Victory Gardens;Long Valley;Wharton;Hibernia".split(";"))
add("Union", "Berkeley Heights;Clark;Cranford;Elizabeth;Fanwood;Garwood;Hillside;Kenilworth;Linden;Mountainside;New Providence;Plainfield;Rahway;Roselle;Roselle Park;Scotch Plains;Springfield;Summit;Union;Westfield;Winfield;Vauxhall".split(";"))
add("Middlesex", "Carteret;Cranbury;Dunellen;East Brunswick;Edison;Helmetta;Highland Park;Jamesburg;Metuchen;Middlesex;Milltown;Monroe Township;Monroe Twp;New Brunswick;North Brunswick;Old Bridge;Perth Amboy;Piscataway;Plainsboro;Sayreville;Parlin;South Amboy;South Brunswick;Monmouth Junction;Kendall Park;Dayton;South Plainfield;South River;Spotswood;Woodbridge;Iselin;Colonia;Avenel;Fords;Port Reading;Sewaren;Keasbey;Laurence Harbor;Matawan Middlesex".split(";"))
add("Monmouth", "Aberdeen;Allenhurst;Allentown;Asbury Park;Atlantic Highlands;Avon-by-the-Sea;Avon By The Sea;Belmar;Bradley Beach;Brielle;Colts Neck;Deal;Eatontown;Englishtown;Fair Haven;Farmingdale;Freehold;Hazlet;Highlands;Holmdel;Howell;Interlaken;Keansburg;Keyport;Lake Como;Little Silver;Loch Arbour;Long Branch;Manalapan;Manasquan;Marlboro;Matawan;Middletown;Millstone Township;Monmouth Beach;Neptune;Neptune City;Ocean Township;Oakhurst;Wanamassa;Oceanport;Red Bank;Roosevelt;Rumson;Sea Bright;Sea Girt;Shrewsbury;Spring Lake;Spring Lake Heights;Tinton Falls;Union Beach;Upper Freehold;Wall;Wall Township;West Long Branch;Cliffwood;Morganville;Lincroft;Leonardo;Belford;Port Monmouth;North Middletown;Navesink;Fort Monmouth;Adelphia;Wickatunk".split(";"))
add("Passaic", "Bloomingdale;Clifton;Haledon;Hawthorne;Little Falls;North Haledon;Passaic;Paterson;Pompton Lakes;Prospect Park;Ringwood;Totowa;Wanaque;Wayne;West Milford;Woodland Park;Hewitt".split(";"))
add("Somerset", "Bedminster;Bernards;Basking Ridge;Bernardsville;Bound Brook;Branchburg;Bridgewater;Far Hills;Franklin Township Somerset;Somerset;Kingston;Green Brook;Hillsborough;Manville;Millstone;Montgomery;Skillman;Belle Mead;Blawenburg;Neshanic Station;North Plainfield;Peapack;Gladstone;Peapack-Gladstone;Raritan;Rocky Hill;Somerville;South Bound Brook;Warren;Watchung;Martinsville;Liberty Corner;Zarephath;Pluckemin;Lyons".split(";"))
COUNTY.pop("", None)

FRANCHISE = [
    "COLDWELL BANKER", "WEICHERT", "RE/MAX", "REMAX", "RE MAX", "KELLER WILLIAMS", "CENTURY 21",
    "BERKSHIRE HATHAWAY", "COMPASS RE", "COMPASS NEW JERSEY", "SOTHEBY", "CORCORAN", "CHRISTIE'S",
    "CHRISTIES INTERNATIONAL", "EXP REALTY", "REALTY EXECUTIVES", "ERA ", "BETTER HOMES AND GARDENS",
    "HOWARD HANNA", "DOUGLAS ELLIMAN", "REDFIN", "OPENDOOR", "EXIT REALTY", "REALTY ONE GROUP",
    "UNITED REAL ESTATE", "HOMESMART", "NEXTHOME", "REAL BROKER", "REALTY MARK", "KELLER WILLIAMS",
    "PRUDENTIAL", "GLORIA NILSON", "BURGDORFF", "SIGNATURE REALTY NJ", "EXP ", "FATHOM REALTY",
    "HOMESERVICES", "LPT REALTY", "SERHANT", "ELLIMAN", "COLDWELL", "WEICHERT REALTORS",
    "KW ", "C21", "CENTURY21", "REALMART", "HOMEZU", "FLAT FEE", "ASSIST-2-SELL", "HELP-U-SELL",
    "REALTY EXECUTIVES", "CROSSROADS REALTY", "DIANE TURTON", "KISLAK", "MARCUS & MILLICHAP",
    "CBRE", "CUSHMAN", "JLL ", "COLLIERS", "NEWMARK", "AVISON YOUNG", "EXP WORLD",
]


def norm(s):
    s = s.upper()
    s = re.sub(r"&", " AND ", s)
    s = re.sub(r"[^A-Z0-9 ]", " ", s)
    s = re.sub(r"\b(LLC|L L C|INC|INCORPORATED|CO|CORP|CORPORATION|LTD|LP|LLP|PC|PA|THE)\b", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def parse_addr(block):
    parts = [p.strip() for p in block.split("|") if p.strip()]
    city = state = zipc = ""
    for p in reversed(parts):
        m = re.match(r"^(.*?),\s*([A-Z]{2})\s+(\d{5})", p)
        if m:
            city, state, zipc = m.group(1).strip(), m.group(2), m.group(3)
            break
    biz = parts[0] if parts else ""
    street = " ".join(parts[1:-1]) if len(parts) > 2 else ""
    return biz, street, city, state, zipc


def main():
    rows = json.load(open(os.path.join(HERE, "_njrec_companies.json"), encoding="utf-8"))
    print("registry rows:", len(rows))

    # prior-run dedupe corpus: exact + normalized-prefix (substring-only dedupe is RETIRED)
    prior = set()
    for f in glob.glob(os.path.join(WIKI, "*.csv")):
        with open(f, encoding="utf-8", errors="replace") as fh:
            for r in csv.DictReader(fh):
                c = (r.get("company") or "").strip()
                if c:
                    prior.add(norm(c))
    # second dedupe corpus: dyno/bmw outbound.json lead_ids (813 slugs)
    ob = os.path.join(HERE, "outbound.json")
    if os.path.exists(ob):
        for x in json.load(open(ob, encoding="utf-8")).get("per_lead", []):
            lid = x.get("lead_id")
            if lid:
                prior.add(norm(lid.replace("-", " ")))
    prior_norm = {p for p in prior if p}
    print("prior companies (normalized):", len(prior_norm))

    out, resid, cut = [], {}, {"franchise": 0, "outcounty": 0, "dup": 0, "outstate": 0}
    for r in rows:
        biz, street, city, state, zipc = parse_addr(r["addr_block"])
        name = r["name"]
        up = name.upper()
        if state and state != "NJ":
            cut["outstate"] += 1
            continue
        cty = COUNTY.get(city.upper())
        if not cty:
            resid[city.upper()] = resid.get(city.upper(), 0) + 1
            cut["outcounty"] += 1
            continue
        if any(f in up or f in biz.upper() for f in FRANCHISE):
            cut["franchise"] += 1
            continue
        n = norm(name)
        dup = n in prior_norm or any(
            (n and p and (n.startswith(p) or p.startswith(n)) and min(len(n), len(p)) >= 6)
            for p in prior_norm)
        if dup:
            cut["dup"] += 1
            continue
        out.append({"ref": r["ref"], "name": name, "biz": biz, "street": street,
                    "city": city, "county": cty, "zip": zipc})

    print("CUTS:", cut)
    print("IN-FOOTPRINT NON-FRANCHISE NET-NEW CANDIDATES:", len(out))
    from collections import Counter
    print("by county:", Counter(x["county"] for x in out).most_common())
    json.dump(out, open(os.path.join(HERE, "_njrec_candidates.json"), "w", encoding="utf-8"), indent=0)
    top = sorted(resid.items(), key=lambda x: -x[1])[:60]
    print("TOP UNMAPPED CITIES (check for missed towns):")
    for c, n in top:
        print("   ", c, n)


if __name__ == "__main__":
    main()
