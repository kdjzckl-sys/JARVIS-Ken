"""Mutation check for os/forge/muse-mcp/server.py: delete one check at a time and show test_server.py fails.

    py -3 -I os/forge/muse-mcp/mutants.py                 # control + every mutant
    py -3 -I os/forge/muse-mcp/mutants.py f1a c07         # some
    py -3 -I os/forge/muse-mcp/mutants.py --check         # every FIND occurs exactly once; no suite runs
    py -3 -I os/forge/muse-mcp/mutants.py --jobs 3        # parallel (each run is one stdlib unittest process)

Each mutant is applied to a TEMP copy (never in place) with one exact-once replacement, and the suite runs against
it via MUSE_MCP_SERVER_PY. CAUGHT = the suite failed. SURVIVED = a check can be deleted without a test noticing.
Exit 0 only if the control passes and every selected mutant is caught.
"""
import concurrent.futures as cf
import os
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
TIMEOUT_S = 300

MUTANTS = [
    # fix 1: search without an oracle (decision 2026-11-06 condition 2)
    ("f1a", "search matches the raw line", "if ql in shown.lower():", "if ql in line.lower():"),
    ("f1b", "credential lines not skipped",
     "                    if shown is None:\n                        skipped += 1\n                        continue\n",
     "                    if shown is None:\n                        shown = line\n"),
    ("f1c", "no uniform fallback for search", '                if name == "search_notes":\n', "                if False:\n"),
    ("f1d", "identity regex not passed to search",
     "raw, is_err = run_tool(name, args, self.scope, self.root, self.ident_rx, meta)",
     "raw, is_err = run_tool(name, args, self.scope, self.root, None, meta)"),
    # fix 2 + the Phase 2 deadline: public-endpoint hardening
    ("f2a", "no socket timeout", "timeout = SOCKET_TIMEOUT_S  #", "timeout = None  #"),
    ("f2b", "no connection cap", "if not self._slots.acquire(blocking=False):", "if False:"),
    ("f2c", "pre-auth audit uncapped", "if len(self._pre_calls) >= self.preauth_audit_rate:", "if False:"),
    ("f2d", "suppressed count dropped",
     'audit({**entry, "suppressed_since_last": sup} if sup else entry)', "audit(entry)"),
    ("f2e", "401 bypasses the cap", 'gw.preauth_audit({"status": 401, "why": "auth"})', 'audit({"status": 401, "why": "auth"})'),
    ("f2f", "no total per-connection deadline",
     "stale = [s for s, t0 in self._live.items() if now - t0 > self._deadline]", "stale = []"),
    # v3 intake: Muse-borne text is untrusted data (condition 3)
    ("c01", "invisible characters kept (zero-width, bidi, tags, soft hyphen)",
     'return "".join(ch for ch in t if unicodedata.category(ch) != "Cf" and not _invisible_extra(ch))', "return t"),
    ("c02", "fence forgery not neutralized", 't = _FENCE_FORGERY.sub("[fence-marker-removed]", t)', "t = t"),
    ("c03", "no datamarking", 'return re.sub(r"[ \\t]+", DATAMARK, text)', "return text"),
    ("c04", "control characters kept",
     't = "".join(ch for ch in t if ch in "\\n\\t" or not (ord(ch) < 0x20 or 0x7F <= ord(ch) <= 0x9F))', "t = t"),
    ("c05", "no cap on open tasks", "if open_n >= MAX_OPEN_TASKS:", "if False:"),
    ("c06", "a task can name a lane that doesn't exist", "elif lane not in LANES:", "elif False:"),
    ("c07", "any seat drains any lane", 'if by != rec.get("seat"):', "if False:"),
    ("c08", "allowed names uncapped", "allow = allow[:MAX_ALLOW_TERMS]", "allow = allow"),
    ("c09", "get_draft shows every name", "if m.group(0).lower() in keep:", "if True:"),
    ("c10", "recipient not let through", "if lit in text:", "if False:"),
    ("c41", "text over the cap accepted", "if len(body) > TEXT_MAX:", "if False:"),
    # v3 drafts: what is decided is what is on file
    ("c11", "email bytes not re-hashed", 'if sha256_hex(canonical(rec)) != d["sha256"]:', "if False:"),
    ("c12", "proposal bytes not re-hashed",
     'if text_sha != pr["text_sha256"] or sha256_hex(canonical(rec)) != d["sha256"]:', "if False:"),
    ("c13", "store's own sha trusted", 'if r.get("sha256") != actual:', "if False:"),
    ("c14", "short hash prefix accepted", 'PREFIX_RX = re.compile(r"^[0-9a-f]{16,64}$")',
     'PREFIX_RX = re.compile(r"^[0-9a-f]{1,64}$")'),
    ("c15", "prefix may match several drafts", "if len(hits) != 1:", "if not hits:"),
    ("c30", "get_draft over-redacts (allow list dropped)", 'meta["_allow"] = (terms, lits)', 'meta["_allow"] = ((), ())'),
    ("c31", "drafts never expire", 'if kind == "draft" and st == "pending" and now > rec.get("expires_at", 0):', "if False:"),
    ("c32", "tasks never expire",
     'if kind == "task" and st in ("queued", "claimed") and now > rec.get("created_at", 0) + TASK_TTL_S:', "if False:"),
    ("c34", "recipients unchecked",
     "if not rcpts or len(rcpts) > MAX_RECIPIENTS or not all(EMAIL_RX.match(a) for a in rcpts):", "if False:"),
    ("c35", "claim re-opens a decided task", 'if t.get("status") not in ("queued", "claimed"):', "if False:"),
    ("c36", "submit without a claim", 'if t.get("status") not in ("claimed", "drafted"):', "if False:"),
    ("c40", "`done` closes a drafting task", 'if status == "done" and t.get("kind") not in ("task", "note"):', "if False:"),
    # v3 decide / release / staged: option B binding
    ("c16", "approve after the task closed", 'if t.get("draft") != d["sha256"] or t.get("status") != "drafted":', "if False:"),
    ("c17", "no step-up on approve", "step = self.spend(code, f\"muse approve {d['sha256'][:16]}\")", "step = 1"),
    ("c18", "spent step not bound to the draft",
     '                if not _create_exclusive(self.state / "steps" / f"{int(step)}.step",',
     '                if False and _create_exclusive(self.state / "steps" / f"{int(step)}.step",'),
    ("c19", "code spent before the decided check", "            if marker.exists():\n", "            if False:\n"),
    ("c20", "approval MAC not checked",
     'if not isinstance(mk.get("mac"), str) or not hmac.compare_digest(self._mac(fields), mk["mac"]):', "if False:"),
    ("c21", "step binding not checked at release", "if bound != f\"draft:{d['sha256']}\":", "if False:"),
    ("c22", "marker of another draft accepted",
     'if fields["decision"] != "approve" or fields["sha256"] != d["sha256"] or fields["task_id"] != d["task_id"]:',
     "if False:"),
    ("c25", "gmail draft id unchecked",
     "if not isinstance(gmail_draft_id, str) or not GMAIL_ID_RX.match(gmail_draft_id):", "if False:"),
    ("c26", "staged without re-verifying",
     '            self._seat_ok(d, by)\n            self._verify_approval(d)\n            d["status"] = "staged"\n',
     '            self._seat_ok(d, by)\n            d["status"] = "staged"\n'),
    ("c33", "proposal store loaded from anywhere",
     'if home not in p.parents or p.suffix != ".py" or not p.is_file():', "if False:"),
    # v3 audit: never relayed text, never the code
    ("c27", "step-up code audited", 'if k == "code":', "if False:"),
    ("c28", "relayed text audited verbatim", "elif k in _AUDIT_VERBATIM and isinstance(v, str) and len(v) <= 80:",
     "elif True:"),
    ("c29", "raw args audited", "info.update(tool=name, args=audit_args(name, args))", "info.update(tool=name, args=args)"),
    # fix pass 2026-11-07 (os/forge/audits/2026-11-07-muse-mcp-v3.md): one mutant per new check
    ("g1a", "serve skips the audit pin gate", "    if not aud:\n", "    if False:\n"),
    ("g1b", "verdict matched as a substring", 'if verdicts == ["SHIP"]:', 'if "muse-mcp-verdict: SHIP" in text:'),
    ("g1c", "pins matched as substrings",
     'if not all(re.search(rf"^muse-mcp-pin: {re.escape(k)} {v}$", text, re.M) for k, v in pins.items()):',
     'if not all(f"muse-mcp-pin: {k} {v}" in text for k, v in pins.items()):'),
    ("g1d", "a non-SHIP verdict on the same bytes doesn't veto", "    if vetoes:\n", "    if False:\n"),
    ("g1e", "the proposal store isn't pinned", '        pins["store"] = _sha_file(store)\n', "        pass\n"),
    ("a1", "token age not checked", "if age is None or age > TOKEN_MAX_AGE_S:", "if False:"),
    ("a2", "no header deadline",
     "if s not in self._headed and s not in stale and now - t0 > self._header_deadline]", "if False]"),
    ("a3", "no gateway step-up budget", "if self._budget_used(day) >= GATEWAY_STEPUP_BUDGET:", "if False:"),
    ("b1", "block error names the credential type", 'out, is_err = "blocked by the egress filter", True',
     'out, is_err = f"blocked by the egress filter ({\', \'.join(blocked)})", True'),
    ("cx1", "deny name parts on the file name only", 'for comp in p.split("/"):', 'for comp in p.split("/")[-1:]:'),
    ("cx2", "memory.md / inbox.md not denied", "if p in DENY_EXACT:", "if False:"),
    ("d1", "draft prints the drafted body to the seat",
     "print(f\"drafted {d['hash16']}: Kenneth reads it in Muse with get_draft, then decides\")", 'print(d["email"]["body"])'),
    ("d2", "email body keeps invisible characters", 'body = strip_invisible(body.replace("\\r\\n", "\\n"))',
     'body = body.replace("\\r\\n", "\\n")'),
    ("d3", "text cap checked before NFKC (truncates)", "body = clean_text(text, None)  #", "body = clean_text(text, TEXT_MAX)  #"),
    ("e1", "an unspent step is accepted at release", 'if fields["step"] > upto:', "if False:"),
    ("f1", "string arguments audited verbatim", 'return f"<{len(str(args))} chars, not an object>"', "return str(args)[:200]"),
    ("sd1", "the seed stays in serve's environment", '    os.environ.pop("JARVIS_TEAMS_TOTP_SEED", None)\n    return why\n',
     "    return why\n"),
    ("sd2", "node inherits the full environment", "env = child_env(DL_MJS=str(DENYLIST_MJS), DL_ROOT=str(root))",
     "env = dict(os.environ, DL_MJS=str(DENYLIST_MJS), DL_ROOT=str(root))"),
    ("f3", "a state dir inside the repo is allowed", "        if bad_state:\n", "        if False:\n"),
    # found by this pass's own mutant runs (two hung past 300 s): the in-process queue lock
    ("lk1", "an error inside the lock leaks it (queue wedges)",
     "        except BaseException:\n            # Any error here must give the in-process lock back.",
     "        except ZeroDivisionError:\n            # Any error here must give the in-process lock back."),
    ("lk2", "a delete-pending lock file isn't retried", "except (FileExistsError, PermissionError):",
     "except FileExistsError:"),
    # re-gate 2026-11-07 (os/forge/audits/2026-11-07-muse-mcp-v3-regate.md): N-1 the no-tools drafter child, N-2..N-4, F-3
    ("n1a", "the drafter child gets tools", '"--tools", "",', '"--tools", "default",'),
    ("n1b", "the drafter child loads MCP servers", '"--strict-mcp-config", "--mcp-config", str(mcp),', ""),
    ("n1c", "the drafter child loads settings (hooks)", '"--setting-sources", "",', ""),
    ("n1d", "a multi-turn child reply is accepted", 'if j.get("num_turns") != 1:', "if False:"),
    ("n1e", "recipients aren't checked against the record", "if not rcpts or not all(a in addrs for a in rcpts):",
     "if not rcpts:"),
    ("n1f", "a model-written FAIL reason reaches the seat",
     'raise ChannelError("the drafter declined; Kenneth sees why in Muse")',
     'raise ChannelError("the drafter declined: " + m_fail.group("why"))'),
    ("n1g", "notes get drafted", 'raise ChannelError("tasks and notes are captured as they are; nothing drafts them")',
     "pass"),
    ("n1h", "the child's reply shape isn't enforced", "        if not m:\n            self.finish(tid, by, \"failed\", \"the drafter's reply did not parse\")",
     "        if False:\n            self.finish(tid, by, \"failed\", \"the drafter's reply did not parse\")"),
    ("n2", "variation selectors / fillers kept",
     "return 0xFE00 <= o <= 0xFE0F or 0xE0100 <= o <= 0xE01EF or o in _INVISIBLE_POINTS", "return o in (0x180E, 0x034F)"),
    ("n3", "stepup.py isn't pinned", '"stepup.py": _sha_file(STEPUP_PY), ', ""),
    ("n4", "token expiry not checked while serving", "if gw.token_expired():", "if False:"),
    ("f3b", "the extended-length path spelling isn't undone", "        raw = raw[4:]\n", "        pass\n"),
    # gate 3 P3s (os/forge/audits/2026-11-07-muse-mcp-v3-gate3.md): G3-1 attested isolation, G3-2, G3-3
    ("p1a", "the drafter child runs without safe mode", '"-p", "--safe-mode", ', '"-p", '),
    ("p1b", "the drafter child may prompt (no dontAsk)", '"--permission-mode", "dontAsk", ', ""),
    ("p1c", "init tools not attested", 'if ev.get("tools") != []:', "if False:"),
    ("p1d", "init MCP servers not attested", 'if ev.get("mcp_servers") != []:', "if False:"),
    ("p1e", "init plugins not attested",
     'isinstance(p, dict) and p.get("path") == "builtin" and str(p.get("source", "")).endswith("@builtin")', "True"),
    ("p1f", "a plugin that only names itself builtin passes", 'p.get("path") == "builtin" and ', ""),
    ("p1g", "init permission mode not attested", 'if ev.get("permissionMode") != "dontAsk":', "if False:"),
    ("p1h", "the first event needn't be the init",
     'why = _init_problem(ev) if is_init else "its first event was not its init"',
     "why = _init_problem(ev) if is_init else None"),
    ("p1i", "a second init (session) is accepted",
     "raise ChannelError(\"the drafter's child started a second session; refused\")", "pass"),
    ("p1j", "a refused child is left running (no early kill)",
     "                proc.kill()  # a refused init", "                pass  # a refused init"),
    ("p1k", "no drafter deadline", "    timer.start()\n", "    pass\n"),
    ("p2a", "the contact record is inlined raw",
     "        text = clean_text(text, None)\n        if len(text) > RECORD_MAX:", "        if len(text) > RECORD_MAX:"),
    ("p2b", "the record cap isn't re-checked after cleaning", "        if len(text) > RECORD_MAX:\n", "        if False:\n"),
    ("p3", "the seat-side queue skips the audit gate", "    if cleared is None:\n", "    if False:\n"),
    # gate 4 P3s (os/forge/audits/2026-11-07-muse-mcp-v3-gate4.md): G4-1 native exe, G4-2 event allowlist, G4-3 kill
    ("q1", "a claude shim (.cmd) is launched", 'if Path(exe).suffix.lower() != ".exe":', "if False:"),
    ("q2a", "unexpected stream events are ignored", 'elif ev.get("type") not in _CHILD_EVENTS:', "elif False:"),
    ("q2b", "a tool call in the stream is ignored", 'elif ev.get("type") == "assistant" and any(', "elif False and any("),
    ("q3a", "the kill switch doesn't stop the seat side", 'if killed() and a.sub in ("draft", "release", "staged"):',
     "if False:"),
    ("q3b", "the kill switch stops drafting only", 'if killed() and a.sub in ("draft", "release", "staged"):',
     'if killed() and a.sub in ("draft",):'),
]
NEW_1107 = ["c01", "c41", "g1a", "g1b", "g1c", "g1d", "g1e", "a1", "a2", "a3", "b1", "cx1", "cx2", "d1", "d2", "d3", "e1",
            "f1", "sd1", "sd2", "f3", "lk1", "lk2"]


