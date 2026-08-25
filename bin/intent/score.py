"""The intent scorer. Turns the append-only signal store into a 0-50 intent score
per lead, plus the evidence trail behind it.

    intent(lead) = clamp( surge * SUM_over_types( min(cap_t, SUM_over_signals(
                       weight_t * magnitude * 0.5^(age/half_life_t) * idf_t )) ), 0, scale_max )

Four ideas, in the order they matter:

1. DECAY. A signal is an observation with a date. A hiring req from March is not
   the same fact in August. Every contribution halves every half_life_days.

2. INVERSE PREVALENCE (idf). 36% of this pipeline carries the same FARE Act
   regulatory trigger. A signal everybody shares is market timing, not lead
   discrimination -- it cannot tell you who to call. Its effective weight is
   scaled down by how common it is. This is the single correction that separates
   a working home-made intent score from "fit + a constant".

3. SURGE. Bombora's actual product is not the signal, it is the baseline: a lead
   that always makes noise is not in-market, a lead that just STARTED is. Recent
   activity is compared against that lead's own trailing rate.

4. CAPS. Per type and overall, so ten news mentions can never outrank one reply.

Writes:
  areas/auctus/intent/scores.json        the sidecar the UI and the board read
  areas/learning/intent/performance.jsonl Layer-0 record for the learning loop

It does NOT write deals.json. See docs/intent-layer.md S6 -- the ingest path in
deals.ts treats a non-zero stored qual.intent as "Kenneth qualified this himself"
and stops refreshing fit/BANT/notes for that deal. Writing intent into the store
would silently freeze BMW's enrichment on every lead it touched. The sidecar
overlays at read time instead, and a human-set intent still wins.

Usage:
  python bin/intent/score.py                 # score + write sidecar, print top 20
  python bin/intent/score.py --dry-run       # print only
  python bin/intent/score.py --top 40        # longer readout
  python bin/intent/score.py --explain <id>  # full evidence trail for one lead
"""
import argparse
import math
import os
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import (PERF, SCORES, TODAY, append_jsonl, days_since, load_deals,  # noqa: E402
                  load_signals, load_taxonomy, read_json, write_json_atomic)

ENGINE = "intent-v1"


def band_of(score):
    if score >= 70:
        return "hot"
    if score >= 40:
        return "warm"
    return "cold"


