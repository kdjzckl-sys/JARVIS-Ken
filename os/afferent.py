"""afferent.py -- does reality ever reach this OS?

Third instrument in the OS layer, sibling to registry.py and health.py.

  registry.py   who is SUPPOSED to be doing what   (reads the manifests)
  health.py     who ACTUALLY did it, and what it cost   (reads the usage log)
  afferent.py   whether anything CAME BACK           (reads the outcome stores)

THE DISTINCTION THIS TOOL EXISTS TO MAKE. A fleet generates two kinds of data:

  EFFERENT  what it produced -- dispatches, briefs, drafts, scored leads, decision
            rows. This repo has a great deal of it: 2,489 dispatches in 30 days.

  AFFERENT  what came back -- did the lead reply, did the post get seen, did the
            gate hold, did the call book. This is the only data that can teach an
            agent anything, because it is the only data whose causal origin is
            outside the system being trained.

An agent stack with rich efferent data and no afferent data is a wrapper. Not
because it calls a model -- because no information about the world enters it. The
model is the whole product, so the product is exactly as good as the model and
never gets better with use. Adding afferent data is what makes it otherwise.

WHY PROVENANCE, NOT FILL RATE. A `status: measured` column answers "was a label
written", which everyone then reads as "did we learn something true." In this repo
the single healthiest-looking store was 99.9% measured, and 100% of those labels
came from a sibling agent's heuristic gate in the same repo -- one model grading
another and calling it ground truth. So every count here is split by PROVENANCE,
and a proxy label is never added to an external one.

WHY CLASS BALANCE. A resolved set that is 100% one class carries zero bits no
matter how large it is. Several lanes here resolve only their winners, because a
winner produces an artifact to point at and a dud produces silence. Silence has to
be collected on purpose or the dataset teaches that everything works.

Class C: no model, no key, no network, no cost.

Usage:
  python os/afferent.py                # all five OSes + kernel, 30-day window
  python os/afferent.py --days 90
  python os/afferent.py --os auctus    # one OS, every store listed
  python os/afferent.py --stores       # the raw store table, no OS rollup
  python os/afferent.py --strict       # exit 1 if any OS scores WRAPPER
"""
import argparse
import datetime
import glob
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TODAY = datetime.date.today()

# ---------------------------------------------------------------------------
# Provenance table -- the load-bearing declaration in this file.
#
# A source is EXTERNAL only if the event it records happened outside this repo
# and was not produced by any agent in it. Everything an agent or a heuristic in
# this codebase decided about another agent's output is a PROXY: better than an
# internal rubric, weaker than a booked call, and never to be summed with truth.
#
# Adding a source here is a claim about causality. Make it deliberately.
# ---------------------------------------------------------------------------
EXTERNAL = {
    "call-disposition",      # a human picked up, or did not
    "reply-observed",        # a prospect actually answered
    "stage-advance-human",   # Kenneth moved the deal after a real event
    "ig-insights",           # platform-reported reach/impressions
    "li-insights",
    "social-export",         # platform export of real post performance
    "gate-result",           # a build gate passed or failed -- reality, free
    "interview-outcome",
    "checkin",               # operator self-report of a real-world day
}
PROXY = {
    "dyno-heuristic-gate",   # a sibling agent's gate liked the lead
    "wiki-artifact-trail",   # an artifact exists, therefore it was good
    "role-file-verdict",     # a file we wrote says the role was worth it
    "judge-rubric",          # an LLM graded an LLM
    "stage-advance (pending)",
}

