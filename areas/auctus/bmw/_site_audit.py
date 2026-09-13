"""
NY-9.5 Site Audit — brokerage homepage compliance scanner
Checks two independent liabilities per the 2026-09-10 Mercedes brief:
  1. NY DOS Rule 175.29(c): Equal Housing Opportunity notice absent
  2. CIPA §631 exposure: GA4 / GTM / Meta Pixel / session-recording scripts present

Input:  _site_audit_urls.json  (name → {url, verified, source})
Output: _site_audit_out.json   (full results)
        _site_audit_leads.csv  (cold-email-ready, sorted by risk)

Usage:
    python _site_audit.py
    python _site_audit.py --limit 20     # cap at first N firms
    python _site_audit.py --verified-only # skip inferred URLs
"""

import csv
import html
import json
import re
import sys
import time
from pathlib import Path

try:
    import requests
except ImportError:
    sys.exit("pip install requests")

# ---------------------------------------------------------------------------
# Config
# ---------------------------------------------------------------------------

SIDECAR = Path(__file__).with_name("_site_audit_urls.json")
OUT_JSON = Path(__file__).with_name("_site_audit_out.json")
OUT_CSV  = Path(__file__).with_name("_site_audit_leads.csv")

UA = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
    ),
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
}

TIMEOUT = 30
SLEEP   = 0.8  # seconds between requests — be a polite crawler

# ---------------------------------------------------------------------------
# Detection patterns
# ---------------------------------------------------------------------------

# Fair housing — 175.29(c): absence of ANY of these = flag
# Patterns are intentionally specific to avoid CSS/JS false positives.
FAIR_HOUSING_SIGNALS = [
    # Canonical phrase — most reliable
    re.compile(r"equal\s+housing\s+opportunit", re.I),
    re.compile(r"equal\s+opportunity\s+housing", re.I),
    # Common image/class naming conventions used by MLS/NAR compliant sites
    re.compile(r"equal.housing", re.I),      # equal-housing, equal_housing, equalhousing
    re.compile(r"fair.housing", re.I),       # fair-housing, fair_housing, fairhousing
    # EHO as an attribute VALUE (img src, alt, class) — not bare text to avoid CSS hits
    re.compile(r"""(?:src|alt|class|href)\s*=\s*["'][^"']*\beho\b[^"']*["']""", re.I),
    # Government links — HUD or DOS fair housing pages
    re.compile(r"""href\s*=\s*["'][^"']*hud\.gov[^"']*["']""", re.I),
    re.compile(r"""href\s*=\s*["'][^"']*dos\.ny\.gov[^"']*["']""", re.I),
]

# CIPA trackers — presence of ANY = flag (§631 session-wiretapping theory)
CIPA_TRACKERS = [
    # Google Analytics 4 / Tag Manager
    ("GA4",        re.compile(r"googletagmanager\.com/gtm\.js", re.I)),
    ("GA4",        re.compile(r"google-analytics\.com/analytics\.js", re.I)),
    ("GA4",        re.compile(r"google-analytics\.com/gtag/js", re.I)),
    ("GA4",        re.compile(r"""gtag\s*\(\s*["']config["']""", re.I)),
    ("GTM",        re.compile(r"googletagmanager\.com/ns\.html", re.I)),
    # Meta / Facebook Pixel
    ("MetaPixel",  re.compile(r"connect\.facebook\.net/[a-z_]+/fbevents\.js", re.I)),
    ("MetaPixel",  re.compile(r"facebook\.com/tr\b", re.I)),
    ("MetaPixel",  re.compile(r"""fbq\s*\(\s*["']init["']""", re.I)),
    # Session-recording tools — also implicated under CIPA session-replay theory
    ("Hotjar",     re.compile(r"static\.hotjar\.com", re.I)),
    ("Hotjar",     re.compile(r"hjid\s*:", re.I)),
    ("Clarity",    re.compile(r"clarity\.ms/tag/", re.I)),
    ("FullStory",  re.compile(r"fullstory\.com/s/fs\.js", re.I)),
    ("FullStory",  re.compile(r"_fs_org\s*=", re.I)),
    ("MouseFlow",  re.compile(r"mouseflow\.com", re.I)),
    ("LuckyOrange",re.compile(r"luckyorange\.com", re.I)),
    ("SessionCam", re.compile(r"sessioncam\.com", re.I)),
]

# ---------------------------------------------------------------------------
# Core checker
# ---------------------------------------------------------------------------

