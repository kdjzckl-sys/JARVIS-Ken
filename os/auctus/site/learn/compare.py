#!/usr/bin/env python3
"""Compare scored landing-page versions side by side. Class C, reads versions.jsonl only.

  py -3.14 os/auctus/site/learn/compare.py OLD NEW [NEW2 ...] [--out PATH]

Each arg is a version id ("18aa6d4-old") or a label ("old"). The verdict column for every
later version is against the FIRST one (and against the previous one when there are 3+).
Verdicts are structural only. They are not a conversion result: the outcome half
(learn.py) decides that, once real visits exist.
"""
from __future__ import annotations

import argparse, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
LEDGER = HERE / "versions.jsonl"
DEFAULT_OUT = HERE / "2026-10-16-old-vs-new.md"

# (label, getter, direction). direction: "low" = lower is better, "high", "true" = True is
# better, "info" = reported, not judged. "noisy" marks network-dependent numbers.
def _b(view, k):
    return lambda r: ((r.get("browser") or {}).get(view) or {}).get(k)


def _p(view, k):
    return lambda r: ((r.get("perf") or {}).get(view) or {}).get(k)


def _s(*path):
    def g(r):
        v = r["structural"]
        for k in path:
            v = (v or {}).get(k)
        return v
    return g


def _forbidden(r):
    f = r["structural"]["forbidden"]
    return (sum(f["website_visible"].values()) + f["gmail_html"] + f["price_2500_html"]
            + sum(f["implied_client_visible"].values()))


METRICS = [
    ("Headline words", _s("headline_words"), "low"),
    ("Total words", _s("total_words"), "info"),
    ("Reading grade (FK, per block)", _s("fk_grade"), "low"),
    ("Outcome share of offer words", _s("outcome_ratio"), "high"),
    ("Outcome words", _s("outcome_words"), "info"),
    ("Deliverable words", _s("deliverable_words"), "info"),
    ("Forbidden hits (website/gmail/$2,500/implied clients)", _forbidden, "low"),
    ("Slop score (bin/slop, 0-100)", _s("slop", "score"), "low"),
    ("CTAs", _s("ctas"), "info"),
    ("Distinct CTA destinations", _s("cta_destinations"), "low"),
    ("Sections", _s("sections"), "info"),
    ("Words above fold, desktop 1440x900", _b("desktop", "above_fold_words"), "info"),
    ("Words above fold, mobile 375x812", _b("mobile", "above_fold_words"), "info"),
    ("Body CTA above fold, desktop", _b("desktop", "body_cta_above_fold"), "true"),
    ("Body CTA above fold, mobile", _b("mobile", "body_cta_above_fold"), "true"),
    ("First body CTA, px from top, desktop", _b("desktop", "first_body_cta_px"), "low"),
    ("First body CTA, px from top, mobile", _b("mobile", "first_body_cta_px"), "low"),
    ("CTAs under 44px target", _b("mobile", "cta_under_44px"), "low"),
    ("Contrast fails (WCAG AA)", _b("desktop", "contrast_fails"), "low"),
    ("Lowest text contrast", _b("desktop", "min_contrast"), "high"),
    ("Horizontal overflow px, mobile", _b("mobile", "horizontal_overflow_px"), "low"),
    ("Page height px, mobile", _b("mobile", "page_height_px"), "info"),
    ("HTML bytes", _s("html_bytes"), "low"),
    ("First-party bytes", _p("desktop", "first_party"), "low"),
    ("Font bytes", _p("desktop", "fonts"), "low"),
    ("LCP ms, mobile (noisy)", _p("mobile", "lcp_ms"), "noisy-low"),
    ("CLS, mobile (noisy)", _p("mobile", "cls"), "noisy-low"),
]


def verdict(a, b, d):
    if d == "info" or a is None or b is None:
        return "" if d == "info" else "unmeasured"
    if a == b:
        return "same"
    if d == "true":
        return "better" if b and not a else "worse"
    lower = d.endswith("low")
    better = (b < a) if lower else (b > a)
    tag = "better" if better else "worse"
    return tag + (" (noisy)" if d.startswith("noisy") else "")


def fmt(v):
    if v is None:
        return "n/a"
    if isinstance(v, bool):
        return "yes" if v else "no"
    if isinstance(v, float):
        return f"{v:.3g}" if abs(v) < 10 else f"{v:,.0f}"
    if isinstance(v, int):
        return f"{v:,}"
    return str(v)


def load(ids):
    rows = [json.loads(l) for l in LEDGER.read_text(encoding="utf-8").splitlines() if l.strip()]
    out = []
    for i in ids:
        hit = [r for r in rows if r["version"] == i] or [r for r in rows if r["label"] == i]
        if not hit:
            sys.exit(f"no scored version '{i}' in {LEDGER.name}; run score.py first")
        out.append(hit[-1])
    return out


def table(rows):
    head = ["Metric"] + [r["version"] for r in rows]
    if len(rows) >= 2:
        head.append(f"vs {rows[0]['label']}")
    if len(rows) >= 3:
        head.append(f"vs {rows[-2]['label']}")
    lines = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    tally = {"better": 0, "worse": 0, "same": 0}
    for name, get, d in METRICS:
        vals = [get(r) for r in rows]
        cells = [name] + [fmt(v) for v in vals]
        if len(rows) >= 2:
            v0 = verdict(vals[0], vals[-1], d)
            cells.append(v0)
            for k in tally:
                tally[k] += v0.startswith(k)
        if len(rows) >= 3:
            cells.append(verdict(vals[-2], vals[-1], d))
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines), tally


def report(rows) -> str:
    t, tally = table(rows)
    last = rows[-1]
    hl = "\n".join(f"- **{r['version']}**: \"{r['structural']['headline']}\"" for r in rows)
    return f"""# Landing page: structural comparison

Generated by `os/auctus/site/learn/compare.py` from `versions.jsonl`. Class C, no model.

**Read this first: there is no conversion data for any version.** The old page had no
analytics tag, so visits were never recorded, and there have been no bookings to
attribute. Everything below is STRUCTURAL: how fast a visitor reaches the ask, how the
copy reads, contrast, weight. Which version books more calls is decided by `learn.py`
once visits are logged. The README has the decision rule.

Headlines:
{hl}

Tally, {last['label']} vs {rows[0]['label']} on judged metrics: {tally['better']} better,
{tally['worse']} worse, {tally['same']} same.

{t}

Notes:
- "Body CTA" excludes the nav bar (a nav element or any fixed/sticky ancestor).
- Reading grade is per block: headings and labels count as sentences, which pulls the
  number down on any landing page. Use it to compare versions, never quote it alone.
- Browser metrics are taken with reduced motion on, so reveal animations are settled.
- LCP and CLS depend on the network and box load, and Calendly (third-party) dominates
  third-party bytes. A "(noisy)" verdict is a hint, not a result.
"""


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("versions", nargs="+")
    ap.add_argument("--out", default=str(DEFAULT_OUT))
    a = ap.parse_args(argv)
    md = report(load(a.versions))
    Path(a.out).write_text(md, encoding="utf-8")
    print(md)
    print(f"\nwrote {a.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
