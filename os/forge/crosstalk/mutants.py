"""Mutation check for the relay: every guard, broken on purpose, must turn the suite red.

    py -3 -I os/forge/crosstalk/mutants.py [ids...]

Each mutant edits ONE exact string in a temp copy (<tmp>/code/os/forge/{crosstalk,muse-mcp}/, so CODE_ROOT and the
imported Muse bridge resolve inside the copy) and runs test_server.py there. The control (no edit) must pass; every
mutant must fail. A find string that doesn't match exactly once is a harness error, not a pass.
"""
from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
MUSE = HERE.parent / "muse-mcp" / "server.py"

MUTANTS = [
    ("x01", "bind every interface", 'HOST = "127.0.0.1"', 'HOST = "0.0.0.0"'),
    ("x02", "Muse auth bypass", "if tok and hmac.compare_digest(tok.encode(), gw.muse_token.encode()):", "if True:"),
    ("x03", "ChatGPT auth bypass", "if tok and oa.check_access(tok):", "if tok:"),
    ("x04", "credential block off", "        if out is None:\n            # One answer", "        if False:\n            # One answer"),
    ("x05", "class B off", 'if to == "chatgpt" and self.cls != "A" and counts:', "if False:"),
    ("x06", "name filter off on send", "out, blocked, counts = G.egress_filter(text, self.ident_rx)",
     "out, blocked, counts = G.egress_filter(text, None)"),
    ("x07", "cap checked before cleaning", 'if len(text) > MSG_MAX:\n            raise RelayError(f"the message is over',
     'if len(raw) > MSG_MAX:\n            raise RelayError(f"the message is over'),
    ("x08", "fence forgery kept", 'return _FENCE_FORGERY.sub("[fence-marker-removed]", G.clean_text(raw, None)).strip()',
     "return G.clean_text(raw, None).strip()"),
    ("x09", "fixed nonce", "nonce = secrets.token_hex(6)", 'nonce = "0" * 12'),
    ("x10", "hourly cap off", "if sum(1 for t in mine if now - t < 3600) >= SENDS_PER_HOUR:", "if False:"),
    ("x11", "daily cap off", "if sum(1 for t in mine if now - t < 86400) >= SENDS_PER_DAY:", "if False:"),
    ("x12", "store cap off", 'if len(box["messages"]) >= STORE_MAX:\n                raise RelayError(',
     "if False:\n                raise RelayError("),
    ("x13", "no expiry", "cutoff = self.clock() - MSG_TTL_S", "cutoff = 0"),
    ("x14", "class-A leftovers not withheld", 'if party == "chatgpt" and self.cls != "A":', "if False:"),
    ("x15", "redirect prefix only", r'REDIRECT_RX = re.compile(r"^https://chatgpt\.com/connector/oauth/[A-Za-z0-9_-]{1,128}$")',
     r'REDIRECT_RX = re.compile(r"^https://chatgpt\.com/")'),
    # x16 was "drop the regex's $". Since C-7 every allowlist uses fullmatch, so that edit became an equivalent mutant
    # (it survived 11-10, correctly). Retargeted to a real loosening of the same allowlist:
    ("x16", "fixed redirect matched by prefix", "uri == REDIRECT_FIXED or", "uri.startswith(REDIRECT_FIXED) or"),
    ("x17", "PKCE plain allowed", 'if q.get("code_challenge_method") != "S256"',
     'if q.get("code_challenge_method") not in ("S256", "plain")'),
    ("x18", "PKCE not verified", 'str(rec.get("challenge", "")))):',
     '_b64url(hashlib.sha256(verifier.encode("ascii")).digest()))):'),
    ("x19", "no pairing needed", 'self.check_pairing(form.get("code") or "")', "pass"),
    ("x20", "unlimited pairing tries", 'if p["attempts"] >= PAIR_ATTEMPTS:', "if False:"),
    ("x21", "pairing code reusable", 'self.store.drop("pairing.json")  # single use', "pass  # single use"),
    ("x22", "consent reusable", "if self._consents.pop(consent, None) is None:", "if self._consents.get(consent) is None:"),
    ("x23", "code reusable", 'rec = st["codes"].pop(k, None)', 'rec = st["codes"].get(k)'),
    ("x24", "refresh reuse allowed", 'if rec.get("used"):  # rotation reuse', "if False:  # rotation reuse"),
    ("x25", "old connection kept", 'f["revoked"] = True  # one ChatGPT connection', "pass  # one ChatGPT connection"),
    ("x26", "access never expires", 'st["access"] = {k: v for k, v in st["access"].items() if float(v.get("exp", 0)) >= now}',
     'st["access"] = dict(st["access"])'),
    ("x27", "tokens stored plain", 'st["access"][_h(at)] = ', 'st["access"][at] = '),
    ("x28", "client secret unchecked", "\n                and hmac.compare_digest(secret.encode(), self.client_secret.encode()))", ")"),
    ("x29", "token resource unchecked", 'if form.get("resource") is not None and form.get("resource") != self.resource:',
     "if False:"),
    ("x30", "kill switch off", 'return (state_dir() / "KILL").exists() or G.killed()', "return False"),
    ("x31", "Muse kill ignored", 'return (state_dir() / "KILL").exists() or G.killed()', 'return (state_dir() / "KILL").exists()'),
    ("x32", "origin check off", "if not o or o in gw.allowed_origins or (allow_self and o == oa.base):", "if True:"),
    ("x33", "body cap off", "if int(length) > cap:", "if False:"),
    ("x34", "Muse token never expires",
     "return self.muse_token_issued is not None and time.time() - self.muse_token_issued > MUSE_TOKEN_MAX_AGE_S",
     "return False"),
    ("x35", "state dir in repo allowed", "if sd == root or root in sd.parents:", "if False:"),
    ("x36", "any decisions file ratifies", 'if re.search(r"^## Ratification\\b", text, re.M):', "if True:"),
    ("x37", "loose class A line", 'bool(re.search(r"^crosstalk-class: A$", text, re.M))', '("crosstalk-class: A" in text)'),
    ("x38", "any verdict clears", 'if verdicts == ["SHIP"]:', "if verdicts:"),
    ("x39", "Muse bridge not pinned", '"muse-mcp/server.py": _sha_file(MUSE_SERVER),', ""),
    ("x40", "pair without a terminal", "if not (stdin_tty and stdout_tty):", "if False:"),
    ("x41", "read output unfiltered", "out, blocked, counts = G.egress_filter(raw, self.relay.ident_rx)",
     "out, blocked, counts = raw, [], {}"),
    ("x42", "repeated parameters allowed", "        if len(v) != 1:\n            return None", "        if False:\n            return None"),
    ("x43", "consent page frameable", "frame-ancestors 'none'; ", ""),
    ("x44", "any scope", "if scope is not None and not set(scope.split()) <= set(SCOPES):", "if False:"),
    ("x45", "no state check", 'if not STATE_RX.fullmatch(q.get("state") or ""):', "if False:"),
    ("x46", "consents uncapped", "if len(self._consents) >= MAX_CONSENTS:", "if False:"),
    ("x47", "codes never expire", 'st["codes"] = {k: v for k, v in st["codes"].items() if float(v.get("exp", 0)) >= now}',
     'st["codes"] = dict(st["codes"])'),
    ("x48", "rate limit off", "if len(q) >= self.rates[key]:", "if False:"),
    ("x49", "since off by one", 'msgs = [m for m in msgs if int(m.get("seq", 0)) > pos][:limit]',
     'msgs = [m for m in msgs if int(m.get("seq", 0)) >= pos][:limit]'),
    ("x50", "audit logs the text", 'check its relay messages.")\n                info.update(msg_id=m["id"], chars=len(m["text"]),',
     'check its relay messages.")\n                info.update(text=m["text"], msg_id=m["id"], chars=len(m["text"]),'),
    ("x51", "code not bound to redirect", 'rec.get("redirect_uri") != form.get("redirect_uri") or ', ""),
    ("x52", "wrong client id accepted", 'if not isinstance(cid, str) or not hmac.compare_digest(cid.encode(), self.client_id.encode()):',
     "if False:"),
    ("x53", "begin resource unchecked", 'if q.get("resource") is not None and q.get("resource") != self.resource:', "if False:"),
    ("x54", "early answer without draining", 'if self.command not in ("GET", "HEAD") and not self._body_read:\n                self._drain()',
     "pass"),
    ("x55", "OpenAI keeps a copy", '"max_output_tokens": OPENAI_MAX_OUTPUT, "store": False}',
     '"max_output_tokens": OPENAI_MAX_OUTPUT, "store": True}'),
    ("x56", "model alias", 'OPENAI_MODEL = "gpt-6.1-terra"', 'OPENAI_MODEL = "gpt-latest"'),
    ("x57", "redirects followed", "urllib.request.build_opener(urllib.request.ProxyHandler({}), _NoRedirect).open",
     "urllib.request.build_opener(urllib.request.ProxyHandler({})).open"),
    ("x58", "environment proxy used", "urllib.request.build_opener(urllib.request.ProxyHandler({}), _NoRedirect).open",
     "urllib.request.build_opener(_NoRedirect).open"),
    ("x59", "ask skips the relay's checks", 'q = self.send("muse", args, ask=True)',
     'q = {"id": _new_id(self.clock()), "from": "muse", "to": "chatgpt", "text": str(args.get("text")), "redacted": {}}'),
    ("x60", "questions never marked, so the ask cap never counts", '            if ask:\n                m["ask"] = True',
     '            if ask:\n                pass'),
    ("x61", "in-flight cap off", "if not self._inflight.acquire(blocking=False):", "if False:"),
    ("x62", "answer unfiltered", 'stored = self.send("chatgpt", {"text": text, "reply_to": q["id"]}, via="openai-api")',
     '_rx, self.ident_rx = self.ident_rx, None; stored = self.send("chatgpt", {"text": text, "reply_to": q["id"]}, via="openai-api"); self.ident_rx = _rx'),
    ("x63", "class-A leftovers in the context", '            msgs = [m for m in msgs if not (m.get("to") == "chatgpt" and m.get("redacted"))]\n        msgs = msgs[-CONTEXT_MESSAGES:]',
     "            pass\n        msgs = msgs[-CONTEXT_MESSAGES:]"),
    ("x64", "ChatGPT side gets ask_chatgpt", 'api_call = name == "ask_chatgpt" and party == "muse" and self.relay.asker is not None',
     'api_call = name == "ask_chatgpt" and self.relay.asker is not None'),
    ("x65", "key accepted from a pipe", 'if not (sys.stdin.isatty() if stdin_tty is None else stdin_tty):', "if False:"),
    ("x66", "drain unbounded", "self._read_total(int(n), DRAIN_S)", "self._read_total(int(n), G.CONN_DEADLINE_S)"),
    # ultron crosstalk gate 1, C-1..C-7
    ("x67", "C-1 per-recv timeout only", "rem = deadline - time.monotonic()", "rem = total_s"),
    ("x68", "C-2 token bucket shared", '"token" if oa.client_ok(form, self.headers.get("Authorization")) else "token_bad"', '"token"'),
    ("x69", "C-2 authorize bucket shared", '"oauth" if q and oa.client_matches(q.get("client_id")) else "oauth_bad"', '"oauth"'),
    ("x70", "C-3 context not re-filtered", 'out, _blocked, counts = G.egress_filter(m["text"], self.ident_rx)',
     'out, _blocked, counts = m["text"], [], {}'),
    ("x71", "C-4 ask cap off", "if ask and sum(1 for m in box", "if False and sum(1 for m in box"),
    ("x72", "C-4 long answers dropped", "if len(text) > MSG_MAX:  # billed already", "if False:  # billed already"),
    ("x73", "C-5 drop without the lock", "    with st.locked():\n        st.drop(name)", "    st.drop(name)"),
    ("x74", "C-6 root override served", "if REPO_ROOT != CODE_ROOT.resolve():\n        # CROSSTALK_ROOT", "if False:\n        # CROSSTALK_ROOT"),
    ("x75", "C-6 revocation ignored", 'if re.search(r"^crosstalk-ratification: revoked$", text, re.M):', "if False:"),
    ("x76", "C-7 redirect prefix match", "REDIRECT_RX.fullmatch(uri)", "REDIRECT_RX.match(uri)"),
    ("x77", "C-7 CR/LF headers let through", r'if any("\r" in str(v) or "\n" in str(v) for v in (extra or {}).values()):', "if False:"),
    # ultron gate 2 C2-2
    ("x78", "C-2 consent bucket shared", '"oauth" if oa.has_consent(form.get("consent")) else "oauth_bad"', '"oauth"'),
    ("x79", "C-2 malformed token form charged to the real bucket", 'if self._limited("token_bad"):', 'if self._limited("token"):'),
]


