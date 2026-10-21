"""Mutation check: remove each security check one at a time and show the suite fails.

    python -I -B tests/mutants.py            # all mutants
    python -I -B tests/mutants.py --only M03

For each mutant: copy src/ to a temp tree, apply ONE exact-once text
replacement (refuse if the FIND text doesn't occur exactly once, so a stale
mutant can't silently pass), run the whole unittest suite against the copy
(CC_SRC), time-boxed to 240 s. KILLED = the suite failed. SURVIVED = a check
can be deleted without any test noticing. Exit 0 only if every mutant is killed
and the unmutated baseline passes.
"""
from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
CC = HERE.parent
TIMEOUT_S = 240

# (id, file under src/command_channel, FIND, REPLACE, what the mutant removes)
MUTANTS = [
    ("M01", "approvals.py",
     "    if not (_same(actual, item.get(\"sha256\")) and _same(actual, sha256)):",
     "    if False:",
     "decide: recomputed hash == stored == submitted"),
    ("M02", "approvals.py",
     "    if mk.get(\"decision\") != \"approve\" or not (_same(actual, mk.get(\"sha256\"))",
     "    if False and not (_same(actual, mk.get(\"sha256\"))",
     "claim: hash compare against the approved hash"),
    ("M03", "approvals.py",
     "    if not c.create_exclusive(_marker(item[\"id\"], \"decided\"), marker):",
     "    if False:",
     "decide: single-use marker"),
    ("M04", "approvals.py",
     "    if not c.create_exclusive(_marker(item[\"id\"], \"claimed\"),",
     "    if False and c.create_exclusive(_marker(item[\"id\"], \"claimed\"),",
     "claim: single-use claim marker"),
    ("M05", "approvals.py",
     "    if c.norm_guid(approver_id) not in allow:",
     "    if False:",
     "decide: approver allowlist membership"),
    ("M06", "approvals.py",
     "    if not allow:\n",
     "    if False:\n",
     "decide: empty allowlist fails closed"),
    ("M07", "approvals.py",
     "    if not tenant or tenant in refused:",
     "    if not tenant:",
     "decide: refused-tenant list"),
    ("M08", "approvals.py",
     "BUILTIN_REFUSED_TENANTS = frozenset({\"51f07c22-53b7-44df-b97c-a13261d71075\"})",
     "BUILTIN_REFUSED_TENANTS = frozenset()",
     "decide: built-in Seton Hall tenant refusal"),
    ("M09", "approvals.py",
     "    if tenant != want_tenant:",
     "    if False:",
     "decide: tenant must equal the configured tenant"),
    ("M10", "approvals.py",
     "    if c.now_utc() >= c.parse_ts(item[\"expires_at\"]):\n        _refuse(\"approval expired\", **ctx)",
     "    if False:\n        _refuse(\"approval expired\", **ctx)",
     "decide: expiry"),
    ("M11", "approvals.py",
     "    if c.now_utc() >= c.parse_ts(item[\"expires_at\"]):\n        _refuse_exec(",
     "    if False:\n        _refuse_exec(",
     "claim: expiry"),
    ("M12", "approvals.py",
     "    killed, why = lanes.is_killed(lane)\n    if killed:\n        _refuse(",
     "    killed, why = False, \"\"\n    if killed:\n        _refuse(",
     "decide: lane kill check"),
    ("M13", "lanes.py",
     "    if killed:\n        return Check(lane, False, _killed_mode(lane), [why])",
     "    if False:\n        return Check(lane, False, _killed_mode(lane), [why])",
     "lanes.check: kill switch"),
    ("M14", "lanes.py",
     "    except OSError:\n        return None",
     "    except OSError:\n        return False",
     "lanes: unreadable kill state = killed (fail closed)"),
    ("M15", "lanes.py",
     "    if n >= cap:",
     "    if False:",
     "lanes.check: daily cap"),
    ("M16", "lanes.py",
     "    if n > cap:\n        if not enforce:",
     "    if False:\n        if not enforce:",
     "lanes.check: over-cap day trips the lane"),
    ("M17", "lanes.py",
     "        return min(want, AUTOREPLY_HARD_CAP), []",
     "        return want, []",
     "lanes: auto-reply hard ceiling of 10"),
    ("M18", "lanes.py",
     "    return min(ceiling, base), []",
     "    return ceiling, []",
     "lanes: linkedin never above manual baseline"),
    ("M19", "lanes.py",
     "    ramp = first is None or (now - first) < dt.timedelta(days=LINKEDIN_RAMP_DAYS)",
     "    ramp = False",
     "lanes: 30-day ramp at <=5/day"),
    ("M20", "lanes.py",
     "    if not v.ok:\n        return Check(",
     "    if False:\n        return Check(",
     "lanes.check: refuse on a broken ledger chain"),
    ("M21", "lanes.py",
     "        if m.group(1) < trip_day:",
     "        if False:",
     "clear: board decision dated before the trip"),
    ("M22", "lanes.py",
     "        if mtime <= tripped:",
     "        if False:",
     "clear: board decision written before the trip"),
    ("M23", "lanes.py",
     "        if not confirmed_by_kenneth:",
     "        if False:",
     "clear: auto-reply kill needs Kenneth's confirmation"),
    ("M24", "ledger.py",
     "        if rec.get(\"prev_sha256\") != prev:",
     "        if False:",
     "ledger.verify: chain link"),
    ("M25", "ledger.py",
     "        if rec.get(\"sha256\") != line_sha(rec):",
     "        if False:",
     "ledger.verify: line self-hash"),
    ("M26", "ledger.py",
     "        rec[\"prev_sha256\"] = _last_sha(p)",
     "        rec[\"prev_sha256\"] = GENESIS",
     "ledger.append: link to the previous line"),
    ("M27", "common.py",
     "    if unicodedata.category(ch) in _ESCAPE_CATEGORIES:\n        return True",
     "    if False:\n        return True",
     "render: escape Cc/Cf/Cs/Co/Cn/Z* characters"),
    ("M28", "common.py",
     "    return any(lo <= cp <= hi for lo, hi in _DEFAULT_IGNORABLE)",
     "    return False",
     "render: escape default-ignorable code points"),
    ("M29", "common.py",
     "        elif ch == \"<\" and s.startswith(\"<U+\", i):",
     "        elif False:",
     "render: injective escaping of a literal '<U+'"),
    ("M30", "approvals.py",
     "    _write_item(item)          # durable EXECUTING before any side effect",
     "    pass",
     "claim: durable EXECUTING before the side effect"),
    ("M31", "approvals.py",
     "    ledger.append({**base, \"outcome\": \"CLICKING\"})          # BEFORE the side effect",
     "    pass",
     "execute: CLICKING ledger line before the side effect"),
    ("M32", "approvals.py",
     "    if not chk.allowed:",
     "    if False:",
     "claim: the lane gate still runs at execution"),
    ("M33", "approvals.py",
     "        problems = render_problems(env)\n        if problems:",
     "        problems = render_problems(env)\n        if False:",
     "decide: approve refused when the card couldn't show every field"),
    ("M34", "approvals.py",
     "        _ascii_param(\"to\", payload[\"to\"], EMAIL_RE)",
     "        pass",
     "stage: recipient is exactly one plain address"),
    ("M35", "approvals.py",
     "    if unknown:\n        raise InvalidPayload",
     "    if False:\n        raise InvalidPayload",
     "stage: every parameter must be in the schema"),
    ("M36", "approvals.py",
     "        lines += [\"| \" + ln for ln in shown.split(\"\\n\")]",
     "        lines += [ln for ln in shown.split(\"\\n\")]",
     "render: plain-text value lines can't forge a field header"),
    ("M37", "ping.py",
     "    if event[\"kind\"] == \"kill_trip\":\n        return {\"action\": PING",
     "    if False:\n        return {\"action\": PING",
     "ping: kill trips always ping"),
    ("M38", "ping.py",
     "            if rule[\"action\"] == PING and in_quiet_hours(pol, now) \\",
     "            if False \\",
     "ping: quiet hours"),
    ("M39", "ping.py",
     "        decision, cap = {\"action\": PING, \"rule\": \"evaluator-error\", \"reason\": str(exc)}, None",
     "        decision, cap = {\"action\": BATCH, \"rule\": \"evaluator-error\", \"reason\": str(exc)}, None",
     "ping: a broken policy still pings"),
    ("M41", "approvals.py",
     "                 \"value\": c.escape_hidden(payload[text_field])[0][:MAX_RENDER_FIELD_CHARS]}],",
     "                 \"value\": payload[text_field][:MAX_RENDER_FIELD_CHARS]}],",
     "render: Edit box prefill is escaped too"),
    ("M40", "common.py",
     "        raise StateError(f\"state dir {base} is inside the repo; Class A state must live outside it\")",
     "        pass",
     "state dir: refuse a path inside the repo"),
]


