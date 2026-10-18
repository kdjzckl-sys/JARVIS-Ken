"""dyno routing pass 2026-10-17 (C-Suite COO seat): verified, Tri-State-first cohort.

Deterministic. No model. Network use is DNS only (MX lookups over DoH) and,
with --pubcheck, a read-only fetch of the lead's OWN firm site to see whether
the exact address is published there. Nothing is sent, nothing is written to
deals.json or log.csv.

Gates (dyno.md): ICP -> compliance -> per-channel (email/social/referral);
phone is captured for lambo's calls, never a cold channel; spark is follow-up
only and needs logged consent (none exists in the store).

Outputs:
  areas/auctus/bmw/outbound.json        routing snapshot (Outbound panel contract)
  areas/auctus/dyno/2026-10-17-cohort.json   per-lead detail + cohort lists
"""
from __future__ import annotations

import concurrent.futures as cf
import importlib.util
import json
import re
import sys
import urllib.request
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DEALS = ROOT / "areas/auctus/lambo/deals.json"
SIDECAR = ROOT / "areas/auctus/enrich/channels.json"
LOG = ROOT / "areas/auctus/lambo/log.csv"
SUPP = ROOT / "areas/auctus/cruise/suppression.txt"
PIPE_TS = ROOT / "jarvis-ui/apps/web/config/pipelines.ts"
OUT = ROOT / "areas/auctus/bmw/outbound.json"
DETAIL = ROOT / "areas/auctus/dyno/2026-10-17-cohort.json"
PUBCACHE = ROOT / "areas/auctus/dyno/2026-10-17-pubcheck.json"

sys.stdout.reconfigure(encoding="utf-8")

# --- reuse the bin/enrich market gate (10-16) by path, never by `import`
_spec = importlib.util.spec_from_file_location("phones", ROOT / "bin/enrich/phones.py")
phones = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(phones)
US_STATES, TRI = phones.US_STATES, phones.TRI_STATE_STATES


# ---------------------------------------------------------------- window
def window_keys() -> list[str]:
    """First two stage keys of the auctus pipeline, read from pipelines.ts."""
    txt = PIPE_TS.read_text(encoding="utf-8")
    block = txt[txt.index("auctus: {"):]
    block = block[block.index("stages: ["):]
    keys = re.findall(r'key:\s*"([a-z_]+)"', block[: block.index("]")])
    return keys


# ---------------------------------------------------------------- helpers
def fix(s: str) -> str:
    return (s or "").replace("Â·", "·").replace("Â·", "·")


def dm_name(sub: str):
    sub = fix(sub).replace("·", "|")
    head = re.split(r"[|\-—,]", sub)[0].strip()
    head = re.sub(r"\b(Dr|Mr|Ms|Mrs|Jr|Sr|III|II|CPA|Esq|PhD|Ph\.D)\b\.?", "", head)
    parts = [re.sub(r"[^A-Za-z]", "", p) for p in head.split()]
    parts = [p for p in parts if len(p) > 1]
    if len(parts) < 2:
        return None
    return parts[0].lower(), parts[-1].lower()


STATUS = {"not-found", "notfound", "none-found", "nonefound", "guessed", "pattern-matched",
          "patternmatched", "unknown", "n/a", "na", "none", "tbd", "pending", "unverified",
          "verified", "missing", "no", "null", ""}
PLACEHOLDER = re.compile(r"^(first|last|f|l|firstname|lastname|firstinitial|lastinitial|flast|"
                         r"firstlast|firstl|first_initial|yourname|name|email)$")
ROLE = re.compile(r"^(info|contact|hello|hi|admin|office|sales|support|team|inquiries|inquiry|"
                  r"general|reception|frontdesk|mail|email|hiring|careers|jobs|success|marketing|"
                  r"abuse|postmaster|noreply|no-reply|billing|accounts|service|help|leasing|"
                  r"rentals|management|webmaster|newsletter|title|orders|closings|escrow|frontoffice)$", re.I)
FREEMAIL = {"gmail.com", "aol.com", "yahoo.com", "hotmail.com", "outlook.com", "icloud.com",
            "verizon.net", "optonline.net", "comcast.net", "msn.com"}