def audit_site(name: str, entry: dict, session: requests.Session) -> dict:
    url = entry["url"]
    result = {
        "name": name,
        "url": url,
        "verified_url": entry.get("verified", False),
        "source": entry.get("source", "unknown"),
        "county": entry.get("county", ""),
        "city": entry.get("city", ""),
        "licensees": entry.get("licensees", 0),
        # compliance fields
        "http_status": None,
        "final_url": None,
        "reachable": False,
        "fair_housing_found": False,
        "fair_housing_signals": [],
        "cipa_trackers_found": [],
        "cipa_exposed": False,
        "risk_level": "unknown",  # BOTH | CIPA | FH | CLEAN | ERROR
        "error": None,
    }
    try:
        r = session.get(url, timeout=TIMEOUT, allow_redirects=True)
        result["http_status"] = r.status_code
        result["final_url"]   = r.url
        if r.status_code >= 400:
            result["error"] = f"HTTP {r.status_code}"
            result["risk_level"] = "ERROR"
            return result

        result["reachable"] = True
        body = r.text

        # ---- Fair housing check ----
        fh_hits = []
        for pat in FAIR_HOUSING_SIGNALS:
            if pat.search(body):
                fh_hits.append(pat.pattern[:60])
        result["fair_housing_found"]   = bool(fh_hits)
        result["fair_housing_signals"] = fh_hits

        # ---- CIPA tracker check ----
        cipa_hits = []
        seen_labels = set()
        for label, pat in CIPA_TRACKERS:
            if label not in seen_labels and pat.search(body):
                cipa_hits.append(label)
                seen_labels.add(label)
        result["cipa_trackers_found"] = cipa_hits
        result["cipa_exposed"]        = bool(cipa_hits)

        # ---- Risk scoring ----
        fh_missing  = not result["fair_housing_found"]
        cipa_exposed = result["cipa_exposed"]
        if fh_missing and cipa_exposed:
            result["risk_level"] = "BOTH"      # P0 cold email target
        elif cipa_exposed:
            result["risk_level"] = "CIPA"      # strong hook
        elif fh_missing:
            result["risk_level"] = "FH"        # good hook
        else:
            result["risk_level"] = "CLEAN"     # no issue found

    except requests.exceptions.SSLError as e:
        result["error"] = f"SSL: {str(e)[:80]}"
        result["risk_level"] = "ERROR"
    except requests.exceptions.ConnectionError as e:
        result["error"] = f"ConnErr: {str(e)[:80]}"
        result["risk_level"] = "ERROR"
    except requests.exceptions.Timeout:
        result["error"] = "Timeout"
        result["risk_level"] = "ERROR"
    except Exception as e:
        result["error"] = str(e)[:120]
        result["risk_level"] = "ERROR"

    return result


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=0, help="Cap at N firms (0=all)")
    parser.add_argument("--verified-only", action="store_true",
                        help="Only scan entries with verified=true in sidecar")
    args = parser.parse_args()

    if not SIDECAR.exists():
        sys.exit(f"Sidecar not found: {SIDECAR}\nRun site_audit_prep.py or create it manually.")

    targets: dict = json.loads(SIDECAR.read_text(encoding="utf-8"))
    print(f"Loaded {len(targets)} targets from sidecar")

    if args.verified_only:
        targets = {k: v for k, v in targets.items() if v.get("verified")}
        print(f"  → {len(targets)} verified-only")

    if args.limit:
        targets = dict(list(targets.items())[:args.limit])
        print(f"  → capped at {args.limit}")

    session = requests.Session()
    session.headers.update(UA)

    results = {}
    risk_counts = {"BOTH": 0, "CIPA": 0, "FH": 0, "CLEAN": 0, "ERROR": 0, "unknown": 0}

    for i, (name, entry) in enumerate(targets.items(), 1):
        url = entry.get("url", "")
        if not url:
            print(f"[{i:3}/{len(targets)}] SKIP  {name[:45]} — no URL")
            continue

        r = audit_site(name, entry, session)
        results[name] = r
        risk_counts[r["risk_level"]] = risk_counts.get(r["risk_level"], 0) + 1

        # Console line
        trackers_str = ",".join(r["cipa_trackers_found"]) or "none"
        fh_str = "FH:OK " if r["fair_housing_found"] else "FH:--- "
        print(
            f"[{i:3}/{len(targets)}] {r['risk_level']:5}  "
            f"{name[:42]:<42} {fh_str}  "
            f"CIPA:{trackers_str[:30]:<30}  "
            f"{'[inferred]' if not r['verified_url'] else ''}"
        )
        if r.get("error"):
            print(f"         ERR: {r['error']}")

        time.sleep(SLEEP)

    # Save JSON
    OUT_JSON.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(f"\nSaved {len(results)} results → {OUT_JSON.name}")

    # Save CSV (cold-email ready)
    risk_order = {"BOTH": 0, "CIPA": 1, "FH": 2, "CLEAN": 3, "ERROR": 4, "unknown": 5}
    sorted_results = sorted(results.values(), key=lambda x: (risk_order.get(x["risk_level"], 9), -x.get("licensees", 0)))

    with open(OUT_CSV, "w", newline="", encoding="utf-8") as f:
        fieldnames = [
            "risk_level", "name", "url", "county", "city", "licensees",
            "fair_housing_found", "cipa_trackers", "verified_url", "error",
        ]
        w = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        w.writeheader()
        for r in sorted_results:
            w.writerow({
                "risk_level":         r["risk_level"],
                "name":               r["name"],
                "url":                r["url"],
                "county":             r["county"],
                "city":               r["city"],
                "licensees":          r.get("licensees", ""),
                "fair_housing_found": r["fair_housing_found"],
                "cipa_trackers":      ";".join(r["cipa_trackers_found"]),
                "verified_url":       r["verified_url"],
                "error":              r.get("error", ""),
            })
    print(f"Saved cold-email CSV → {OUT_CSV.name}")

    # Summary
    print("\n=== AUDIT SUMMARY ===")
    reachable = sum(1 for r in results.values() if r.get("reachable"))
    print(f"Reachable: {reachable}/{len(results)}")
    for level in ("BOTH", "CIPA", "FH", "CLEAN", "ERROR"):
        n = risk_counts.get(level, 0)
        bar = "█" * n
        print(f"  {level:5} {n:3}  {bar}")
    print(f"\nTop targets (BOTH — two liabilities):")
    both = [r for r in sorted_results if r["risk_level"] == "BOTH"]
    for r in both[:10]:
        print(f"  {r['name'][:50]}  {r['url']}")
    if not both:
        print("  (none yet — run with more URLs or --verified-only)")


if __name__ == "__main__":
    main()
