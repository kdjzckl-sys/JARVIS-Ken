"""Interview lab -- the S&T interview-question learning layer.

Class C: deterministic, offline, no model calls, no keys. Reads the harvested corpus
(corpus/raw/*.jsonl, one record per question per public source), clusters questions that
ask the same thing, and ranks each cluster by how much independent public evidence says
it gets asked.

    py learn.py              # rebuild bank.json + evidence.md from the corpus
    py learn.py --top 30     # also print the top 30

The honest frame: frequency in public sources is NOT the probability an interviewer asks it.
Forum reports are self-selected and guides copy each other. What it does measure: which
questions keep showing up across independent places, and which of those the workbook's
Question Bank does not cover yet.
"""
import argparse
import collections
import glob
import json
import os
import re
import sys
from urllib.parse import urlparse

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "corpus", "raw")
OUT_BANK = os.path.join(HERE, "bank.json")
OUT_EVIDENCE = os.path.join(HERE, "evidence.md")
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))

# Kenneth's desk picks, 2026-10-01. The others stay in the bank, ranked lower; he is open to them.
PICKS = ("cash-equities", "equity-derivatives", "delta-one", "rates", "commodities")
UNIVERSAL = ("fit", "general-markets", "math", "brainteaser")
DESKS = PICKS + UNIVERSAL + ("fx", "credit")
CATEGORIES = ("fit", "markets", "technical", "brainteaser", "math", "desk-scenario", "trade-pitch")

# A first-hand report that it was asked counts more than a guide that says it might be.
TYPE_WEIGHT = {"forum_report": 1.0, "review_site": 1.0, "bank_official": 1.0, "news": 0.7,
               "university": 0.8, "guide": 0.6, "book": 0.6, "blog": 0.5, "video": 0.5}
ASKED_TYPES = ("forum_report", "review_site")
DOMAIN_CAP = 1.5          # one site repeating itself can't outvote three independent sites
SNIPPET_FACTOR = 0.8      # seen only in a search snippet, never fetched
# Templated / content-farm question pages (2026-10-01 harvest: two harvesters independently flagged cleverprep's
# firm pages as one generated template). They still count, at half weight.
LOW_TRUST = {"cleverprep", "intervyo", "resumecat", "theinterviewguys", "rolecatcher"}
LOW_TRUST_FACTOR = 0.5

STOP = set("""a an the of to in on for and or is are was be do does did you your i me my we our it its
this that what whats how why when where which who would could should can will if at by with as from
about tell walk through give us explain describe let say talk vs versus between any some one two
there their them they he she his her has have had into out up down so than then just really""".split())