def run_suite(src: Path) -> tuple[int, float, str]:
    env = dict(os.environ, CC_SRC=str(src), PYTHONIOENCODING="utf-8")
    t = time.monotonic()
    try:
        p = subprocess.run([sys.executable, "-I", "-B", "-m", "unittest", "discover", "-s", str(HERE)],
                           env=env, capture_output=True, text=True, encoding="utf-8", errors="replace",
                           timeout=TIMEOUT_S, cwd=str(CC))
        tail = (p.stderr or "").strip().splitlines()[-1:] or [""]
        return p.returncode, time.monotonic() - t, tail[0]
    except subprocess.TimeoutExpired:
        return -9, time.monotonic() - t, f"TIMEOUT after {TIMEOUT_S}s (counted as killed)"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--only")
    a = ap.parse_args(argv)
    tmp = Path(tempfile.mkdtemp(prefix="cc-mut-"))
    try:
        # Mirror the repo depth so common.REPO resolves inside the temp tree.
        base = tmp / "os" / "forge" / "command-channel" / "src"
        shutil.copytree(CC / "src", base)
        rc, secs, tail = run_suite(base)
        print(f"BASELINE  rc={rc} {secs:5.1f}s  {tail}")
        if rc != 0:
            print("baseline suite fails; mutants are meaningless")
            return 2
        killed = survived = 0
        for mid, fname, find, rep, what in MUTANTS:
            if a.only and mid != a.only:
                continue
            work = tmp / f"m-{mid}" / "os" / "forge" / "command-channel" / "src"
            shutil.copytree(CC / "src", work)
            f = work / "command_channel" / fname
            text = f.read_text(encoding="utf-8")
            n = text.count(find)
            if n != 1:
                print(f"{mid}  BROKEN MUTANT: FIND occurs {n} times in {fname} ({what})")
                survived += 1
                continue
            f.write_text(text.replace(find, rep, 1), encoding="utf-8", newline="\n")
            rc, secs, tail = run_suite(work)
            ok = rc != 0
            killed += ok
            survived += not ok
            print(f"{mid}  {'KILLED  ' if ok else 'SURVIVED'} {secs:5.1f}s  {what}  [{tail}]")
        print(f"\n{killed} killed, {survived} survived")
        return 0 if survived == 0 else 1
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    raise SystemExit(main())
