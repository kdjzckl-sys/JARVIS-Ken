"""Append one WARRANT Track B call to calls.jsonl, using the schema from
os/forge/research/cyber-2026-10/05-validation-kit.md. Class C, no model.

Refuses a line that names a target firm or person from call-sheet.md, so the
file stays shareable with forge (no names, no firms).

  python os/auctus/warrant-smb/log_call.py --role "broker-owner" --size 10-50 \
      --vertical "RE brokerage" --pass false --evidence "..." --m365 null --referral true
  python os/auctus/warrant-smb/log_call.py --tally
"""
import argparse, datetime, json, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "calls.jsonl"

# Tokens from the call sheet that must never appear in a logged line.
DENY = [
    "efk", "kubacki", "randy", "biggs", "coldwell", "hauss", "dwell", "gallardo",
    "hudson digs", "dibi", "bond street", "di piazza", "piazza", "scott title",
    "richard scott", "hometown", "paredes", "stanton", "spiral", "bellucci",
    "brown harris", "bhs", "woodhold", "action title", "leonard", "maestro",
    "hudson valley home", "forsyth", "mission realty", "gallery", "homequest",
]
SIZES = {"n/a", "10-50", "50-200"}


def tri(v):
    v = v.strip().lower()
    if v in ("true", "yes", "y", "1"):
        return True
    if v in ("false", "no", "n", "0"):
        return False
    if v in ("null", "none", "unknown", "?"):
        return None
    raise argparse.ArgumentTypeError(f"expected true/false/null, got {v!r}")


def tally():
    rows = [json.loads(l) for l in OUT.read_text(encoding="utf-8").splitlines() if l.strip()] if OUT.exists() else []
    b = [r for r in rows if r.get("track") == "B"]
    p = sum(1 for r in b if r.get("pass") is True)
    clean = sum(1 for r in b if r.get("pass") is True and r.get("relationship") != "auctus_client")
    print(f"Track B: {p}/{len(b)} pass; {clean} excluding auctus_client rows (THIS is the number that must reach 3).")
    print("Bar: >=3/10 clean by 2026-12-01 (2/10 = fail, sample is biased toward users); early kill 0/6 by mid-Nov.")
    if len(b) >= 6 and p == 0:
        print("EARLY KILL CONDITION MET: 0 passes in 6+ calls. Stop and write the retro.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tally", action="store_true")
    ap.add_argument("--date", default=datetime.date.today().isoformat())
    ap.add_argument("--role")
    ap.add_argument("--size", choices=sorted(SIZES))
    ap.add_argument("--vertical")
    ap.add_argument("--pass", dest="passed", type=tri)
    ap.add_argument("--evidence")
    ap.add_argument("--m365", type=tri, default=None)
    ap.add_argument("--referral", type=tri, default=False)
    ap.add_argument("--relationship", choices=["none", "auctus_client"], default="none")
    ap.add_argument("--installed-by", dest="installed_by", choices=["auctus", "kenneth", "other", "none"], default=None)
    a = ap.parse_args()
    if a.tally:
        return tally()
    missing = [k for k in ("role", "size", "vertical", "evidence") if not getattr(a, k)]
    if missing or a.passed is None:
        sys.exit(f"missing: {missing + ([] if a.passed is not None else ['pass (true/false)'])}")
    blob = " ".join([a.role, a.vertical, a.evidence]).lower()
    hits = [t for t in DENY if t in blob]
    if hits:
        sys.exit(f"REFUSED: line names a target ({', '.join(hits)}). Use role/size/vertical only.")
    row = {"date": a.date, "track": "B", "role": a.role, "size_band": a.size, "vertical": a.vertical,
           "pass": a.passed, "evidence": a.evidence, "m365_bp": a.m365, "referral_given": bool(a.referral)}
    if a.relationship != "none":
        if not a.installed_by:
            sys.exit("auctus_client row needs --installed-by auctus|kenneth|other|none (ANVIL rule 2026-10-03)")
        row["relationship"] = a.relationship
        row["installed_by"] = a.installed_by
    with OUT.open("a", encoding="utf-8") as f:
        f.write(json.dumps(row) + "\n")
    print("logged:", json.dumps(row))
    tally()


if __name__ == "__main__":
    main()