# Concept tags: questions sharing a concept merge at a lower overlap bar.
CONCEPTS = [
    ("why-st", r"why (sales (and|&) trading|s&t|trading|sales)"),
    ("why-firm", r"why (j\.?p\.? ?morgan|jpm|goldman|morgan stanley|citi|bank of america|this (bank|firm))|why us\b"),
    ("sales-vs-trading", r"sales (or|vs\.?|versus) trading|trading (or|vs\.?|versus) sales"),
    ("resume", r"walk me through (your )?(resume|background)|tell me about yourself"),
    ("pitch-stock", r"pitch (me )?(a )?stock|stock you (like|would buy|own)|favou?rite stock|a stock (to buy|you)"),
    ("pitch-trade", r"pitch (me )?(a )?trade|trade idea"),
    ("market-levels", r"where (is|are) the (s&p|dow|10|ten|vix|oil|yield)|level of the"),
    ("fed", r"\bfed\b|fomc|federal reserve|rate (hike|cut)"),
    ("curve", r"yield curve|steepen|flatten|2s10s|invert|2-year.*10-year|curve (trade|shape)"),
    ("duration", r"duration|dv01|pv01"),
    ("convexity", r"convexity"),
    ("bond-price-yield", r"bond prices? (and|&) yields?|yields? rise.*price|price.*yield"),
    ("swap", r"\bswaps?\b"),
    ("repo", r"\brepo\b"),
    ("breakeven", r"breakeven|tips\b|real yield"),
    ("contango", r"contango|backwardation"),
    ("storage", r"storage|convenience yield|cost of carry"),
    ("oil", r"\boil\b|opec|crude|brent|wti"),
    ("gold", r"\bgold\b"),
    ("greeks", r"\bdelta\b|gamma|vega|theta|greeks"),
    ("put-call", r"put[- ]call parity"),
    ("skew", r"skew|smile|(otm|out[- ]of[- ]the[- ]money|25[- ]delta) puts?.*(higher|more|implied)"),
    ("vol", r"implied vol|realized vol|volatility|\bvix\b|straddle|strangle"),
    ("hedge-option", r"hedge (a|the|an)? ?(short |sold )?(call|put|option)"),
    ("etf-create", r"creation|redemption|\betf\b"),
    ("futures-basis", r"\bbasis\b|futures (price|vs)|fair value of (a |the )?future"),
    ("block-trade", r"block|risk (trade|bid|price)|principal"),
    ("index-rebal", r"rebalanc|index (add|inclusion|deletion)"),
    ("dividends", r"dividend"),
    ("market-maker", r"market maker|make (me )?a market|bid[- ]ask|bid and offer"),
    ("fx-drivers", r"exchange rate|currenc|\bfx\b|dollar"),
    ("carry", r"carry trade"),
    ("credit-spread", r"credit spread|\bcds\b|high yield|investment grade"),
    ("risk-taking", r"time you took a risk|biggest risk"),
    ("failure", r"time you failed|failure|mistake"),
    ("teamwork", r"team|conflict|disagree"),
    ("news", r"(read|news|headline).*(this week|today|recently|lately)|current event"),
    ("losing-position", r"(losing|down money|loss).*(position|trade)|position (is )?(going )?against"),
    ("expected-value", r"expected (value|number)|\bdie\b|\bdice\b|coin"),
    ("mental-math", r"\d+\s*[x\*]\s*\d+|square root|percent of|% of"),
    ("estimation", r"how many|estimate"),
]
CONCEPT_RX = [(k, re.compile(p, re.I)) for k, p in CONCEPTS]


_SUFFIX = set("com co uk ca au in sg de fr org net edu ie hk nz za jp ch nl be es it io ac gov us".split())


def domain(url):
    try:
        net = urlparse(url).netloc.lower()
    except ValueError:
        return ""
    # Collapse to the brand so mirrors count once: glassdoor.co.uk / glassdoor.sg / glassdoor.com -> glassdoor,
    # legacy.vault.com -> vault, www.cmu.edu -> cmu.
    parts = [p for p in net.split(":")[0].split(".") if p]
    while len(parts) > 1 and parts[-1] in _SUFFIX:
        parts.pop()
    return parts[-1] if parts else net


def tokens(q):
    q = q.lower().replace("s&t", "sales trading").replace("&", " and ")
    out = set()
    for w in re.findall(r"[a-z0-9%]+", q):
        if w in STOP or len(w) < 2:
            continue
        for suf in ("ing", "ies", "es", "ed", "s"):
            if len(w) > 4 and w.endswith(suf):
                w = w[: -len(suf)]
                break
        out.add(w)
    return out


def concepts(q):
    return {k for k, rx in CONCEPT_RX if rx.search(q)}


def jaccard(a, b):
    return len(a & b) / len(a | b) if a and b else 0.0