NEG_PROV = [r"pattern-?matched,? not verified", r"email is pattern-?matched",
            r"email.{0,40}\bguess(ed)?\b", r"\bemail\b.{0,30}\binferred\b",
            r"pattern never substituted", r"email.{0,30}not published", r"address not published",
            r"email.{0,20}\(pattern", r"pattern[- ]matched"]
POS_PROV = [r"verified email", r"email verified", r"email is verified", r"address is verified",
            r"\bemail\b.{0,60}\bpublished\b", r"published (?:direct )?email",
            r"email both (?:caught|printed|on)\b", r"email.{0,40}(?:from|on) (?:the )?(?:firm'?s? )?(?:own )?site",
            r"email.{0,40}\bon (?:his|her|their) own (?:bio|team|profile) page",
            r"verified on (?:his|her|their) own bio page", r"email.{0,30}first-party",
            r"first-party.{0,40}email"]
COMPETITOR = [r"AI innovation arm", r"sells? AI implementation", r"AI readiness assessment",
              r"\bAI (?:practice|arm|lab)\b", r"in-house AI (?:product|arm)", r"AI (?:consultancy|agency)"]
DNC = re.compile(r"\b(?:do not (?:call|contact|email)|don'?t (?:call|contact)|dnc|unsubscribe|"
                 r"remove me|opt(?:ed)?[- ]?out|no (?:further )?contact|not interested - stop)\b", re.I)


def has(pats, text):
    for p in pats:
        m = re.search(p, text, re.I)
        if m:
            return m.group(0)
    return None


# ---------------------------------------------------------------- state / tier
ZIP_ST = re.compile(r"\b([A-Z]{2})\s+\d{5}\b")
CITY_ST = re.compile(r"([A-Z][A-Za-z.\- ]+),\s*([A-Z]{2})\b")


def lead_state(d: dict, phone: str):
    s = phones.lead_state(d)
    if s:
        return s, "subtitle"
    notes = fix(d.get("notes") or "")
    tail = notes.split("·")[-1].strip()
    m = re.fullmatch(r"[A-Z][A-Za-z.\- ]+,\s*([A-Z]{2})", tail)
    if m and m.group(1) in US_STATES:
        return m.group(1), "notes-tail"
    m = ZIP_ST.search(notes)
    if m and m.group(1) in US_STATES:
        return m.group(1), "notes-address"
    digits = re.sub(r"\D", "", phone or "")[-10:]
    if len(digits) == 10 and digits[:3] in phones.US_AREA:
        return phones.US_AREA[digits[:3]], "phone-areacode(weak)"
    return "", "none"


# ---------------------------------------------------------------- segment
def segment(d: dict) -> str:
    src = (d.get("source") or "").lower()
    t = (d.get("title", "") + " " + fix(d.get("notes", ""))[:400]).lower()
    rules = [
        ("enterprise", ["enterprise:"]),
        ("automotive-wow", ["wow-ny-automotive"]),
        ("title-mortgage", ["title", "mortgage"]),
        ("insurance", ["insurance"]),
        ("accounting", ["accounting"]),
        ("ib-pe", ["ib-pe"]),
        ("hedge-fund", ["hedgefund"]),
        ("vc-startups", ["vc-startups"]),
        ("financial-services", ["financial-services", "ai-investment"]),
        ("healthcare", ["healthcare"]),
        ("hospitality", ["hospitality"]),
        ("field-services", ["westchester"]),
        ("real-estate", ["re-expansion", "real-estate", "property-management", "pm-frontdesk",
                         "residential-pm", "landlord", "permit-sweep", "towndesk", "rentcontrol",
                         "brokerage", "nyc-residential"]),
    ]
    for seg, keys in rules:
        if any(k in src for k in keys):
            return seg
    # bmw:master and other mixed batches: read the record (company name first, then DM title, then notes)
    name = (d.get("title") or "").lower()
    dmt = fix(d.get("subtitle") or "").lower()
    if re.search(r"\btitle\b|\babstract\b|\bsettlement", name) or re.search(r"\bmortgage|\blending|\bloans?\b|\bfunding\b", name):
        return "title-mortgage"
    if re.search(r"realt|real estate|propert|homes\b|sotheby|elliman|compass|century 21|re/?max|keller|coldwell|\bexr\b", name) \
            or re.search(r"\bbroker\b|principal broker|broker of record|realtor", dmt):
        return "real-estate"
    t = name + " " + dmt + " " + t
    kw = [("title-mortgage", r"\btitle (?:agency|insurance|company)|\bmortgage|\blending\b|\bloans?\b"),
          ("insurance", r"\binsurance agency|\bp&c\b|\bbroker of record"),
          ("accounting", r"\bcpa|\baccounting"),
          ("healthcare", r"\bhealth|\bmedical|\bclinic|\bdental"),
          ("real-estate", r"realt|real estate|brokerage|property management|\bleasing|landlord|\bbroker")]
    for seg, p in kw:
        if re.search(p, t):
            return seg
    return "other"


