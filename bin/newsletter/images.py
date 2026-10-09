"""Hero photography for The Bottleneck: Real Estate.

Every issue gets one photograph of a real place in the territory the newsletter
covers -- NJ/NY metro where the subject allows it, the relevant federal building
where it does not. They are sourced from Wikimedia Commons, which is the only
image source that hands back machine-readable licence metadata, so a photograph
can be cited to the same standard as a number: named file, named licence, link
that resolves.

    python bin/newsletter/images.py      # re-download every image + manifest
    python bin/newsletter/images.py --only the-10936 --out <dir>   # one slug, merged
                                         # into that dir's manifest (site-patch uses
                                         # this so TORQUE never writes the site repo)

Writes <site>/newsletter/img/*.jpg and manifest.json, which build.py reads to
place each hero and to print the credit inside the figure. Re-running is safe and
idempotent; the files are overwritten from Commons.

Rules for changing the slate:
  - Landscape only. The hero crops to a wide band; a portrait source loses its
    subject.
  - Licence must permit commercial use. Public domain and CC0 need no credit and
    get one anyway; CC BY and CC BY-SA are fine WITH the credit the page prints.
    Anything NonCommercial or NoDerivatives does not go on a business site.
  - No named competitor. A rival brokerage's sign on Auctus's newsletter reads as
    an association nobody agreed to.
  - Real places, not stock gestures. No people at laptops. The photograph is
    evidence of a territory, not decoration.
"""
import argparse, json, pathlib, re, urllib.parse, urllib.request

API = "https://commons.wikimedia.org/w/api.php"
OUT = pathlib.Path(r"C:\Users\lionelke\Downloads\Auctus Website New\newsletter\img")
UA = {"User-Agent": "auctus-newsletter-image-sourcing/1.0 (kenneth@auctussystemsops.com)"}

SLATE = [
    ("bottleneck", "File:Skyline of Jersey City Hudson Waterfront.jpg",
     "The Hudson waterfront at Jersey City, looking across from Manhattan."),
    ("the-46-percent", "File:102-104 South Main Street, Phillipsburg, NJ.jpg",
     "Commercial buildings on South Main Street, Phillipsburg, New Jersey."),
    ("the-179", "File:EXTERIOR, EAST FRONT AND SOUTH SIDE - Hudson County Courthouse, 583 Newark Avenue, Jersey City, Hudson County, NJ HABS NJ,9-JERCI,13-2.tif",
     "The cupola of the Hudson County Courthouse, Jersey City."),
    ("the-filing-clock", "File:Hoboken City Hall November 2021 001.jpg",
     "Hoboken City Hall, where the rent-control registration is filed."),
    ("the-fare-act-year", "File:BLOCK OF BROWNSTONE RESIDENCES IN PARK SLOPE OF BROOKLYN NEW YORK CITY. BROOKLYN REMAINS ONE OF AMERICA'S BEST... - NARA - 555920.jpg",
     "A block of brownstone residences in Park Slope, Brooklyn."),
    ("shadow-ai", "File:New Jersey - Newark - Prudential Center IMG 2295 - National Newark Building - Leecourt-Newark Building - Penn Station.jpg",
     "Corporate headquarters buildings in downtown Newark, New Jersey."),
    ("nineteen-days", "File:EXTERIOR, SOUTH ELEVATION, (FRONTAL VIEW) - U.S. Department of the Treasury, 1500 Pennsylvania Avenue Northwest, Washington, District of Columbia, DC HABS DC,WASH,529-3.tif",
     "The south elevation of the U.S. Department of the Treasury, Washington."),
    ("the-275-million", "File:FBI Headquarters - J. Edgar Hoover Building (53840035941).jpg",
     "The J. Edgar Hoover Building, headquarters of the FBI, Washington."),
    ("the-12-percent", "File:Aycrigg Mansion, Main Avenue, Passaic, Passaic County, NJ Photos from Survey HABS NJ-413 - EXTERIOR - VIEW FROM EAST.tif",
     "A house on Main Avenue, Passaic, New Jersey."),
    ("the-71-percent", "File:HISTORIC TOWN OF MULLICA HILL, NJ, GLOUC. CO..JPG",
     "Storefronts in the historic town of Mullica Hill, New Jersey."),
    ("the-5-percent", "File:Newark October 2016 001.jpg",
     "The Newark skyline, New Jersey's largest business district."),
    ("the-10936", "File:Levittown houses. LOC gsc.5a25985.jpg",
     "Houses in Levittown, Long Island, 1958. The mortgage-built suburb."),
]

def api(params):
    url = API + "?" + urllib.parse.urlencode(dict(params, format="json", formatversion="2"))
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return json.load(r)

def clean(html):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", html or "")).strip()

ap = argparse.ArgumentParser()
ap.add_argument("--out", help="image dir (default: the site repo's newsletter/img)")
ap.add_argument("--only", help="comma-separated slugs; merged into the existing manifest")
args = ap.parse_args()
if args.out:
    OUT = pathlib.Path(args.out)
only = set(args.only.split(",")) if args.only else None
OUT.mkdir(parents=True, exist_ok=True)
manifest = []
if only and (OUT / "manifest.json").exists():
    manifest = [e for e in json.loads((OUT / "manifest.json").read_text(encoding="utf-8"))
                if e["slug"] not in only]
for slug, title, caption in SLATE:
    if only and slug not in only:
        continue
    d = api({"action": "query", "titles": title, "prop": "imageinfo",
             "iiprop": "url|extmetadata|size", "iiurlwidth": 1800})
    page = d["query"]["pages"][0]
    if "imageinfo" not in page:
        print(f"  MISSING  {slug}: {title}")
        continue
    ii = page["imageinfo"][0]
    em = ii.get("extmetadata", {})
    lic = clean(em.get("LicenseShortName", {}).get("value", "?"))
    artist = clean(em.get("Artist", {}).get("value", "")) or "Unknown"
    src = ii["thumburl"]
    dest = OUT / f"{slug}.jpg"
    req = urllib.request.Request(src, headers=UA)
    with urllib.request.urlopen(req, timeout=120) as r, open(dest, "wb") as f:
        f.write(r.read())
    manifest.append({"slug": slug, "file": dest.name, "caption": caption,
                     "commons": title, "licence": lic, "artist": artist,
                     "page": ii["descriptionurl"], "kb": dest.stat().st_size // 1024})
    print(f"  {dest.name:<24} {lic:<16} {dest.stat().st_size//1024:>5} KB  {artist[:44]}")

(OUT / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
print(f"\n{len(manifest)} images in manifest -> {OUT}")
