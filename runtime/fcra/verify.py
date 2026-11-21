import re, os, sys

BASE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(BASE, "..", ".."))
DRAFT = os.path.join(REPO, "areas", "content", "auctus", "drafts", "post.md")

raw = open(DRAFT, encoding="utf-8").read()

# --- 1. ASCII purity (the PS 5.1 judge-pipe mojibake trap) -------------------
bad = [(i, hex(ord(c)), c) for i, c in enumerate(raw) if ord(c) > 126 or (ord(c) < 9)]
print("non-ASCII/control bytes:", len(bad))
for b in bad[:10]:
    print("   ", b)

# --- 2. word count -----------------------------------------------------------
body = raw.split("---", 2)[-1]
print("body word count:", len(body.split()))
print("body chars:", len(body.strip()))

# --- 3. quoted spans: split on the quote char, take ODD indices --------------
# (11-20 lesson: a regex over quote PAIRS silently 'verifies' the prose between
#  a closing and the next opening quote. Alternating split indices cannot.)
parts = raw.split('"')
if len(parts) % 2 == 0:
    print("!! ODD NUMBER OF QUOTE CHARACTERS - unbalanced quotes in draft")
spans = [parts[i] for i in range(1, len(parts), 2)]

srcs = {}
for f in ["2024-1681b.txt", "2024-1681a.txt", "2024-1681n.txt"]:
    t = open(os.path.join(BASE, f), encoding="utf-8").read()
    t = re.sub(r"\s+", " ", t)
    srcs[f] = t

def norm(s):
    return re.sub(r"\s+", " ", s).strip()

ok = 0
fail = []
for s in spans:
    n = norm(s)
    if not n:
        continue
    hits = [f for f, t in srcs.items() if n in t]
    if hits:
        ok += 1
        print("OK   [%s] %s" % (hits[0].replace("2024-", "").replace(".txt", ""), n[:78]))
    else:
        fail.append(n)
        print("MISS %s" % n[:110])

print()
print("quoted spans checked: %d   matched: %d   unmatched: %d" % (len(spans), ok, len(fail)))

# --- 4. arithmetic -----------------------------------------------------------
print("arith 300 x 1000 =", 300 * 1000, "-> draft says $300,000:", (300 * 1000) == 300000)

# --- 5. the '5 business days' novelty claim ----------------------------------
b = srcs["2024-1681b.txt"]
print("count of '5 business days' in 1681b:", b.count("5 business days"))
print("count of 'five business' in 1681b:", b.lower().count("five business"))

# --- 6. no fabricated client / before-after ----------------------------------
for trap in ["client result", "Illustrative"]:
    print("contains %r:" % trap, trap in raw)

sys.exit(1 if (fail or bad) else 0)