# ---------------------------------------------------------------- MX over DoH
def mx(domain: str):
    try:
        req = urllib.request.Request(
            f"https://cloudflare-dns.com/dns-query?name={domain}&type=MX",
            headers={"accept": "application/dns-json"})
        j = json.load(urllib.request.urlopen(req, timeout=10))
        ans = [a.get("data", "") for a in j.get("Answer", []) if a.get("type") == 15]
        if j.get("Status") == 3:
            return "nxdomain", []
        return ("ok" if ans else "no-mx"), ans
    except Exception as e:  # transport failure is NOT a pass
        return "lookup-failed", [str(e)[:80]]


# ---------------------------------------------------------------- publication check
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"
PATHS = ["", "contact", "contact-us", "about", "team", "our-team"]


def fetch(url: str) -> str:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=7) as r:
            if 200 <= r.status < 300:
                return r.read(1_500_000).decode("utf-8", "replace")
    except Exception:
        return ""
    return ""


def pubcheck(email: str, extra_urls: list[str]):
    """Is this exact address printed on the firm's own site? Returns source URL or None."""
    domain = email.split("@", 1)[1]
    urls = []
    for u in extra_urls:
        if domain in u and u not in urls:
            urls.append(u)
    for p in PATHS:
        urls.append(f"https://{domain}/{p}")
        urls.append(f"https://www.{domain}/{p}")
    target = email.lower()
    for u in urls[:12]:
        html = fetch(u).lower()
        if not html:
            continue
        html = html.replace("&#64;", "@").replace("&#46;", ".").replace("[at]", "@")
        if target in html or f"mailto:{target}" in html:
            return u
    return None


# ---------------------------------------------------------------- channel verdicts
def email_verdict(raw: str, d: dict, side: dict):
    e = (raw or "").strip()
    if not e:
        return "absent", None
    le = e.lower()
    if le in STATUS:
        return "status-string", None
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[a-z]{2,}", le):
        return "malformed", None
    local, domain = le.split("@", 1)
    flat = re.sub(r"[._-]", "", local)
    if PLACEHOLDER.match(local) or PLACEHOLDER.match(flat) or re.sub(r"(first|last|initial|name)", "", flat) == "":
        return "unsubstituted-template", None
    if ROLE.match(local):
        return "role-address", None
    return "shape-ok", e


def li_verdict(v: str, d: dict):
    v = (v or "").strip()
    if not v or v.lower() in STATUS:
        return "absent" if not v else "status-string"
    m = re.search(r"linkedin\.com/in/([a-z0-9\-%_]+)", v.lower())
    if not m:
        return "company-page-not-person" if "linkedin.com/company" in v.lower() else "not-a-person-url"
    nm = dm_name(d.get("subtitle", ""))
    if not nm:
        return "no-named-dm"
    slug = m.group(1).replace("-", "")
    f, l = nm
    if f in slug and l in slug:
        return "OK"
    if l in slug and slug.startswith(f[0]):
        return "OK"  # initial + surname, e.g. /in/jsmith
    return "name-mismatch"


def handle_verdict(v: str, d: dict):
    v = (v or "").strip()
    if not v or v.lower() in STATUS:
        return "absent" if not v else "status-string"
    h = re.sub(r"^.*?(instagram|twitter|x)\.com/", "", v.lower()).strip("/@").split("?")[0]
    h = re.sub(r"[._]", "", h)
    nm = dm_name(d.get("subtitle", ""))
    if not nm:
        return "brand-handle-no-named-dm"
    return "OK" if nm[0] in h and nm[1] in h else "brand-handle-not-person"


