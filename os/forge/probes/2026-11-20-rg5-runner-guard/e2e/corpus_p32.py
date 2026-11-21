"""RG5-P3-2 corpus check (read-only, counts only, prints no message text): how many real outbox
bodies the three new relationship shapes newly fail, i.e. bodies whose claim_problems now cite a
sentence that ONLY a new shape matches. Ultron measured 0 among bodies that passed both layers."""
import datetime as dt, glob, json, re, sys
repo = sys.argv[1]
sys.path.insert(0, repo + "/os/forge/st-autosend")
import policy as P  # noqa: E402

OLD = re.compile(P.RELATIONSHIP_CLAIM.pattern.split("|\\b(?:thanks|thank you)")[0], re.I)
NEW = [re.compile(r"\b(?:thanks|thank you)(?: so much)?(?: again)? for (?!reading\b|your time\b|considering\b)", re.I),
       re.compile(r"\b(?:circling|checking|looping|coming) back\b|\bfollow(?:ing)?[- ]?up\b|\bas mentioned\b|\breconnect\w*\b", re.I),
       P.RELATIONSHIP_CLAIM_NAMED]


def bodies(o):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == "body" and isinstance(v, str) and len(v) > 40:
                yield v
            else:
                yield from bodies(v)
    elif isinstance(o, list):
        for v in o:
            yield from bodies(v)


seen = set()
for f in glob.glob(repo + "/areas/network/outbox/**/*.json", recursive=True):
    try:
        d = json.load(open(f, encoding="utf-8-sig"))
    except Exception:
        continue
    for b in bodies(d):
        seen.add(b)
today = dt.date(2026, 11, 20)
newly = 0
hits = [0, 0, 0]
rel_fail = 0
for b in seen:
    probs = P.claim_problems(b, today)
    if probs and probs[0].startswith("relationship/referral claim"):
        rel_fail += 1
        frag = probs[0].split(": ", 1)[1].strip("'\"")[:60]
        if not OLD.search(frag):
            newly += 1
    for i, rx in enumerate(NEW):
        if rx.search(b):
            hits[i] += 1
NEWRX, NEWNAMED = P.RELATIONSHIP_CLAIM, P.RELATIONSHIP_CLAIM_NAMED
P.RELATIONSHIP_CLAIM, P.RELATIONSHIP_CLAIM_NAMED = OLD, re.compile(r"(?!x)x")
old_pass = {b for b in seen if not P.claim_problems(b, today)}
P.RELATIONSHIP_CLAIM, P.RELATIONSHIP_CLAIM_NAMED = NEWRX, NEWNAMED
now_fail = {b for b in old_pass if P.claim_problems(b, today)}
kinds = {}
for b in now_fail:
    fr = P.claim_problems(b, today)[0].split(": ", 1)[1].strip("'\"")
    for name, rx in zip(("thanks-for", "follow-up/back/reconnect", "per-Name"), NEW):
        if rx.search(fr):
            kinds[name] = kinds.get(name, 0) + 1
print(f"bodies passing claim_problems BEFORE: {len(old_pass)}; of those failing NOW: {len(now_fail)} {kinds}")
print(f"unique bodies {len(seen)}; first problem = relationship: {rel_fail}; of those, cited sentence matched ONLY a new shape: {newly}")
print(f"bodies containing each new shape anywhere (before other gates): thanks-for {hits[0]}, follow-up/back/reconnect {hits[1]}, per-Name {hits[2]}")
