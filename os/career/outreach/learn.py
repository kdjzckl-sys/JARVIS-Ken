#!/usr/bin/env python3
"""The outcome half of the layer: join what was scored to what came back.

    py -3 learn.py                 # what the lane has actually learned
    py -3 learn.py --power         # how many sends until a difference is real
    py -3 learn.py --json

TWO LEDGERS, JOINED ON THE CONTACT SLUG

  areas/network/learning/outcomes.jsonl   written by bin/network/mark_sent.py and
                                          mark_reply.py -- sent_at, replied_at,
                                          tier, template, address_tier
  os/career/outreach/scores.jsonl         written by snapshot.py at the moment a
                                          message is queued -- mass, signal,
                                          boilerplate share, ask kind, level

  Without the second file the first can never answer "which kind of message
  worked", only "how many replied". The features have to be frozen at send time,
  because the draft gets edited afterwards and a score recomputed later is a
  score of a different message.

THE RULE THIS FILE EXISTS TO ENFORCE

  No rate is printed that the ledger does not contain. Zero sends prints zero
  and says so. The previous ground-truth store in this repo sat at 0 bytes for
  months while dashboards reported on it (memory/project_ground_truth_seam_never_fired),
  and the fix is not discipline, it is a tool that refuses.

THE CONFOUND THAT WOULD RUIN THE FIRST BATCH

  An address written by bin/network/email_patterns.py is a HYPOTHESIS, never an
  observation. A send to a guessed address that gets no reply teaches nothing
  about the message -- it may never have been delivered. So outcomes are split
  by address_tier and copy conclusions are drawn ONLY from verified addresses.
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
OUTCOMES = REPO / "areas" / "network" / "learning" / "outcomes.jsonl"
SCORES = HERE / "scores.jsonl"


def read_jsonl(path):
    rows = []
    if not path.exists():
        return rows
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            rows.append(json.loads(line))
        except json.JSONDecodeError:
            continue
    return rows


def band(v, edges=(20, 40, 60)):
    if v is None:
        return "?"
    for i, e in enumerate(edges):
        if v < e:
            return "<%d" % e
    return ">=%d" % edges[-1]


def join():
    """Latest score snapshot per id, joined onto every recorded send."""
    scores = {}
    for r in read_jsonl(SCORES):
        scores[r.get("id")] = r  # later snapshot wins
    rows = []
    for o in read_jsonl(OUTCOMES):
        s = scores.get(o.get("id"), {})
        rows.append({
            "id": o.get("id"),
            "sent_at": o.get("sent_at"),
            "replied": bool(o.get("replied_at")),
            "booked": bool(o.get("call_booked_at")),
            "level": s.get("level") or o.get("tier") or "?",
            "template": o.get("template") or s.get("template") or "?",
            "address_tier": o.get("address_tier") or "?",
            # Rows before 2026-10-05 predate the SHU mailbox: all went out of Gmail.
            "mailbox": o.get("mailbox") or "gmail",
            "mass": s.get("mass"),
            "signal": s.get("signal"),
            "boiler": s.get("boilerplate_share"),
            "ask_kind": s.get("ask_kind"),
            "scored": bool(s),
        })
    return rows


def rate_table(rows, key, title):
    groups = {}
    for r in rows:
        g = groups.setdefault(r[key] if r[key] is not None else "?",
                              {"n": 0, "replied": 0})
        g["n"] += 1
        g["replied"] += 1 if r["replied"] else 0
    print("\n  %s" % title)
    print("    %-20s%6s%9s%9s" % ("", "sent", "replied", "rate"))
    for k in sorted(groups, key=str):
        g = groups[k]
        rate = 100.0 * g["replied"] / g["n"] if g["n"] else 0.0
        flag = "" if g["n"] >= 30 else "   (n too small to read)"
        print("    %-20s%6d%9d%8.1f%%%s" % (k, g["n"], g["replied"], rate, flag))


def required_n(p0, lift, alpha=0.05, power=0.80):
    """Two-proportion sample size per arm, normal approximation.

    No scipy on this box, so the z-values are the standard two-sided 5% / 80%
    constants rather than computed. Stated here rather than hidden: z_a=1.96,
    z_b=0.84.
    """
    p1 = min(0.999, p0 + lift)
    pbar = (p0 + p1) / 2.0
    num = (1.96 * math.sqrt(2 * pbar * (1 - pbar)) +
           0.84 * math.sqrt(p0 * (1 - p0) + p1 * (1 - p1))) ** 2
    den = (p1 - p0) ** 2
    return int(math.ceil(num / den))


def power_report(rows):
    sent = [r for r in rows if r["sent_at"]]
    replied = sum(1 for r in sent if r["replied"])
    n = len(sent)
    p0 = (replied / n) if n else None

    print("\nPOWER — how many sends before a difference means anything\n")
    if p0 is None:
        print("  No sends, so there is no baseline reply rate to power against.")
        print("  Published cold-outreach rates are other people's lanes; using one")
        print("  as your prior is how a lane talks itself into a conclusion it did")
        print("  not earn. The table below is therefore shown for a RANGE of")
        print("  plausible baselines, labelled as assumptions, not as your number.\n")
        baselines = [0.05, 0.10, 0.20]
    else:
        print("  Observed baseline: %d/%d = %.1f%%\n" % (replied, n, 100 * p0))
        baselines = [p0]

    print("    %-12s%-12s%12s%14s" % ("baseline", "lift to see", "n per arm", "total sends"))
    for b in baselines:
        for lift in (0.05, 0.10, 0.20):
            need = required_n(b, lift)
            print("    %-12s%-12s%12d%14d"
                  % ("%.0f%%" % (100 * b), "+%.0f pts" % (100 * lift), need, 2 * need))
    print("\n  Read this before running an A/B on templates. At a 10% baseline,")
    print("  telling a 10-point difference apart from noise needs a few hundred")
    print("  sends per arm. This lane has 170 contacts TOTAL. So the honest design")
    print("  is not an A/B test -- it is a gate on the one thing that is measurable")
    print("  at n=170 (did they reply at all), plus per-message diagnosis.")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--power", action="store_true")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    rows = join()
    if a.json:
        print(json.dumps(rows, indent=2, ensure_ascii=False))
        return 0

    sent = [r for r in rows if r["sent_at"]]
    scored = [r for r in sent if r["scored"]]
    print("OUTREACH LEARNING LEDGER")
    print("  outcomes      : %s" % OUTCOMES)
    print("  score snapshots: %s" % SCORES)
    print("  sends recorded : %d" % len(sent))
    print("  with a frozen score: %d" % len(scored))
    print("  replies        : %d" % sum(1 for r in sent if r["replied"]))

    if not sent:
        print("\n  NOTHING HAS BEEN SENT. There is nothing to learn from yet, and every")
        print("  reply-rate number this file could print would be invented.")
        print("\n  What is already true without a single send:")
        print("    * the scorer measures similarity to a corpus, which needs no outcomes")
        print("    * the level model says what each seat can do, which needs no outcomes")
        print("    * neither of those is evidence about what gets a REPLY, and this file")
        print("      will keep saying so until the ledger disagrees.")
        if a.power:
            power_report(rows)
        return 0

    verified = [r for r in sent if r["address_tier"] == "verified"]
    guessed = [r for r in sent if r["address_tier"] == "pattern"]
    if guessed:
        print("\n  ADDRESS CONFOUND: %d of %d sends went to a CONSTRUCTED address."
              % (len(guessed), len(sent)))
        print("  A non-reply there may be a bounce, not a rejection of the message.")
        print("  Copy conclusions below are drawn from the %d verified-address sends only."
              % len(verified))
    pool = verified if verified else []

    rate_table(sent, "level", "REPLY RATE BY LEVEL (all sends)")
    rate_table(sent, "address_tier", "REPLY RATE BY ADDRESS TIER (the deliverability check)")
    # Outlook takes verified addresses only, so compare mailboxes on verified
    # sends or the gap is just the address confound again.
    if pool and len({r["mailbox"] for r in pool}) > 1:
        rate_table(pool, "mailbox", "REPLY RATE BY MAILBOX (verified addresses only: .edu vs gmail)")
    if pool:
        for r in pool:
            r["mass_band"] = band(r["mass"])
        rate_table(pool, "template", "REPLY RATE BY TEMPLATE (verified addresses only)")
        rate_table(pool, "mass_band", "REPLY RATE BY MASS BAND (verified addresses only)")
    else:
        print("\n  No verified-address sends yet, so no copy conclusion is available.")

    if a.power:
        power_report(rows)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
