"""Score each draft (one '## ' section) with bin/slop/score.py --json via stdin. Writes slop-scores.md.
Also prints which structural checks fired so a draft can be fixed. py -I score_all.py"""
import json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SCORE = os.path.normpath(os.path.join(HERE, "..", "..", "..", "..", "..", "bin", "slop", "score.py"))
out = ["# Slop scores per draft (bin/slop/score.py, deterministic, $0)",
       "Body text only; the row citation in each heading is excluded. These are 50-120 word drafts, flagged `short_document` by the scorer, "
       "so the score is dominated by two structural checks (variance of sentence length and of paragraph length; bands are CONVENTION, "
       "not measured). Named tells are listed only when one fired.\n",
       "| Draft | Score | Band | Fired checks | Named tells |", "|---|---|---|---|---|"]
for fn in ("linkedin.md", "instagram.md"):
    txt = open(os.path.join(HERE, fn), encoding="utf-8").read()
    for sec in re.split(r"^## ", txt, flags=re.M)[1:]:
        head, _, body = sec.partition("\n")
        body = body.split("\n---")[0].strip()
        title = head.split(" (row")[0].strip()
        r = subprocess.run([sys.executable, "-I", SCORE, "--stdin", "--json"], input=body,
                           capture_output=True, text=True, timeout=60)
        try:
            j = json.loads(r.stdout)
            fired = ", ".join("%s=%.2f" % (k, v["value"]) for k, v in j["structural"].items() if v.get("fired")) or "none"
            tells = ", ".join("%s x%s" % (k, v.get("n")) for k, v in (j.get("families") or {}).items() if isinstance(v, dict)) or "none"
            out.append("| %s | %s | %s | %s | %s |" % (title[:50], j.get("score"), j.get("band"), fired, tells))
        except Exception as e:
            out.append("| %s | parse-error | %s | | |" % (title[:50], str(e)[:40]))
open(os.path.join(HERE, "slop-scores.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
print("\n".join(out[6:]))