# Stores whose path does not resolve to their true owner by prefix.
# areas/learning/ is declared wholesale to `self` in the manifests, but its
# contents are the decision logs of four other OSes. Filing the fleet's entire
# learning layer under the one OS with no autonomous loops is why much of it
# has never fired; recording the real owner here is the first step to fixing it.
OWNER_OVERRIDE = {
    "areas/learning/bmw": "auctus",
    "areas/learning/dyno": "auctus",
    "areas/learning/intent": "auctus",
    "areas/learning/hunter": "career",
    "areas/learning/reels": "altego",
    "areas/learning/brand-reels": "altego",
    "areas/learning/altego-ui": "altego",
    "areas/learning/app-ui": "altego",
    "areas/learning/video-craft": "altego",
    "areas/learning/mobile-shipping": "altego",
    # Not under areas/. owner_of() resolves a manifest's "areas" and "bins"
    # only, and Self declares this one under "systems", so without this line the
    # store would fall through to the kernel -- the OS that did not write it.
    "os/self": "self",
    "areas/learning/clipper": "kernel",
    "areas/learning/slop": "forge",
    "areas/learning/vision": "forge",
    # The loop gates, parsed out of .loops/ by os/gates.py. Forge owns the gate
    # -- bin/loops is its bin and "zero P0/P1 escapes" is its north star -- even
    # though the loops being gated belong to four different OSes. The `os` field
    # on each row records which one, so the attribution is not lost.
    "areas/learning/gates": "forge",
    "areas/learning/security-ledger.md": "forge",
    "areas/learning/brag": "career",
    "areas/learning/club-events": "career",
    "areas/learning/re-ai": "auctus",
    "areas/learning/dyno": "auctus",
    "areas/learning/playground": "self",
    "areas/learning/intent": "auctus",
    "areas/content/auctus": "auctus",
    "areas/content/altego": "altego",
    "areas/content/nissan": "kernel",
    "areas/content/research": "kernel",
    "areas/sales-trainer": "auctus",
}

# Extra stores that are not named performance.jsonl but hold decision or
# outcome rows. The reels corpora are listed deliberately even though every
# field in them is self-computed: a closed loop whose only input is another
# script in the same repo is the exact shape this tool exists to make visible,
# and leaving it out would flatter the count.
EXTRA_STORES = [
    "areas/sales-trainer/ground-truth/calls.jsonl",
    # Typed funnel history, written as each move happens by
    # jarvis-ui lib/afferentStore.ts. Before it existed, a stage change left an
    # eighth CSV column of prose ("via /pipeline board · disqualified") and who
    # moved the deal had to be read out of a sentence -- the same shape as the
    # 99 dispositions that had to be mined back out of notes.
    #
    # PARTIAL OVERLAP WITH calls.jsonl, STATED RATHER THAN HIDDEN. A dial
    # disposition that also moves a stage writes a row in BOTH stores, so the
    # two are not independent evidence about the same call. They are counted
    # separately and reported per store, which is why the per-store table above
    # the rollup exists. Only a terminal stage (won/lost) and `meeting` carry an
    # `outcome_value`; an intermediate move records the observation and abstains
    # from the class, so it cannot pad either side of the balance.
    "areas/auctus/lambo/transitions.jsonl",
    "areas/learning/reels/corpus.jsonl",
    "areas/learning/brand-reels/corpus.jsonl",
    "areas/alt-ego/pattern-library.jsonl",
    "areas/auctus/pattern-library.jsonl",
    "areas/learning/altego-ui/pattern-library.jsonl",
    "areas/auctus/intent/signals.jsonl",
    # Self's non-negotiables (os/self/nonneg.py, Class C). Provenance is
    # `checkin` -- operator self-report, already in EXTERNAL above because the
    # event happened outside this repo and no agent in it produced the answer.
    #
    # It starts EMPTY and is listed anyway, which is the whole point of the
    # declared-but-missing rule below: this is the one store in the fleet that
    # can never be backfilled, so a 0 rows / never line is the finding. Self
    # stays WRAPPER until the operator records days, and no amount of code
    # changes that.
    "os/self/data/checkins.jsonl",
]


def rel(p):
    return p.replace(os.sep, "/").replace(ROOT.replace(os.sep, "/") + "/", "")