def load():
    recs, rejects = [], collections.Counter()
    for path in sorted(glob.glob(os.path.join(RAW, "*.jsonl"))):
        src = os.path.splitext(os.path.basename(path))[0]
        with open(path, encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if not line:
                    continue
                try:
                    r = json.loads(line)
                except json.JSONDecodeError:
                    rejects["bad json"] += 1
                    continue
                q, url = (r.get("q") or "").strip(), (r.get("source_url") or "").strip()
                if len(q) < 8:
                    rejects["no question"] += 1
                    continue
                if not url.startswith("http") or not domain(url):
                    rejects["no source url"] += 1
                    continue
                r["q"], r["source_url"], r["harvester"] = q, url, src
                r["desk"] = r.get("desk") if r.get("desk") in DESKS else "general-markets"
                r["category"] = r.get("category") if r.get("category") in CATEGORIES else "markets"
                r["source_type"] = r.get("source_type") if r.get("source_type") in TYPE_WEIGHT else "blog"
                r["_tok"], r["_con"] = tokens(q), concepts(q)
                recs.append(r)
    # the same question at the same URL (two harvesters overlapping) counts once
    seen, uniq = set(), []
    for r in recs:
        key = (r["source_url"].rstrip("/").lower(), " ".join(sorted(r["_tok"])))
        if key in seen:
            rejects["duplicate (same url, same question)"] += 1
            continue
        seen.add(key)
        uniq.append(r)
    return uniq, rejects


def same(a_tok, a_con, c):
    j = jaccard(a_tok, c["_tok"])
    if j >= 0.5:
        return True
    if a_con and a_con == c["_con"] and j >= 0.12:
        return True          # same concept fingerprint, different wording
    return bool(a_con & c["_con"]) and j >= 0.3


def cluster(recs):
    clusters = []
    # longest-evidence-first is irrelevant here; order by question length so short canonical forms seed clusters
    for r in sorted(recs, key=lambda r: len(r["_tok"])):
        for c in clusters:
            if same(r["_tok"], r["_con"], c):
                c["recs"].append(r)
                c["_tok"] |= r["_tok"] if len(c["recs"]) < 3 else set()
                c["_con"] |= r["_con"]
                break
        else:
            clusters.append({"recs": [r], "_tok": set(r["_tok"]), "_con": set(r["_con"])})
    return clusters


def score_cluster(c):
    per_domain = collections.defaultdict(float)
    urls = {}
    for r in c["recs"]:
        u = r["source_url"].rstrip("/").lower()
        if u in urls:
            continue
        w = TYPE_WEIGHT[r["source_type"]] * (SNIPPET_FACTOR if r.get("via") == "snippet" else 1.0)
        w *= LOW_TRUST_FACTOR if domain(u) in LOW_TRUST else 1.0
        y = r.get("year")
        w *= 1.0 if (isinstance(y, int) and y >= 2021) else (0.8 if isinstance(y, int) else 0.9)
        urls[u] = r
        per_domain[domain(u)] += w
    evidence = sum(min(v, DOMAIN_CAP) for v in per_domain.values())
    desk = collections.Counter(r["desk"] for r in c["recs"]).most_common(1)[0][0]
    fit = 1.0 if desk in PICKS or desk in UNIVERSAL else 0.6
    return evidence, evidence * fit, desk, urls, per_domain


def canonical(recs):
    vb = [r for r in recs if r.get("verbatim")] or recs
    counts = collections.Counter(r["q"] for r in vb)
    # most-repeated wording; ties go to a full, readable question (~60 chars), not a fragment like "What about gamma?"
    return sorted(counts, key=lambda q: (-counts[q], not q.rstrip().endswith("?"), abs(len(q) - 60)))[0]


def existing_bank():
    """The workbook's hand-written Question Bank, so the lab can say what it adds."""
    sys.path.insert(0, os.path.join(REPO, "os", "career", "st-workbook"))
    try:
        import content  # noqa: E402
    except Exception:
        return []
    rows = getattr(content, "QUESTIONS", None) or getattr(content, "QBANK", None) or []
    out = []
    for i, row in enumerate(rows, 1):
        q = row[2] if isinstance(row, (list, tuple)) and len(row) > 2 else (row.get("q") if isinstance(row, dict) else str(row))
        out.append((i, q, tokens(q), concepts(q)))
    return out


def build(top=0):
    recs, rejects = load()
    if not recs:
        print("corpus is empty: %s has no records yet. Nothing learned." % RAW)
        return 1
    clusters = cluster(recs)
    bank_rows = existing_bank()
    rows = []
    for c in clusters:
        ev, sc, desk, urls, per_domain = score_cluster(c)
        recs_c = c["recs"]
        cat = collections.Counter(r["category"] for r in recs_c).most_common(1)[0][0]
        firms = sorted({r["firm"] for r in recs_c if r.get("firm")})
        asked = sum(1 for r in urls.values() if r["source_type"] in ASKED_TYPES)
        # covered if the workbook question matches the cluster OR any single wording inside it
        in_bank = [i for i, q, t, k in bank_rows
                   if same(t, k, c) or any(same(t, k, r) for r in recs_c)]
        ctx = [r["context"] for r in recs_c if r.get("context")][:3]
        rows.append({
            "q": canonical(recs_c), "desk": desk, "category": cat,
            "score": round(sc, 2), "evidence": round(ev, 2),
            "sources": len(urls), "domains": len(per_domain), "reported_asked": asked,
            "firms": firms, "variants": len(recs_c), "in_workbook_bank": in_bank[:3],
            "concepts": sorted(c["_con"]), "context": ctx,
            "urls": sorted(urls)[:6],
        })
    rows.sort(key=lambda r: (-r["score"], -r["domains"], r["q"]))
    for i, r in enumerate(rows, 1):
        r["rank"] = i
    meta = {
        "records": len(recs), "clusters": len(rows),
        "domains": len({domain(r["source_url"]) for r in recs}),
        "by_harvester": collections.Counter(r["harvester"] for r in recs),
        "by_desk": collections.Counter(r["desk"] for r in recs),
        "by_type": collections.Counter(r["source_type"] for r in recs),
        "rejects": rejects, "picks": PICKS,
    }
    json.dump({"meta": meta, "questions": rows}, open(OUT_BANK, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    write_evidence(meta, rows, bank_rows)
    print("records %d -> %d clusters from %d domains. rejects: %s" % (
        meta["records"], meta["clusters"], meta["domains"], dict(rejects) or "none"))
    print("wrote %s and %s" % (os.path.relpath(OUT_BANK, REPO), os.path.relpath(OUT_EVIDENCE, REPO)))
    for r in rows[:top]:
        print("%3d  %5.2f  %2d src/%2d dom  %-18s %s" % (r["rank"], r["score"], r["sources"], r["domains"], r["desk"], r["q"][:90]))
    return 0


def write_evidence(meta, rows, bank_rows):
    L = ["# Interview lab: what the public record says gets asked", "",
         "Generated by `py os/career/interview-lab/learn.py`. Class C, no model. **Do not hand-edit**; rerun.", "",
         "**Read this first.** Frequency across public sources is not the probability an interviewer asks a question. "
         "Forum reports are self-selected (people post the hard or odd questions) and guides copy each other "
         "(the per-site cap blunts that, but doesn't remove it). A high rank means the question keeps showing up "
         "in independent places. A low rank does not mean it's safe to skip.", "",
         "## Corpus", "",
         "| | |", "|---|---|",
         "| Records | %d |" % meta["records"], "| Question clusters | %d |" % meta["clusters"],
         "| Distinct domains | %d |" % meta["domains"],
         "| By harvester | %s |" % ", ".join("%s %d" % kv for kv in meta["by_harvester"].most_common()),
         "| By source type | %s |" % ", ".join("%s %d" % kv for kv in meta["by_type"].most_common()),
         "| Rejected | %s |" % (", ".join("%s %d" % kv for kv in meta["rejects"].items()) or "none"), ""]

    def table(rs):
        out = ["| # | Question | Desk | Sources / sites | Reported asked | In workbook bank |", "|---|---|---|---|---|---|"]
        for r in rs:
            out.append("| %d | %s | %s | %d / %d | %d | %s |" % (
                r["rank"], r["q"].replace("|", "/"), r["desk"], r["sources"], r["domains"], r["reported_asked"],
                ", ".join("#%d" % i for i in r["in_workbook_bank"]) or "**missing**"))
        return out

    L += ["## Top 40 overall", ""] + table(rows[:40]) + [""]
    for d in PICKS + UNIVERSAL + ("fx", "credit"):
        rs = [r for r in rows if r["desk"] == d][:15]
        if rs:
            L += ["## %s (top %d of %d)" % (d, len(rs), sum(1 for r in rows if r["desk"] == d)), ""] + table(rs) + [""]
    gaps = [r for r in rows if not r["in_workbook_bank"] and r["domains"] >= 2][:30]
    L += ["## Gaps: seen on 2+ independent sites, not in the workbook's Question Bank", ""] + table(gaps) + [""]
    covered = {i for r in rows for i in r["in_workbook_bank"]}
    orphans = [(i, q) for i, q, t, k in bank_rows if i not in covered]
    L += ["## Workbook questions the public record never matched (%d of %d)" % (len(orphans), len(bank_rows)), "",
          "Not wrong, just unconfirmed. They may be phrased differently out there, or they may be OUTCRY's own additions.", ""]
    L += ["- #%d %s" % (i, q) for i, q in orphans] + [""]
    open(OUT_EVIDENCE, "w", encoding="utf-8").write("\n".join(L))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--top", type=int, default=0)
    sys.exit(build(ap.parse_args().top))