def compute(taxonomy, signals, deal_ids):
    sig_cfg = taxonomy["signals"]
    scale_max = taxonomy["scale_max"]
    idf_cfg = taxonomy.get("idf", {"enabled": False})
    surge_cfg = taxonomy.get("surge", {"enabled": False})

    by_lead = defaultdict(list)
    for s in signals:
        if s.get("lead_id") in deal_ids and s.get("type") in sig_cfg:
            by_lead[s["lead_id"]].append(s)

    # --- inverse prevalence, over the SCORED UNIVERSE (all deals), not over the
    # leads that happen to have signals. Dividing by the signal-bearing subset
    # would make a common signal look rare whenever coverage is thin.
    n_universe = max(1, len(deal_ids))
    leads_with = defaultdict(set)
    for lead, sigs in by_lead.items():
        for s in sigs:
            leads_with[s["type"]].add(lead)
    idf = {}
    for t, cfg in sig_cfg.items():
        if not (idf_cfg.get("enabled") and cfg.get("idf", True)):
            idf[t] = 1.0
            continue
        n = len(leads_with.get(t, ()))
        raw = math.log(n_universe / (1.0 + n)) / math.log(n_universe) if n_universe > 1 else 1.0
        idf[t] = max(idf_cfg.get("floor", 0.25), min(idf_cfg.get("ceiling", 1.0), raw))

    rw = surge_cfg.get("recent_window_days", 30)
    bw = surge_cfg.get("baseline_window_days", 180)

    out = {}
    for lead, sigs in by_lead.items():
        per_type = defaultdict(float)
        detail = defaultdict(list)
        for s in sigs:
            t = s["type"]
            cfg = sig_cfg[t]
            age = days_since(s.get("observed"))
            decay = 0.5 ** (age / float(cfg["half_life_days"]))
            pts = cfg["weight"] * float(s.get("magnitude", 1.0)) * decay * idf[t]
            per_type[t] += pts
            detail[t].append((pts, age, s.get("evidence", ""), s.get("source", ""), s.get("observed", "")))

        components = []
        subtotal = 0.0
        for t, pts in per_type.items():
            capped = min(sig_cfg[t]["cap"], pts)
            subtotal += capped
            best = max(detail[t], key=lambda x: x[0])
            components.append({
                "type": t, "points": round(capped, 2), "raw": round(pts, 2),
                "n": len(detail[t]), "idf": round(idf[t], 3), "tier": sig_cfg[t]["tier"],
                "newest_days": min(d[1] for d in detail[t]),
                "top_evidence": best[2][:200], "source": best[3], "observed": best[4],
            })
        components.sort(key=lambda c: -c["points"])

        # --- surge
        # Only signals that carry their OWN event date can move surge. A signal
        # stamped with the note's date is telling you when BMW wrote it down, and
        # a re-ingest would otherwise spike the whole pipeline's intent at once.
        mult = 1.0
        if surge_cfg.get("enabled"):
            dated = [s for s in sigs if s.get("dated")]
            recent = sum(1 for s in dated if days_since(s.get("observed")) <= rw)
            prior = sum(1 for s in dated if rw < days_since(s.get("observed")) <= bw)
            expected = max(1.0, prior * (float(rw) / float(bw - rw)) if bw > rw else 1.0)
            mult = 1.0 + 0.5 * ((recent / expected) - 1.0)
            mult = max(surge_cfg.get("min_multiplier", 1.0),
                       min(surge_cfg.get("max_multiplier", 1.5), mult))

        total = max(0.0, min(scale_max, subtotal * mult))
        out[lead] = {
            "intent": int(round(total)),
            "surge": round(mult, 2),
            "subtotal": round(subtotal, 2),
            "n_signals": len(sigs),
            "components": components,
        }
    return out, idf


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--top", type=int, default=20)
    ap.add_argument("--explain", default="")
    args = ap.parse_args()

    tax = load_taxonomy()
    deals = load_deals()["deals"]
    by_id = {d["id"]: d for d in deals if d.get("id")}
    scored, idf = compute(tax, load_signals(), set(by_id))

    if args.explain:
        row = scored.get(args.explain)
        if not row:
            sys.exit("no intent signals for lead '%s'" % args.explain)
        d = by_id[args.explain]
        print("%s -- %s" % (args.explain, d.get("title", "")))
        print("  stage %s | fit %s | INTENT %d (surge x%s, %d signals)"
              % (d.get("stage"), (d.get("qual") or {}).get("fit"), row["intent"],
                 row["surge"], row["n_signals"]))
        for c in row["components"]:
            print("  %6.2f pts  %-18s n=%d  idf=%.2f  age=%dd  tier %d"
                  % (c["points"], c["type"], c["n"], c["idf"], c["newest_days"], c["tier"]))
            print("             %s" % c["top_evidence"])
            print("             src: %s (observed %s)" % (c["source"], c["observed"]))
        return

    ranked = sorted(scored.items(), key=lambda kv: -kv[1]["intent"])
    nonzero = [r for r in ranked if r[1]["intent"] > 0]
    print("%s: %d/%d deals carry signals, %d score > 0"
          % (ENGINE, len(scored), len(by_id), len(nonzero)))
    print("idf factors: " + ", ".join("%s=%.2f" % (t, v) for t, v in sorted(idf.items()) if v < 1.0))
    dist = defaultdict(int)
    for _, r in ranked:
        dist[r["intent"] // 10 * 10] += 1
    print("intent buckets: " + ", ".join("%d-%d:%d" % (k, k + 9, dist[k]) for k in sorted(dist)))
    print()
    print("%-38s %-10s %4s %4s %5s  %s" % ("lead", "stage", "fit", "int", "score", "top signal"))
    for lead, r in ranked[:args.top]:
        d = by_id[lead]
        fit = (d.get("qual") or {}).get("fit", 0)
        top = r["components"][0]["type"] if r["components"] else "-"
        print("%-38s %-10s %4d %4d %5d  %s"
              % (lead[:38], d.get("stage", "")[:10], fit, r["intent"], fit + r["intent"], top))

    if args.dry_run:
        print("\nDRY RUN -- sidecar not written.")
        return

    write_json_atomic(SCORES, {
        "engine": ENGINE, "taxonomy_version": tax["version"], "updated": TODAY,
        "scale_max": tax["scale_max"], "universe": len(by_id),
        "idf": {t: round(v, 3) for t, v in idf.items()},
        "leads": scored,
    })
    print("\nwrote %s" % os.path.relpath(SCORES))

    # --- Layer 0: record the decision so the learning loop has something to
    # learn from. One row the first time a lead scores, and again whenever its
    # band moves. Not one row per run -- that would be a log, not a ledger.
    prior = {}
    for r in (read_json(PERF + ".idx") or []):
        prior[r["id"]] = r["band"]
    if not prior and os.path.exists(PERF):
        from _lib import read_jsonl
        for r in read_jsonl(PERF):
            prior[r["id"]] = r.get("band")

    rows, idx = [], []
    for lead, r in scored.items():
        if r["intent"] <= 0:
            continue
        d = by_id[lead]
        fit = (d.get("qual") or {}).get("fit", 0)
        band = band_of(fit + r["intent"])
        idx.append({"id": lead, "band": band})
        if prior.get(lead) == band:
            continue
        rows.append({
            "id": lead, "decided": TODAY, "agent": "intent", "surface": "auctus-intent",
            "decision": "scored", "title": d.get("title", ""),
            "artifact": "areas/auctus/intent/scores.json",
            "outcome_value": None, "outcome_note": "", "status": "pending", "resolver": "auto",
            "fit": fit, "intent": r["intent"], "score": fit + r["intent"], "band": band,
            "stage_at_score": d.get("stage", ""), "surge": r["surge"],
            "types": sorted({c["type"] for c in r["components"]}),
            "engine": ENGINE, "taxonomy_version": tax["version"],
            "outcome_source": "stage-advance (pending)",
        })
    write_json_atomic(PERF + ".idx", idx)
    n = append_jsonl(PERF, rows)
    print("learning layer: %d new rows -> %s (%d leads tracked)"
          % (n, os.path.relpath(PERF), len(idx)))


if __name__ == "__main__":
    main()