def run(code: str) -> tuple[int, str]:
    with tempfile.TemporaryDirectory(prefix="muse-mut-") as d:
        # The real layout, so the copy's CODE_ROOT is <d>/code. (The old <d>/a/b layout made CODE_ROOT the system temp
        # dir, which the state-dir guard, F-3, rightly refuses: every test state dir sits under it.)
        sp = Path(d) / "code" / "os" / "forge" / "muse-mcp" / "server.py"
        sp.parent.mkdir(parents=True)
        sp.write_text(code, encoding="utf-8")
        (sp.parent / "drafter-prompt.md").write_bytes((HERE / "drafter-prompt.md").read_bytes())  # the child's prompt
        env = dict(os.environ, MUSE_MCP_SERVER_PY=str(sp),
                   MUSE_MCP_DENYLIST_MJS=str(REPO / "bin" / "revolver" / "lib" / "denylist.mjs"))
        try:
            r = subprocess.run([sys.executable, "-I", str(HERE / "test_server.py")], env=env,
                               capture_output=True, text=True, timeout=TIMEOUT_S)
        except subprocess.TimeoutExpired:
            return -1, "TIMEOUT"
        lines = (r.stdout + r.stderr).splitlines()
        # Name EVERY failing test, not just one: a timing-sensitive test failing under load must not be the only
        # evidence that a mutant was caught (2026-11-06: c26 and f2b showed only the trickle test).
        fails = [ln for ln in lines if ln.startswith(("FAIL:", "ERROR:"))]
        summary = [ln for ln in lines if ln.startswith(("Ran ", "OK", "FAILED"))]
        return r.returncode, " | ".join(fails + summary[-2:])