def stage(tmp: Path) -> Path:
    code = tmp / "code" / "os" / "forge"
    (code / "crosstalk").mkdir(parents=True)
    (code / "muse-mcp").mkdir(parents=True)
    for name in ("server.py", "test_server.py"):
        shutil.copy2(HERE / name, code / "crosstalk" / name)
    shutil.copy2(MUSE, code / "muse-mcp" / "server.py")
    return code / "crosstalk"


def run_suite(d: Path) -> tuple[int, str]:
    try:
        r = subprocess.run([sys.executable, "-I", "-B", str(d / "test_server.py")], capture_output=True, text=True,
                           timeout=300, cwd=str(d))
    except subprocess.TimeoutExpired:
        return 124, "TIMEOUT"
    fails = [ln for ln in r.stderr.splitlines() if ln.startswith(("FAIL:", "ERROR:"))]
    return r.returncode, "; ".join(fails[:4]) or r.stderr.strip().splitlines()[-1:][0] if r.stderr.strip() else ""


def main(argv: list[str]) -> int:
    want = set(argv[1:])
    chosen = [m for m in MUTANTS if not want or m[0] in want]
    tmp = Path(tempfile.mkdtemp(prefix="crosstalk-mut-"))
    try:
        d = stage(tmp)
        src = (HERE / "server.py").read_text(encoding="utf-8")
        # ultron gate 2: say which bytes were mutated, so a log proves what it ran on
        import hashlib
        print(f"bytes: server.py {hashlib.sha256((HERE / 'server.py').read_bytes()).hexdigest()} "
              f"test_server.py {hashlib.sha256((HERE / 'test_server.py').read_bytes()).hexdigest()}", flush=True)
        rc, why = run_suite(d)
        print(f"control: {'PASS' if rc == 0 else 'FAIL ' + why}", flush=True)
        if rc != 0:
            return 2
        caught, survived, broken = 0, [], []
        for mid, label, find, repl in chosen:
            n = src.count(find)
            if n != 1:
                broken.append(f"{mid} (find matches {n}x)")
                print(f"{mid} HARNESS ERROR: find string matches {n} times", flush=True)
                continue
            (d / "server.py").write_text(src.replace(find, repl), encoding="utf-8")
            t0 = time.monotonic()
            rc, why = run_suite(d)
            ok = rc != 0
            caught += ok
            if not ok:
                survived.append(mid)
            print(f"{mid} {'CAUGHT' if ok else 'SURVIVED'} {label} ({time.monotonic() - t0:.0f}s){': ' + why if ok else ''}",
                  flush=True)
        (d / "server.py").write_text(src, encoding="utf-8")
        print(f"\n{caught}/{len(chosen)} caught; survived: {survived or 'none'}; harness errors: {broken or 'none'}")
        return 0 if not survived and not broken else 1
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
