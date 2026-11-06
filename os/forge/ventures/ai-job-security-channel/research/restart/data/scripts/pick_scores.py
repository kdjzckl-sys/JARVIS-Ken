"""Score the 12 candidate skills for the first five episodes (PLAN.md section 2).

Class C: no model calls, no network. Run: py -3 -I pick_scores.py
Inputs are typed in below from:
  - research/restart/data/skills-scored.csv  (column "score": the research rubric R+X+K+B+T, max 10)
  - research/restart/learning-and-format.md  (A1 Trends, A2 autocomplete) for the demand band
  - judgment bands for L (learnable by hand in 4-6 min), A (Level 3 possible today), S (synthetic data + common tools)
E = research score * 0.3 (so 0-3). D, L, A, S are 0-3 bands. Weights are JUDGMENT.
"""

CANDIDATES = [
    # key, skill, research score (skills-scored.csv), D, L, A, S, job family
    ("email", "Rough notes -> clear work email or memo", 9, 1, 3, 3, 3, "admin / office"),
    ("reply", "Answer a customer complaint from the written policy", 9, 1, 3, 3, 3, "customer service"),
    ("sheet", "Raw sales rows -> summary table (SUMIFS + PivotTable)", 8, 3, 2, 2, 3, "finance / ops / analysts"),
    ("clean", "Clean a messy customer list", 8, 2, 3, 2, 3, "data entry / marketing ops"),
    ("minutes", "Meeting transcript -> minutes + action list", 8, 1, 3, 3, 3, "admin / office"),
    ("prospect", "Research a prospect + first-touch sales email", 8, 2, 2, 2, 2, "sales"),
    ("sql", "SQL query that answers a report question", 8, 2, 1, 2, 1, "data / analysts"),
    ("schedule", "Conflict-free weekly schedule from requests", 7, 0, 2, 2, 2, "admin / office"),
    ("memo", "Data -> one-page findings memo", 7, 2, 2, 2, 3, "finance / ops / analysts"),
    ("variance", "Budget-vs-actual variance analysis", 6, 1, 2, 2, 3, "finance / ops / analysts"),
    ("resume", "Resume bullets + tailored cover letter", 4, 3, 3, 3, 3, "every job seeker"),
    ("recon", "Reconcile a bank statement to the books", 3, 3, 2, 2, 3, "bookkeeping"),
]


def total(c, we):
    _, _, score, d, l, a, s, _ = c
    return round(score * 0.3 * we + d + l + a + s, 1)


def rank(we):
    return sorted(CANDIDATES, key=lambda c: (-total(c, we), c[0]))


def main():
    print("| # | Skill | Research score | E (x0.3) | D | L | A | S | Total (E x2) | Equal weights | E x3 | Family |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for i, c in enumerate(rank(2), 1):
        key, skill, score, d, l, a, s, fam = c
        print(f"| {i} | {skill} | {score} | {score * 0.3:.1f} | {d} | {l} | {a} | {s} | {total(c, 2)} | {total(c, 1)} | {total(c, 3)} | {fam} |")
    for we in (1, 2, 3):
        print(f"top6 at E x{we}: {[c[0] for c in rank(we)[:6]]}")
    # family rule: walk the E x2 ranking, skip a skill whose family is already picked
    picked, fams = [], set()
    for c in rank(2):
        if c[7] in fams:
            continue
        picked.append(c[0]); fams.add(c[7])
        if len(picked) == 5:
            break
    print("family-rule picks (E x2):", picked)


if __name__ == "__main__":
    main()
