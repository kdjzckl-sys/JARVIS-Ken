#!/usr/bin/env python3
"""TORQUE market-learning layer -- Class C, deterministic, no model, no key.

Question: how do AI consulting / automation firms make buyers come to THEM
(attract -> capture -> qualify -> convert), and which of those moves should
Auctus copy next?

This is the EXTERNAL half of the inbound layer. ../inbound.py measures what
Auctus's own assets pull in; this file measures what the market does. The
learn report joins the two: a tactic the market leans on that Auctus has no
asset for is a gap; a tactic Auctus runs that pulls nothing is a cut candidate.

Store
  patterns.jsonl     one tactic observation per line (validated on ingest)
  staging/*.jsonl    raw agent output; `ingest` validates and moves rows in
  queue.md           next firms to study (consume-one-per-run, like spotter)
  reports/           learn output

Subcommands
  ingest PATH...     validate rows, dedupe, append to patterns.jsonl; rejects print with reason
  learn  [--out P]   rank tactics, join to Auctus assets, write report
  check              exit 1 if the corpus is stale (no new rows in 21d) or empty

Rules baked in:
  - A row without evidence_url is rejected. Unsourced is not data.
  - A metric without metric_source is stripped, not kept.
  - Builder-audience firms (they sell to would-be agency owners, not to
    operators) count at 0.25 weight: their funnel is aimed at the wrong buyer.
  - evidence weight: observed 1.0, claimed 0.6, inferred 0.3.
  - A tactic seen at fewer than MIN_FIRMS distinct firms is "thin", never "proven".
"""
from __future__ import annotations
import argparse, collections, datetime as dt, hashlib, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PATTERNS = HERE / "patterns.jsonl"
REPORTS = HERE / "reports"
ASSETS = HERE.parent / "assets.jsonl"
INBOUND = HERE.parent / "inbound.jsonl"
MIN_FIRMS = 3
STALE_DAYS = 21

STAGES = ["attract", "capture", "qualify", "convert", "nurture"]
CHANNELS = {"linkedin", "instagram", "youtube", "x", "newsletter", "site",
            "podcast", "community", "email", "other"}
AUDIENCE_W = {"buyers": 1.0, "research": 1.0, "builders": 0.25}
EVIDENCE_W = {"observed": 1.0, "claimed": 0.6, "inferred": 0.3}
TACTICS = {
    "founder-personal-posting", "build-receipt", "case-study-number", "carousel-teardown",
    "video-short", "long-form-video", "comment-keyword-magnet", "dm-keyword-automation",
    "lead-magnet-download", "newsletter-capture", "free-audit-offer", "paid-diagnostic",
    "webinar-live-build", "community-skool", "application-form", "ai-chat-qualifier",
    "ai-voice-qualifier", "booking-routing", "vsl-page", "published-pricing",
    "productized-offer", "referral-partner", "comment-first-engagement", "podcast-guesting",
    "warm-engage-then-dm", "speed-to-lead",
}
# Tactics Auctus may not run as-is under the OS hard rules. The report flags
# them as decisions for Kenneth instead of recommending them.
RULE_BOUND = {
    "dm-keyword-automation": "auto-sends a DM -- 'nothing auto-sends' rule; IG-only via Meta API would need Kenneth's ratification; never on LinkedIn",
    "ai-chat-qualifier": "a site bot that replies live is an auto-send; allowed only if it collects + routes to lambo without promising anything",
    "ai-voice-qualifier": "an AI voice agent speaking for Auctus is an auto-send; decision for Kenneth",
}
# What Auctus already runs, mapped from inbound asset channel/kind to tactics.
# Kept explicit so a new asset kind has to be mapped on purpose.
ASSET_TACTIC = {
    ("linkedin-personal", "post"): "founder-personal-posting",
    ("instagram", "post"): "founder-personal-posting",
    ("instagram", "reel"): "video-short",
    ("newsletter", "web-issue"): "newsletter-capture",
    ("site", "diagnostic"): "paid-diagnostic",
    ("site", "calculator"): "other:roi-calculator",
    ("site", "free-call"): "free-audit-offer",
}


def today() -> str:
    return dt.date.today().isoformat()


def read_jsonl(p: Path) -> list[dict]:
    if not p.exists():
        return []
    out = []
    for line in p.read_text(encoding="utf-8-sig").splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            out.append(json.loads(line))
        except json.JSONDecodeError:
            pass
    return out