def owner_of(path, manifests):
    r = rel(path)
    for prefix, os_id in sorted(OWNER_OVERRIDE.items(), key=lambda kv: -len(kv[0])):
        if r.startswith(prefix):
            return os_id
    best, best_len = "kernel", -1
    for os_id, m in manifests.items():
        for key in ("areas", "bins"):
            for entry in m.get(key, []):
                p = entry if isinstance(entry, str) else (entry.get("path") or "")
                if p and r.startswith(p) and len(p) > best_len:
                    best, best_len = os_id, len(p)
    return best


def read_rows(path):
    rows = []
    try:
        with open(path, encoding="utf-8", errors="replace") as fh:
            for line in fh:
                line = line.strip()
                if not line:
                    continue
                try:
                    rows.append(json.loads(line))
                except ValueError:
                    continue
    except IOError:
        pass
    return rows


def as_date(v):
    try:
        return datetime.date.fromisoformat(str(v)[:10])
    except (ValueError, TypeError):
        return None


def measure(path, cutoff):
    """One store -> its afferent profile. Pure counting, no judgement."""
    rows = read_rows(path)
    st = {
        "path": rel(path), "n": len(rows), "new": 0, "labeled": 0,
        "external": 0, "proxy": 0, "pos": 0, "neg": 0,
        "ext_pos": 0, "ext_neg": 0, "last": None, "sources": {},
    }
    for r in rows:
        d = as_date(r.get("decided") or r.get("date") or r.get("posted")
                    or r.get("observed") or r.get("collected")
                    or r.get("created_at") or r.get("generated"))
        if d and (st["last"] is None or d > st["last"]):
            st["last"] = d
        in_window = d is not None and d >= cutoff

        # A store may carry outcomes in `status`/`outcome_value` (the fleet
        # schema) or be a pure observation log where every row IS an outcome
        # (calls.jsonl). Both count; the second is the shape we want more of.
        status = r.get("status")
        src = r.get("outcome_source") or ""
        has_outcome = status == "measured" or (
            status is None and (r.get("disposition") or r.get("outcome")))

        # An observation log carries the event itself, not a verdict about it.
        # A voicemail is external reality regardless of how the row was
        # recovered -- `method: mined-prose` describes the archaeology, not the
        # provenance of what happened. Classify on the event, not the digger.
        if not src and r.get("disposition"):
            src = "call-disposition"

        if in_window:
            st["new"] += 1
        if not has_outcome:
            continue
        is_ext = src in EXTERNAL
        if in_window:
            st["labeled"] += 1
            if is_ext:
                st["external"] += 1
            else:
                st["proxy"] += 1
            st["sources"][src or "(none)"] = st["sources"].get(src or "(none)", 0) + 1

        val = r.get("outcome_value")
        if val is None and r.get("disposition"):
            # An observation log's classes are its dispositions. Anything that
            # is not a real conversation is the negative class -- collecting
            # only the wins is how a dataset learns that everything works.
            #
            # `meeting` is the dial console's key for a booked meeting
            # (DISPOSITIONS in jarvis-ui lib/dialer.ts) and was missing here, so
            # the single most valuable outcome the phone can record would have
            # scored as a dud. No row in the store carries it yet -- the tape
            # holds 53 connects and 0 booked meetings -- so this changes no
            # current count. It would have changed the first one that mattered.
            val = 1 if r.get("disposition") in ("conversation", "appointment",
                                                "booked", "meeting") else 0
        if val is not None:
            if val:
                st["pos"] += 1
                if is_ext:
                    st["ext_pos"] += 1
            else:
                st["neg"] += 1
                if is_ext:
                    st["ext_neg"] += 1
    # A snapshot store carries no per-row date. Fall back to file mtime so a
    # frozen corpus reports its staleness instead of reading as "never" -- a
    # store that looks like it was never written is easy to dismiss; one that
    # says 49 days is a finding.
    if st["last"] is None and os.path.isfile(path):
        st["last"] = datetime.date.fromtimestamp(os.path.getmtime(path))
        st["mtime_only"] = True
    return st


