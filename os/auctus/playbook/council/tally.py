"""Tally the reader council by code: medians per playbook, call verdicts, and every seat's fixes kept verbatim.

  py -3 -I os/auctus/playbook/council/tally.py 2026-11-20      -> council/<date>/VERDICT.md (+ prints the table)
Class C. No seat's words are summarised away: minority objections stay, attributed by seat.
"""
import json
import statistics as st
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
day = sys.argv[1] if len(sys.argv) > 1 else "2026-11-20"
d = HERE / day
seats = {}
for p in sorted(d.glob("*__*.json")):
    slug, seat = p.stem.split("__")
    try:
        seats.setdefault(slug, []).append(json.loads(p.read_text(encoding="utf-8")))
    except ValueError as e:
        print(f"BAD JSON {p.name}: {e}")

KEYS = ["relevance", "accuracy", "usefulness", "credibility", "clarity", "length", "design_structure", "pull_to_call"]
L = [f"# Reader council verdict, {day}", "",
     "Three isolated reader seats per playbook (decision-maker, operator, skeptic), each graded alone against "
     "RUBRIC.md. Medians by code. Every fix below is the seat's own words.", "",
     "| Playbook | Seats | Overall (median) | Book the call (yes/maybe/no) | " + " | ".join(KEYS) + " |",
     "|---|---|---|---|" + "---|" * len(KEYS)]
rows = []
for slug, ss in sorted(seats.items()):
    med = {k: st.median([s["scores"].get(k, 0) for s in ss]) for k in KEYS}
    ov = st.median([s.get("overall", 0) for s in ss])
    calls = [s.get("book_call", "?") for s in ss]
    tally = f"{calls.count('yes')}/{calls.count('maybe')}/{calls.count('no')}"
    rows.append((slug, len(ss), ov, tally, med))
    L.append(f"| {slug} | {len(ss)} | {ov} | {tally} | " + " | ".join(str(med[k]) for k in KEYS) + " |")
    print(f"{slug:36} seats {len(ss)}  overall {ov}  call y/m/n {tally}  weakest: "
          + ", ".join(f"{k} {med[k]}" for k in sorted(KEYS, key=lambda k: med[k])[:3]))
for slug, ss in sorted(seats.items()):
    L += ["", f"## {slug}", ""]
    for s in ss:
        L += [f"### Seat {s.get('seat')}: {s.get('persona', '')}", "",
              f"Overall {s.get('overall')} · book the call: **{s.get('book_call')}** · stopped reading at: {s.get('stopped_reading_at', '')}", "",
              f"> {s.get('why', '')}", "", "**Top fixes**", ""]
        for f in s.get("top_fixes", []):
            L.append(f"{f.get('rank')}. *{f.get('where', '')}*: {f.get('fix', '')} ({f.get('why', '')})")
        if s.get("wrong_for_my_industry"):
            L += ["", "**Wrong for my industry**", ""] + [f"- {w}" for w in s["wrong_for_my_industry"]]
        if s.get("missing"):
            L += ["", "**Missing**", ""] + [f"- {m}" for m in s["missing"]]
        L += ["", f"**Keep:** {s.get('best_part', '')}", f"**Cut:** {s.get('cut', '')}", ""]
(d / "VERDICT.md").write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
print("->", d / "VERDICT.md")
