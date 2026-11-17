"""Run one or more lead-source adapters.

  py -3 os/auctus/leadsources/run.py formd --states CA
  py -3 os/auctus/leadsources/run.py all --states CA,NJ,NY --promote 15

Default is STAGE ONLY (os/auctus/leadsources/out/). --promote N copies each
source's top N gate-passing rows (named DM + dialable phone) into
JARVIS/wiki/raw/agents/bmw/, which the cockpit ingests into the pipeline at
`sourced` on the next board load. Nothing here contacts anyone.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import common  # noqa: E402

SOURCES = {
    "formd": ("sec_formd", "Form D raises", {"days": 120}),
    "advisers": ("sec_advisers", "SEC-registered advisers with a dated signal", {"days": 365}),
    "npi": ("npi_practices", "New independent healthcare practices (NPPES)", {"days": 365}),
    "nybrokers": ("ny_brokers", "NY boutique brokerages: broker of record + size", {}),
    # Added 2026-11-17 by the auctus-lead-sources-expand workflow (scouted, built, adversarially verified).
    "finra": ("finra_brokercheck_v2", "Owner-run broker-dealers / IB boutiques (FINRA BrokerCheck)", {"days": 730}),
    "lawfirms": ("ny_attorney_registrations_v2", "Independent law firms (NYS attorney registrations)", {"days": 365}),
    "contractors": ("ca_cslb_master_v2", "CA contractors with a new license, owner or principal (CSLB)", {"days": 365}),
}
LIMITS = {
    "formd": ["The phone is the issuer phone on the filing: at a small company often the founder's line, not confirmed.",
              "Revenue band is self-reported and usually 'Decline to Disclose'.",
              "One source per lead (the filing). Startups move: confirm the DM is still there on the call."],
    "advisers": ["Main office lines only; no direct dials.", "A headcount jump between monthly snapshots can be a late amendment, not hiring."],
    "npi": ["Front-desk phone: expect a gatekeeper.", "A new NPI can be a re-org of an existing practice, not a new one.", "No headcount in the registry."],
    "nybrokers": ["No phones: these are targets for bmw/bosch, never routed as-is."],
    "finra": ["Firm's registered business line on Form BD, never a direct dial.",
              "'New X since' dates are Form BD 'title acquired' dates: a re-filed title can look like a new hire.",
              "A cold NY scan is ~1,260 live requests (~15 min); max_live=500 spreads it over runs, cache makes re-runs free."],
    "lawfirms": ["DM = the attorney whose surname is in the firm name: common surnames can't be confirmed.",
                 "Only NY-admitted lawyers are counted, so out-of-state firms look smaller than they are.",
                 "Dated growth signals start 21+ days after the first run (it seeds a snapshot to diff against)."],
    "contractors": ["No headcount in the source: size is inferred from people on the license.",
                    "Big-brand, PE add-on and franchise filters are pattern lists: review before promoting at scale."],
}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("source", choices=[*SOURCES, "all"])
    ap.add_argument("--states", default="CA", help="comma list, e.g. CA,NJ,NY")
    ap.add_argument("--days", type=int, default=None, help="signal window; default per source")
    ap.add_argument("--limit", type=int, default=60)
    ap.add_argument("--promote", type=int, default=0, help="top N rows per source into bmw's folder (enters the pipeline)")
    a = ap.parse_args()
    states = {s.strip().upper() for s in a.states.split(",") if s.strip()}
    report = {}
    for key in (SOURCES if a.source == "all" else [a.source]):
        mod_name, title, defaults = SOURCES[key]
        mod = __import__(mod_name)
        kw = dict(defaults)
        if a.days is not None and "days" in kw:
            kw["days"] = a.days
        try:
            rows, funnel, srcs = mod.run(states, limit=a.limit, **kw)
        except Exception as e:  # one dead source never stops the others
            report[key] = {"error": f"{type(e).__name__}: {e}"[:300]}
            print(f"[{key}] FAILED: {report[key]['error']}", file=sys.stderr)
            continue
        slug = f"{key}-{'-'.join(sorted(states)).lower()}"
        res = common.write(rows, slug, funnel, srcs, promote=a.promote, title=f"{title} ({', '.join(sorted(states))})",
                           limits=LIMITS.get(key))
        report[key] = {"funnel": funnel, **res}
        print(f"[{key}] staged {res['staged_rows']} -> {res['staged']}" + (f"; promoted {res['promoted']} -> {res['bmw_csv']}" if res["promoted"] else ""))
        for line in funnel:
            print(f"    {line}")
    (common.OUT / "last-run.json").write_text(json.dumps(report, indent=1), encoding="utf-8")
    return 0 if all("error" not in v for v in report.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
