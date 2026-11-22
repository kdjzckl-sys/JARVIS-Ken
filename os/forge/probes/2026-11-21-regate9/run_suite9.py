"""Run one st-autosend test module, optionally only some classes or without some. Read-only harness.
    <python> -I -B run_suite9.py <repo> <module> [--only C1,C2] [--skip C3,C4]
Class selection lets Regate5Guard (10 PowerShell workers) and Regate8Probes run as separate steps."""
import sys, unittest
from pathlib import Path

repo, mod = Path(sys.argv[1]).resolve(), sys.argv[2]
args = sys.argv[3:]
only = set(args[args.index("--only") + 1].split(",")) if "--only" in args else None
skip = set(args[args.index("--skip") + 1].split(",")) if "--skip" in args else set()
# Method-level excludes: the two tests that pass `--live` (my hard limit: no --live, even into a refusal).
skip_tests = set(args[args.index("--skip-tests") + 1].split(",")) if "--skip-tests" in args else set()
sys.path.insert(0, str(repo / "os" / "forge" / "st-autosend"))
m = __import__(mod)


def flat(s):
    for t in s:
        if isinstance(t, unittest.TestSuite):
            yield from flat(t)
        else:
            yield t


tests = list(flat(unittest.defaultTestLoader.loadTestsFromModule(m)))
cls = lambda t: type(t).__name__
keep = [t for t in tests if (only is None or cls(t) in only) and cls(t) not in skip
        and t.id().split(".")[-1] not in skip_tests]
names = sorted({cls(t) for t in tests})
print(f"{mod}: {len(tests)} tests in {len(names)} classes, running {len(keep)} (only={sorted(only) if only else 'all'}, "
      f"skip={sorted(skip)}, skip_tests={sorted(skip_tests)})", flush=True)
r = unittest.TextTestRunner(verbosity=1).run(unittest.TestSuite(keep))
print(f"RESULT {mod} run={r.testsRun} failures={len(r.failures)} errors={len(r.errors)} skipped={len(r.skipped)}", flush=True)
sys.exit(0 if r.wasSuccessful() else 1)