def norm_firm(s: str) -> str:
    return " ".join((s or "").lower().replace(",", " ").split())


def row_key(r: dict) -> str:
    raw = "|".join([norm_firm(r.get("firm", "")), r.get("tactic", ""), r.get("channel", ""),
                    (r.get("evidence_url") or "").rstrip("/").lower()])
    return hashlib.sha1(raw.encode()).hexdigest()[:16]


def validate(r: dict) -> tuple[dict | None, str]:
    r = {k: (v.strip() if isinstance(v, str) else v) for k, v in r.items()}
    for f in ("firm", "channel", "stage", "tactic", "detail", "evidence_url", "evidence", "audience"):
        if not r.get(f):
            return None, f"missing {f}"
    if not str(r["evidence_url"]).startswith("http"):
        return None, "evidence_url not a URL"
    if r["stage"] not in STAGES:
        return None, f"bad stage {r['stage']}"
    if r["channel"] not in CHANNELS:
        return None, f"bad channel {r['channel']}"
    if r["evidence"] not in EVIDENCE_W:
        return None, f"bad evidence {r['evidence']}"
    if r["audience"] not in AUDIENCE_W:
        return None, f"bad audience {r['audience']}"
    t = r["tactic"]
    if t not in TACTICS and not (t.startswith("other:") and len(t) > 6):
        return None, f"unknown tactic {t}"
    if r.get("metric") and not r.get("metric_source"):
        r["metric"] = None  # a number nobody can trace is stripped, not kept
    r.setdefault("seen", today())
    r["key"] = row_key(r)
    return r, ""


def cmd_ingest(a) -> int:
    have = {r.get("key") for r in read_jsonl(PATTERNS)}
    added, rejected = 0, []
    with PATTERNS.open("a", encoding="utf-8") as fh:
        for p in a.paths:
            for i, raw in enumerate(read_jsonl(Path(p)), 1):
                r, why = validate(raw)
                if not r:
                    rejected.append(f"{Path(p).name}:{i} {why} ({raw.get('firm', '?')})")
                    continue
                if r["key"] in have:
                    continue
                r["ingested"] = today()
                fh.write(json.dumps(r, sort_keys=True, ensure_ascii=False) + "\n")
                have.add(r["key"])
                added += 1
    print(f"ingested {added} rows; rejected {len(rejected)}")
    for x in rejected:
        print("  REJECT", x)
    return 0


def score_rows(rows: list[dict]):
    """tactic -> {weight, firms:set, buyer_firms:set, stages:Counter, channels:Counter, metrics:list}"""
    agg = collections.defaultdict(lambda: {"w": 0.0, "firms": set(), "buyer": set(),
                                           "research": set(), "stages": collections.Counter(),
                                           "channels": collections.Counter(), "metrics": []})
    # one firm counts once per tactic: take its best-evidence row
    best = {}
    for r in rows:
        k = (norm_firm(r["firm"]), r["tactic"])
        w = AUDIENCE_W[r["audience"]] * EVIDENCE_W[r["evidence"]]
        if k not in best or w > best[k][0]:
            best[k] = (w, r)
    for (firm, tactic), (w, r) in best.items():
        g = agg[tactic]
        g["w"] += w
        g["firms"].add(firm)
        if r["audience"] == "buyers":
            g["buyer"].add(firm)
        elif r["audience"] == "research":
            g["research"].add(firm)
    for r in rows:
        g = agg[r["tactic"]]
        g["stages"][r["stage"]] += 1
        g["channels"][r["channel"]] += 1
        if r.get("metric"):
            g["metrics"].append(f"{r['metric']} ({r['firm']}; {r['metric_source']})")
    return agg


def auctus_running() -> dict[str, int]:
    run = collections.Counter()
    for a in read_jsonl(ASSETS):
        t = ASSET_TACTIC.get((a.get("channel"), a.get("kind")))
        if t:
            run[t] += 1
    return run