def referral_verdict(v: str):
    v = (v or "").strip()
    if not v or v.lower() in STATUS:
        return "absent" if not v else "status-string"
    lv = v.lower()
    if lv.startswith(("cold-", "cold_")):
        return "cold-research-annotation"
    if re.search(r"\b(network|alumni|association|community|affiliat|member)", lv) and not re.search(r"\b[A-Z][a-z]+ [A-Z][a-z]+\b", v):
        return "population-not-a-named-mutual"
    if re.search(r"\b[A-Z][a-z]+ [A-Z][a-z]+\b", v) and re.search(r"\b(knows|intro|mutual|connected|friend|colleague|via)\b", lv):
        return "OK"
    return "no-named-mutual"


def write_atomic(path: Path, text: str):
    """temp + os.replace, LF, no BOM; retry on a Windows sharing violation."""
    import os
    import time
    tmp = path.with_name(path.name + ".tmp-dyno")
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    for i in range(10):
        try:
            os.replace(tmp, path)
            return
        except OSError:
            time.sleep(0.3 * (i + 1))
    raise OSError(f"could not replace {path}")


# ---------------------------------------------------------------- main
def main(do_pub: bool):
    wk = window_keys()
    store = json.load(DEALS.open(encoding="utf-8-sig"))
    deals = store["deals"]
    stage_order = ["sourced", "contacted", "replied", "meeting", "proposal", "won", "lost"]
    window = [d for d in deals if d.get("stage") in wk]
    handed = sum(1 for d in deals if d.get("stage") in stage_order[2:5])
    side = json.load(SIDECAR.open(encoding="utf-8-sig")).get("leads", {})
    supp = {l.split("#")[0].strip().lower() for l in SUPP.read_text(encoding="utf-8").splitlines()} - {""}
    logtxt = LOG.read_text(encoding="utf-8", errors="replace")
    log_lower = logtxt.lower()
    drafted_cos = Counter()
    for line in logtxt.splitlines():
        parts = line.split(",")
        if len(parts) > 2 and parts[2] == "drafted":
            drafted_cos[parts[1].strip().lower()] += 1
    # downstream artifacts per channel (dir/file names carry the lead slug)
    art = {}
    for ch in ("cruise", "apex", "paddock", "spark"):
        names = []
        base = ROOT / "areas/auctus" / ch
        if base.exists():
            for p in base.rglob("*"):
                names.append(str(p.relative_to(base)).lower().replace("\\", "/"))
        art[ch] = " ".join(names)

    rows = []
    email_domains = set()
    for d in window:
        ch = d.get("channels") or {}
        sch = (side.get(d["id"]) or {}).get("channels", {})
        notes = fix(d.get("notes") or "")
        text = fix(d.get("subtitle", "")) + "  " + notes + "  " + (d.get("next_action") or "")
        q = d.get("qual") or {}
        phone = (ch.get("phone") or (sch.get("phone") or {}).get("value") or "")
        st, st_src = lead_state(d, phone)
        tier = phones.market_tier(st)
        seg = segment(d)
        r = {"id": d["id"], "title": d.get("title"), "dm": fix(d.get("subtitle", ""))[:90],
             "stage": d["stage"], "source": d.get("source"), "fit": q.get("fit"), "score": q.get("score"),
             "segment": seg, "state": st, "state_src": st_src, "tier": tier, "checks": {}, "drops": []}

        # ICP
        icp_fail = None
        if q.get("disqualified"):
            icp_fail = "disqualified"
        elif (q.get("fit") or 0) < 20:
            icp_fail = "fit<20"
        elif seg in ("enterprise", "automotive-wow"):
            icp_fail = f"not-auctus-smb-icp({seg})"
        elif has(COMPETITOR, notes):
            icp_fail = "competitor-sells-ai"
        r["checks"]["icp"] = "fail" if icp_fail else "pass"
        # compliance
        comp_fail = None
        if DNC.search(text):
            comp_fail = "dnc-language"
        r["checks"]["compliance"] = "fail" if comp_fail else "pass"

        # email (deals.json slot, then sidecar verified)
        ev, eaddr = email_verdict(ch.get("email", ""), d, sch)
        sev = sch.get("email") or {}
        prov = None
        if sev.get("confidence") == "verified" and sev.get("value"):
            ev2, eaddr2 = email_verdict(sev["value"], d, sch)
            if ev2 == "shape-ok":
                ev, eaddr, prov = "shape-ok", eaddr2, "sidecar-verified:" + (sev.get("sources") or ["?"])[0]
        if ev == "shape-ok" and not prov:
            neg = has(NEG_PROV, notes)
            pos = has(POS_PROV, notes)
            if neg:
                ev = "provenance-negative"
            elif pos:
                prov = "notes:" + pos
            else:
                ev = "provenance-unstated"
        if eaddr and eaddr.lower() in supp:
            ev = "suppressed"
        r["email"] = {"addr": eaddr, "verdict": ev, "prov": prov}
        if eaddr:
            email_domains.add(eaddr.split("@", 1)[1].lower())

        # social
        lv = li_verdict(ch.get("linkedin", ""), d)
        sli = sch.get("linkedin") or {}
        if lv != "OK" and sli.get("confidence") == "verified" and sli.get("value"):
            lv2 = li_verdict(sli["value"], d)
            if lv2 == "OK":
                lv = "OK(sidecar)"
        iv = handle_verdict(ch.get("instagram", ""), d)
        tv = handle_verdict(ch.get("twitter", ""), d)
        r["social"] = {"linkedin": lv, "instagram": iv, "twitter": tv}
        social_ok = lv.startswith("OK") or iv == "OK" or tv == "OK"

        # referral
        rv = referral_verdict(ch.get("referral", ""))
        sref = sch.get("referral") or {}
        if rv != "OK" and sref.get("confidence") == "verified" and sref.get("value"):
            rv = "OK(sidecar)"
        r["referral"] = rv
        ref_ok = rv.startswith("OK")

        # phone (lambo's warm call; market gate 10-16)
        digits = re.sub(r"\D", "", phone)[-10:]
        pv = "absent"
        if digits:
            if len(digits) != 10:
                pv = "malformed"
            elif digits[:3] in phones.TOLL_FREE:
                pv = "toll-free"
            elif digits[:3] in phones.allowed_codes(st):
                pv = "local-ok"
            else:
                pv = "not-local-to-state"
        r["phone"] = pv
        r["checks"]["phone"] = "pass" if pv == "local-ok" else "fail"
        consent = bool(ch.get("sms_consent") is True)
        r["consent"] = consent

        r["_social_ok"] = social_ok
        r["_ref_ok"] = ref_ok
        r["_icp_fail"] = icp_fail
        r["_comp_fail"] = comp_fail

        # prior downstream touches
        slug = d["id"].lower()
        r["prior"] = {c: (slug in art[c]) for c in ("cruise", "apex")}
        r["prior"]["drafted_log"] = drafted_cos.get((d.get("title") or "").strip().lower(), 0)
        rows.append(r)

    # MX for every candidate email domain (cheap, parallel)
    with cf.ThreadPoolExecutor(16) as ex:
        mxres = dict(zip(sorted(email_domains), ex.map(mx, sorted(email_domains))))

    # publication check: shape-ok addresses whose provenance is unstated, ICP-pass, Tri-State
    pub = {}
    if PUBCACHE.exists():
        pub = json.load(PUBCACHE.open(encoding="utf-8"))
    if do_pub:
        todo = [r for r in rows if r["email"]["verdict"] == "provenance-unstated"
                and not r["_icp_fail"] and r["tier"] == "primary" and r["email"]["addr"] not in pub]
        urls_by = {}
        for d in window:
            urls_by[d["id"]] = re.findall(r"https?://[^\s)\]·,;]+", fix(d.get("notes") or ""))
        print(f"pubcheck: {len(todo)} addresses")
        with cf.ThreadPoolExecutor(12) as ex:
            futs = {ex.submit(pubcheck, r["email"]["addr"], urls_by.get(r["id"], [])): r for r in todo}
            for i, f in enumerate(cf.as_completed(futs)):
                pub[futs[f]["email"]["addr"]] = f.result()
                if i % 10 == 9:
                    write_atomic(PUBCACHE, json.dumps(pub, indent=1))
                    print(f"  pubcheck {i + 1}/{len(todo)}", flush=True)
        write_atomic(PUBCACHE, json.dumps(pub, indent=1))

    for r in rows:
        e = r["email"]
        if e["verdict"] == "provenance-unstated" and pub.get(e["addr"]):
            e["verdict"], e["prov"] = "shape-ok", "published-on-firm-site:" + pub[e["addr"]]
        if e["verdict"] == "shape-ok":
            dom = e["addr"].split("@", 1)[1].lower()
            status, ans = mxres.get(dom, ("lookup-failed", []))
            e["mx"] = status
            if status != "ok":
                e["verdict"] = f"mx-{status}"
        r["checks"]["email"] = "pass" if e["verdict"] == "shape-ok" else "fail"
        r["checks"]["social"] = "pass" if r["_social_ok"] else "fail"

        chans = []
        blocked = None
        if r["_icp_fail"]:
            blocked = "icp:" + r["_icp_fail"]
        elif r["_comp_fail"]:
            blocked = "compliance:" + r["_comp_fail"]
        else:
            if r["checks"]["email"] == "pass":
                chans.append("cruise")
            if r["_social_ok"]:
                chans.append("apex")
            if r["_ref_ok"]:
                chans.append("paddock")
            if not chans:
                blocked = "no-cold-channel"
        followup = bool(chans) and r["checks"]["phone"] == "pass" and r["consent"]
        r["channels"], r["followup"], r["blocked_reason"] = chans, followup, blocked
        r["verified"] = bool(chans)

    # ---------------------------------------------------------- snapshot
    routed = {c: {"count": 0, "leads": []} for c in ("cruise", "apex", "paddock", "spark")}
    order = sorted(rows, key=lambda r: ({"primary": 0, "secondary": 1, "unknown": 2}[r["tier"]],
                                        r["segment"] == "real-estate", -(r["score"] or 0)))
    for r in order:
        for c in r["channels"]:
            routed[c]["count"] += 1
            routed[c]["leads"].append(r["id"])
        if r["followup"]:
            routed["spark"]["count"] += 1
            routed["spark"]["leads"].append(r["id"])
    verified_n = sum(r["verified"] for r in rows)
    blocked_reasons = Counter((r["blocked_reason"] or "").split(":")[0] for r in rows if not r["verified"])
    per_lead = [{"lead_id": r["id"], "checks": {k: r["checks"][k] for k in ("icp", "email", "phone", "social", "compliance")},
                 "referral": r["_ref_ok"], "verified": r["verified"], "channels": r["channels"],
                 "followup": r["followup"], "blocked_reason": r["blocked_reason"],
                 "tier": r["tier"], "state": r["state"], "segment": r["segment"]} for r in rows]
    snap = {
        "updated": datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z"),
        "window": {"stages": wk[:2], "leads_in_window": len(window)},
        "verified": verified_n,
        "blocked": len(rows) - verified_n,
        "handed_to_lambo": handed,
        "routed": routed,
        "per_lead": per_lead,
        "_engine": {
            "mode": "dyno-verified-2026-10-17",
            "blocked_reasons": dict(blocked_reasons),
            "note": ("dyno C-Suite pass. Email = shape + not role/template/status + positive provenance "
                     "(sidecar verified, bmw first-party note, or exact address published on the firm's own "
                     "site) + live MX. Social = personal /in/ URL whose slug matches the named DM. "
                     "Referral = a named human mutual. Phone captured for lambo only. spark needs logged "
                     "consent: none on file. Catch-all status NOT probed (no SMTP verifier wired); "
                     "published addresses make it moot, guessed ones never route. Leads lists ordered "
                     "Tri-State first, non-RE before RE, then bmw score. Nothing was sent."),
        },
    }
    write_atomic(OUT, json.dumps(snap, indent=2) + "\n")
    for r in rows:
        for k in [k for k in r if k.startswith("_")]:
            r.pop(k)
    write_atomic(DETAIL, json.dumps({"updated": snap["updated"], "mx": {k: v[0] for k, v in mxres.items()},
                                     "rows": rows}, indent=1) + "\n")
    print(json.dumps({k: snap[k] for k in ("window", "verified", "blocked", "handed_to_lambo")}))
    print({c: v["count"] for c, v in routed.items()}, dict(blocked_reasons))


if __name__ == "__main__":
    main("--pubcheck" in sys.argv)