def main(argv: list[str]) -> int:
    jobs = 1
    if "--jobs" in argv:
        i = argv.index("--jobs")
        jobs = max(1, int(argv[i + 1]))
        argv = argv[:i] + argv[i + 2:]
    src = (HERE / "server.py").read_text(encoding="utf-8")
    only = {a for a in argv if not a.startswith("--")}
    todo = [m for m in MUTANTS if not only or m[0] in only]
    bad = [(m[0], src.count(m[2])) for m in todo if src.count(m[2]) != 1]
    if bad:
        print("anchors not unique / missing:", bad)
        return 2
    if "--check" in argv:
        print(f"{len(todo)}/{len(todo)} mutants apply exactly once")
        return 0
    rc, tail = run(src)
    print(f"control  {'PASS' if rc == 0 else 'FAIL'}  {tail}", flush=True)
    if rc != 0:
        print("control failed: the harness or the suite is broken, not the mutants")
        return 2
    caught = 0
    with cf.ThreadPoolExecutor(max_workers=jobs) as ex:
        futs = {ex.submit(run, src.replace(old, new)): (mid, name) for mid, name, old, new in todo}
        for f in cf.as_completed(futs):
            mid, name = futs[f]
            rc, tail = f.result()
            ok = rc not in (0, -1)
            caught += ok
            print(f"{mid:5} {'CAUGHT  ' if ok else ('TIMEOUT ' if rc == -1 else 'SURVIVED')} {name}  [{tail}]", flush=True)
    print(f"{caught}/{len(todo)} caught")
    return 0 if caught == len(todo) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