def cmd_learn(a) -> int:
    rows = read_jsonl(PATTERNS)
    REPORTS.mkdir(exist_ok=True)
    out = Path(a.out) if a.out else REPORTS / f"{today()}.md"
    firms = {norm_firm(r["firm"]): r["audience"] for r in rows}
    n_buy = sum(1 for v in firms.values() if v == "buyers")
    n_bld = sum(1 for v in firms.values() if v == "builders")
    n_res = sum(1 for v in firms.values() if v == "research")
    agg = score_rows(rows)
    running = auctus_running()
    inbound_n = len(read_jsonl(INBOUND))
    ranked = sorted(agg.items(), key=lambda kv: (-kv[1]["w"], kv[0]))

    L = [f"# Market-learning report {today()}", "",
         f"Corpus: {len(rows)} rows, {len(firms)} sources "
         f"({n_buy} buyer-audience firms, {n_bld} builder-audience, {n_res} research). "
         f"Auctus inbound conversations logged: {inbound_n}.", "",
         "Weight = sum over distinct firms of audience x evidence (builders 0.25; observed 1 / claimed 0.6 / inferred 0.3). "
         f"Prevalence = buyer-audience firms doing it; fewer than {MIN_FIRMS} = thin. Research sources say whether it WORKS, not how common it is.", "",
         "## Tactic ranking", "",
         "| # | tactic | weight | buyer firms | all firms | research sources | main stage | main channel | Auctus runs | status |",
         "|---|---|---|---|---|---|---|---|---|---|"]
    for i, (t, g) in enumerate(ranked, 1):
        status = "proven" if len(g["buyer"]) >= MIN_FIRMS else "thin"
        if t in RULE_BOUND:
            status += " / RULE-BOUND"
        st = g["stages"].most_common(1)[0][0] if g["stages"] else "-"
        ch = g["channels"].most_common(1)[0][0] if g["channels"] else "-"
        L.append(f"| {i} | {t} | {g['w']:.2f} | {len(g['buyer'])} | {len(g['firms'])} | {len(g['research'])} | {st} | {ch} | {running.get(t, 0)} | {status} |")

    L += ["", "## Gaps: proven in market, Auctus runs nothing", ""]
    gaps = [(t, g) for t, g in ranked if len(g["buyer"]) >= MIN_FIRMS and running.get(t, 0) == 0]
    if not gaps:
        L.append("None at the proven bar yet.")
    for t, g in gaps:
        note = f" -- **decision for Kenneth:** {RULE_BOUND[t]}" if t in RULE_BOUND else ""
        L.append(f"- **{t}** ({len(g['buyer'])} buyer firms, weight {g['w']:.2f}){note}")

    L += ["", "## Funnel coverage by stage (buyer-side weight)", ""]
    for s in STAGES:
        ts = sorted(((t, g) for t, g in agg.items() if g["stages"].get(s)), key=lambda kv: -kv[1]["w"])[:4]
        L.append(f"- **{s}:** " + (", ".join(f"{t} ({g['w']:.1f})" for t, g in ts) or "no rows"))

    L += ["", "## Sourced numbers (verify before quoting; each carries its source)", ""]
    any_m = False
    for t, g in ranked:
        for m in g["metrics"][:3]:
            L.append(f"- {t}: {m}")
            any_m = True
    if not any_m:
        L.append("None.")

    L += ["", "## Running Auctus tactics with zero inbound", ""]
    if inbound_n == 0 and running:
        L.append("Every running tactic has pulled 0 logged inbound so far: "
                 + ", ".join(f"{t} x{n}" for t, n in running.items())
                 + ". Too early to cut: capture (UTM + booking question) has to be live first.")
    elif not running:
        L.append("No mapped Auctus assets.")
    else:
        L.append("See ../reports for per-asset attribution.")
    out.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(out)
    return 0


def cmd_check(a) -> int:
    rows = read_jsonl(PATTERNS)
    if not rows:
        print("market corpus EMPTY"); return 1
    last = max(r.get("ingested", r.get("seen", "1970-01-01")) for r in rows)
    age = (dt.date.today() - dt.date.fromisoformat(last)).days
    print(f"{len(rows)} rows; last ingest {last} ({age}d)")
    return 1 if age > STALE_DAYS else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("ingest"); p.add_argument("paths", nargs="+"); p.set_defaults(f=cmd_ingest)
    p = sp.add_parser("learn"); p.add_argument("--out"); p.set_defaults(f=cmd_learn)
    p = sp.add_parser("check"); p.set_defaults(f=cmd_check)
    a = ap.parse_args()
    return a.f(a)


if __name__ == "__main__":
    sys.exit(main())
