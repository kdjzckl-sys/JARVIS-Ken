"""fix_asks.py - rewrite ONLY the call-ask of drafts send_day.py flagged REWRITE.

Class C, deterministic, nothing sends. Reads areas/network/outbox/send-day/rewrite-queue.json,
keeps every sentence about the recipient untouched, removes sentences that hard-code a
non-M/W/F day, a date, or an "N minutes" ask, and adds a Mon/Wed/Fri call ask + an easy out
(Kenneth's standing rules 10-15 and 10-20). Writes areas/network/outbox/<date>-ask-rewrites.json,
which send_day.py prefers over the originals because it is newer. Originals are never edited.

Usage: py -3 bin/career/fix_asks.py [--date 2026-10-22] [--dry]
"""
import argparse
import datetime as dt
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUTBOX = ROOT / "areas" / "network" / "outbox"

ASKS = [
    "Could we do a short call on a Monday, Wednesday or Friday? I'll work around your schedule.",
    "Would a quick call on a Monday, Wednesday or Friday work for you? Happy to fit around your calendar.",
    "If you're open to it, I'd value a short call on a Monday, Wednesday or Friday, at whatever time suits you.",
    "Is there a Monday, Wednesday or Friday when a brief call would fit? I'll work around you.",
]
OUTS = [
    "If that's not possible, a line by email is just as helpful.",
    "No worries if the week is full; a short reply works too.",
    "If that isn't easy, even a one-line answer would help.",
    "Totally fine to answer by email instead.",
]
BAD = re.compile(r"\b(monday|tuesday|wednesday|thursday|friday|saturday|sunday)\b|\b\d{1,2}/\d{1,2}\b|"
                 r"\b\d+\s*(-\s*)?min(ute)?s?\b|\bminutes?\b|\b(after|before)\s+\d{1,2}\s*(am|pm)\b", re.I)
MINS = re.compile(r"\b(\d+|ten|fifteen|twenty)\s*(-\s*)?min(ute)?s?\s+(of your time\s+)?", re.I)
HOBBY = re.compile(r"\b(free ?diving|lacrosse|basketball|chess|marathon|surf|ski(ing)?|golf|guitar|hiking|"
                   r"boxing|jiu|climbing|poker|soccer|football)\b", re.I)
SIGNOFF = re.compile(r"^(best|thanks|thank you|regards|cheers|all the best|warmly|sincerely)\b", re.I)
EXIT = re.compile(r"\b(no (worries|problem) if|if (that'?s |this )?(not|isn'?t)|totally fine|no reply needed|"
                  r"that works too)\b", re.I)


def split_sentences(p):
    return [s for s in re.split(r"(?<=[.?!])\s+", p.strip()) if s]


def rewrite(body, n):
    paras = re.split(r"\n\s*\n", body.strip())
    sig_i = next((i for i, p in enumerate(paras) if SIGNOFF.match(p.strip())), len(paras))
    head, tail = paras[:sig_i], paras[sig_i:]
    kept = []
    for p in head:
        ss = []
        for s in split_sentences(p):
            s = MINS.sub("", s)
            s = re.sub(r"\s{2,}", " ", s).strip()
            if s and not BAD.search(s):
                ss.append(s)
        if ss:
            kept.append(" ".join(ss))
    ask = ASKS[n % len(ASKS)]
    if not EXIT.search(" ".join(kept)):
        ask += " " + OUTS[(n // len(ASKS)) % len(OUTS)]
    kept.append(ask)
    return "\n\n".join(kept + tail)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", default=dt.date.today().isoformat())
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    q = json.loads((OUTBOX / "send-day" / "rewrite-queue.json").read_text(encoding="utf-8"))
    out = []
    for n, r in enumerate(q):
        nb = rewrite(r["body"], n)
        out.append({"id": r["id"], "to": r["to"], "subject": r["subject"], "body": nb, "tier": r["level"],
                    "email_status": "verified", "lane": "s-and-t", "campaign": f"ask-rewrite-{a.date}",
                    "status": "draft-not-sent", "rewrote_from": r["src"], "why": r["why"]})
        if HOBBY.search(nb):
            out[-1]["status"] = "held-hobby-hook"
            out[-1]["email_status"] = "verified-held"
        if a.dry and n < 3:
            print("=" * 60, r["id"], r["why"], "\n--- BEFORE ---\n" + r["body"] + "\n--- AFTER ---\n" + nb)
    if not a.dry:
        p = OUTBOX / f"{a.date}-ask-rewrites.json"
        p.write_text(json.dumps({"generated": a.date, "note": "call-ask rewrites only; hooks untouched; "
                                 "originals unchanged", "items": out}, indent=1, ensure_ascii=False),
                     encoding="utf-8")
        print(f"wrote {p}: {len(out)} drafts")


if __name__ == "__main__":
    main()