def north_star_readable(m):
    """Can this OS compute its own metric, or only describe it?

    An OS that cannot state its north star as a number has nothing to optimize
    against, so no feedback loop is even definable for it. This is checked
    before any store is, because it is upstream of all of them.
    """
    ns = m.get("north_star", {})
    src = ns.get("source") or ""
    cur = ns.get("current")
    files = [s.strip() for s in src.split(",") if s.strip()]
    machine = [f for f in files
               if os.path.isfile(os.path.join(ROOT, f))
               and os.path.splitext(f)[1] in (".json", ".jsonl", ".csv")]
    if machine and cur:
        return "COMPUTABLE", machine
    if machine:
        return "PARSEABLE", machine
    return ("STATED" if cur else "PROSE"), []


def verdict(agg):
    """WRAPPER / INSTRUMENTED / LEARNING -- the rule, written down.

    WRAPPER       no external label arrived in the window. Whatever the stack
                  produces, nothing about the world came back, so it cannot
                  improve with use.
    INSTRUMENTED  reality arrives, but the externally-labeled set is
                  single-class, so there is still nothing to fit. A proxy
                  label's class balance does not rescue this -- padding one
                  side with a sibling agent's verdicts is not a negative class.
    LEARNING      reality arrives and both classes are present.
    """
    if agg["external"] == 0:
        return "WRAPPER"
    if agg["ext_pos"] == 0 or agg["ext_neg"] == 0:
        return "INSTRUMENTED"
    return "LEARNING"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=30)
    ap.add_argument("--os", dest="only")
    ap.add_argument("--stores", action="store_true")
    ap.add_argument("--strict", action="store_true")
    args = ap.parse_args()
    cutoff = TODAY - datetime.timedelta(days=args.days)

    manifests = {}
    for f in sorted(glob.glob(os.path.join(ROOT, "os", "*", "os.json"))):
        m = json.load(open(f, encoding="utf-8"))
        manifests[m["id"]] = m

    paths = sorted(glob.glob(os.path.join(ROOT, "areas", "*", "*", "performance.jsonl")))
    paths += sorted(glob.glob(os.path.join(ROOT, "areas", "*", "performance.jsonl")))
    # A DECLARED STORE IS LISTED WHETHER OR NOT IT EXISTS YET. Skipping the
    # missing ones is how every silent-zero failure in this repo started: the
    # ground-truth store that sat at 0 bytes, lead_signals at 0 rows, the
    # cross-layer join that never fired. In each case a declared input was never
    # populated, the reader returned a clean green nothing, and nobody looked for
    # months. A store that has never been written prints as 0 rows / "never",
    # which is a finding; an absent line is not.
    missing = []
    for e in EXTRA_STORES:
        p = os.path.join(ROOT, e)
        if not os.path.isfile(p):
            missing.append(e)
        paths.append(p)

    stores = []
    for p in paths:
        st = measure(p, cutoff)
        st["os"] = owner_of(p, manifests)
        stores.append(st)

    shown = [s for s in stores if s["os"] == args.only] if args.only else stores

    print()
    print("  AFFERENT -- did anything come back?   last %d days" % args.days)
    print()

    if args.stores or args.only:
        print("  %-34s %-7s %6s %6s %5s %5s %5s %5s  %s"
              % ("store", "os", "rows", "new", "lbl", "EXT", "pos", "neg", "last write"))
        print("  " + "-" * 104)
        for s in sorted(shown, key=lambda x: (x["os"], x["path"])):
            age = "never" if not s["last"] else "%s (%dd)" % (s["last"], (TODAY - s["last"]).days)
            print("  %-34s %-7s %6d %6d %5d %5d %5d %5d  %s"
                  % (s["path"][:34], s["os"], s["n"], s["new"], s["labeled"],
                     s["external"], s["pos"], s["neg"], age))
        print()
        for s in sorted(shown, key=lambda x: x["path"]):
            if s["sources"]:
                tag = ", ".join("%s=%d%s" % (k, v, "" if k in EXTERNAL else " [PROXY]")
                                for k, v in sorted(s["sources"].items()))
                print("    %-32s %s" % (s["path"][:32], tag))
        shown_missing = [m for m in missing
                         if not args.only
                         or any(s["path"] == m and s["os"] == args.only for s in stores)]
        if shown_missing:
            print()
            print("  DECLARED, NEVER WRITTEN -- the store exists in this table and")
            print("    not on disk. Empty is a legitimate state (nothing has come")
            print("    back yet); INVISIBLE is not, which is why it is listed:")
            for m in shown_missing:
                print("      %s" % m)
        print()

    order = ["kernel", "auctus", "altego", "career", "forge", "self"]
    print("  %-8s %-11s %6s %6s %5s %5s %5s  %s"
          % ("OS", "north star", "rows", "new", "lbl", "EXT", "+/-", "verdict"))
    print("  " + "-" * 82)
    wrappers = []
    for os_id in order:
        agg = {k: 0 for k in ("n", "new", "labeled", "external", "proxy",
                              "pos", "neg", "ext_pos", "ext_neg")}
        for s in stores:
            if s["os"] != os_id:
                continue
            for k in agg:
                agg[k] += s[k]
        m = manifests.get(os_id)
        ns_state = "(kernel)" if not m else north_star_readable(m)[0]
        v = verdict(agg)
        if v == "WRAPPER":
            wrappers.append(os_id)
        cls = "%d/%d" % (agg["ext_pos"], agg["ext_neg"])
        print("  %-8s %-11s %6d %6d %5d %5d %5s  %s"
              % (os_id, ns_state, agg["n"], agg["new"], agg["labeled"],
                 agg["external"], cls, v))
    print()

    tot_ext = sum(s["external"] for s in stores)
    tot_lbl = sum(s["labeled"] for s in stores)
    tot_new = sum(s["new"] for s in stores)
    print("  %d decision rows in %d days. %d carried a label. %d of those came"
          % (tot_new, args.days, tot_lbl, tot_ext))
    print("  from outside this repo.")
    print()
    print("  north star: COMPUTABLE means the OS can read its own number off a")
    print("  machine-readable file today. PROSE means it cannot -- and an OS that")
    print("  cannot state its metric has nothing a loop could optimize against.")
    print()
    print("  EXT counts only sources in the provenance table at the top of this")
    print("  file. A proxy label is never added to an external one: 1,104 rows")
    print("  graded by a sibling agent's gate is one model checking another.")
    print()

    # Say what this instrument cannot yet see. A measurement tool that reports
    # only what it parses will quietly recommend building what already exists.
    runs = glob.glob(os.path.join(ROOT, ".loops", "*", "*", "gate-*.log"))
    store = os.path.join(ROOT, "areas", "learning", "gates", "performance.jsonl")
    parsed = len(read_rows(store)) if os.path.isfile(store) else 0
    if runs and parsed < len(runs):
        print("  UNCOUNTED: %d of %d loop-gate runs under .loops/ still hold their"
              % (len(runs) - parsed, len(runs)))
        print("    verdict as prose and are parsed by nothing. A build gate passing")
        print("    or failing is external reality and it is free -- it is already")
        print("    produced on every run. Run `python os/gates.py --write`.")
        print()
    elif runs:
        # Parsed is not the same as recent. The window is what decides the
        # verdict above, so say which of the two is missing rather than letting
        # a full store read as a live signal.
        b = [r for r in read_rows(store)
             if r.get("outcome_source") == "gate-result"
             and (as_date(r.get("decided")) or TODAY) >= cutoff]
        print("  GATES: %d runs parsed into areas/learning/gates/. %d of them are"
              % (parsed, len(b)))
        print("    build gates inside this window -- the only kind that is external")
        print("    reality. A judge score is an LLM's opinion and a volume floor is")
        print("    our own output; neither is evidence that anything came back.")
        print()

    if wrappers:
        print("  WRAPPER (no external signal in window): %s" % ", ".join(wrappers))
        print("    Not a judgement about the models. It means nothing about the")
        print("    world reached these OSes in the window, so nothing they do can")
        print("    get better with use.")
        print()
    if args.strict and wrappers:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
