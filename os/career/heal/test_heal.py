# -*- coding: utf-8 -*-
"""Tests for os/career/heal/heal.py. Every case builds a throwaway repo; nothing real is read or written.
    py -3 -m pytest -q -p no:cacheprovider os/career/heal/test_heal.py
"""
import datetime as dt
import hashlib
import json
import os
import shutil
import sys
import tempfile
import types
import unittest
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import heal as H  # noqa: E402

HERE = Path(__file__).resolve().parent
NOW = dt.datetime(2026, 11, 21, 10, 0)  # a Saturday


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="heal-test-"))
        self.repo = self.tmp / "repo"
        (self.repo / "os/career/heal").mkdir(parents=True)
        # Start every case from the UNRATIFIED baseline, whatever the live policy says today.
        pol = json.loads((HERE / "policy.json").read_text(encoding="utf-8"))
        pol["ratified_by_kenneth"] = False
        for h in pol["healers"].values():
            h["mode"] = "propose"
        (self.repo / "os/career/heal/policy.json").write_text(json.dumps(pol), encoding="utf-8")
        for d in ("areas/career/roles", "areas/career/drafts", "areas/network/contacts", "areas/network/outbox",
                  "bin/resume", "bin/career", "os/forge/st-autosend", "os/career/common-ground"):
            (self.repo / d).mkdir(parents=True, exist_ok=True)
        self.w("bin/resume/content.py", 'EDU = dict(sub="Bachelor of Science in Mathematical Finance  |  GPA: 3.9 / 4.0")\n'
                                        'HSF_MASTER = dict(sub="Co-Vice President; Senior Equity Research Analyst (Industrials)")\n')
        self.w("bin/career/send_day.py", "print('pinned')\n")
        self.w("os/forge/st-autosend/MANIFEST.json", json.dumps({"digest": "x", "files": {
            "bin/career/send_day.py": hashlib.sha256(b"print('pinned')\n").hexdigest()}}))
        self.state = self.tmp / "state"
        self.ap = self.tmp / "ap"
        self.ap.mkdir()

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def w(self, r, text, crlf=False):
        p = self.repo / r
        p.parent.mkdir(parents=True, exist_ok=True)
        b = text.encode("utf-8")
        p.write_bytes(b.replace(b"\n", b"\r\n") if crlf else b)
        return p

    def ctx(self, now=NOW, procs=(), ram=4000, resume_dirs=None, dry=False):
        return H.Ctx(repo=self.repo, now=now, state=self.state, resume_dirs=resume_dirs or {},
                     autopilot_state=self.ap, procs=set(procs), ram=ram, dry=dry)

    def ratify_all_auto(self):
        p = self.repo / "os/career/heal/policy.json"
        pol = json.loads(p.read_text(encoding="utf-8"))
        pol["ratified_by_kenneth"] = True
        for h in pol["healers"].values():
            h["mode"] = "auto"
        p.write_text(json.dumps(pol), encoding="utf-8")


class Walls(Base):
    def test_policy_gate(self):
        pol = {"ratified_by_kenneth": False, "healers": {"memory-lf": {"mode": "auto"}}}
        self.assertEqual(H.effective_mode(pol, "memory-lf"), "propose")
        pol["ratified_by_kenneth"] = True
        self.assertEqual(H.effective_mode(pol, "memory-lf"), "auto")
        pol["healers"]["sender-pin"] = {"mode": "auto"}
        self.assertEqual(H.effective_mode(pol, "sender-pin"), "propose")  # never auto, whatever policy says
        pol["healers"]["tests"] = {"mode": "off"}
        self.assertEqual(H.effective_mode(pol, "tests"), "off")

    def test_live_policy_shape(self):
        pol = json.loads((HERE / "policy.json").read_text(encoding="utf-8"))
        if pol["ratified_by_kenneth"] is True:
            self.assertTrue(pol.get("ratified_note"))        # a ratification always records his words
        for name, _fn in H.HEALERS:
            self.assertIn(name, pol["healers"])
            if name not in H.AUTO_ELIGIBLE:
                self.assertNotEqual(H.effective_mode(pol, name), "auto", name)

    def test_cmd_allowlist(self):
        ok = [["py", "-3", "bin/resume/fit_one.py", "markets"],
              ["py", "-3", "bin/network/mark_sent.py", "bryan-li", "--date", "2026-11-21", "--mailbox", "outlook"],
              ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", "bin/career/common-ground-run.ps1", "-Tracker"]]
        bad = [["py", "-3", "bin/career/send_day.py"],
               ["py", "-3", "bin/network/mark_sent.py", "x", "--date", "2026-11-21", "--mailbox", "gmail"],
               ["py", "-3", "bin/resume/fit_one.py", "markets;", "calc"],
               ["powershell", "-Command", "Remove-Item", "x"],
               ["py", "-3", "os/forge/st-autosend/run.py", "send"]]
        for a in ok:
            self.assertTrue(H.cmd_allowed(a), a)
        for a in bad:
            self.assertFalse(H.cmd_allowed(a), a)

    def test_write_walls(self):
        c = self.ctx(resume_dirs={"standing": self.tmp / "res"})
        (self.tmp / "res").mkdir()
        for path, kind in (("compass.md", "edit_line"), ("os/forge/x.py", "edit_line"), ("bin/career/send_day.py", "edit_line"),
                           ("os/career/heal/policy.json", "replace"), ("os/career/heal/heal.py", "edits"),
                           ("os/career/outreach/gate.py", "edits"), ("areas/career/roles/x.md", "delete"),
                           (str(self.tmp / "res" / "Lionel, Kenneth Resume - S&T.pdf"), "delete")):
            with self.assertRaises(H.Refused, msg=path):
                H._check_write(c, path, kind)
        H._check_write(c, "areas/career/roles/x.md", "edit_line")
        H._check_write(c, "bin/career/send_day.py", "restore")
        H._check_write(c, str(self.tmp / "res" / "_fit-0a1b2c.docx"), "delete")

    def test_report_tickets_cannot_be_applied(self):
        st, _ = H.apply_fix(self.ctx(), {"id": "x", "kind": "report", "fix": None, "owner": "ANVIL"})
        self.assertEqual(st, "refused")

    def test_unlisted_command_refused_even_if_ticket_says_so(self):
        t = {"id": "x-000000", "kind": "cmd", "fix": {"argv": ["py", "-3", "bin/career/send_day.py"]}}
        self.assertEqual(H.apply_fix(self.ctx(), t)[0], "refused")

    def test_fix_script_never_sends(self):
        src = (HERE / "shu_draft_fix.ps1").read_text(encoding="ascii")
        code = "\n".join(ln for ln in src.splitlines() if not ln.lstrip().startswith("#"))
        self.assertNotRegex(code, r"(?i)\.Send\s*\(|\.Send\b(?!er)")
        self.assertIn("GetDefaultFolder(4)", code)       # the Outbox check
        self.assertIn("Items.Count -eq 0", code)          # sync only on an empty Outbox
        self.assertIn("refused: not in Drafts", code)
        for f in ("shu_drafts_check.ps1", "shu_draft_fix.ps1", "run-heal.ps1", "install-heal-cron.ps1", "heal-agent.ps1"):
            (HERE / f).read_text(encoding="ascii")        # ASCII only (the .ps1 BOM trap)


class Healers(Base):
    def test_memory_lf(self):
        self.w("os/career/MEMORY.md", "# m\n- a\n", crlf=True)
        c = self.ctx()
        st, found = H.h_memory_lf(c)
        self.assertEqual(len(found), 1)
        t = dict(found[0], id="ml-000000")
        self.assertEqual(H.apply_fix(c, t)[0], "applied")
        self.assertNotIn(b"\r\n", (self.repo / "os/career/MEMORY.md").read_bytes())
        self.assertTrue(list(self.state.rglob("MEMORY.md")))  # backed up

    def test_packet_facts(self):
        self.w("areas/career/roles/acme.md", "---\nstatus: open\n---\n"
               "Letter: I study Mathematical Finance at Seton Hall with a 3.8 GPA.\n"
               "Eligibility: minimum GPA of 3.8 required.\n"
               "- 2026-11-04 OUTCRY: GPA set to 3.8 on Kenneth's word.\n"
               "Form answer: GPA: 3.8 / 4.0\n"
               "Hook: I produce healthcare-sector equity research for the Hall Street Fund.\n")
        self.w("areas/career/roles/old.md", "---\nstatus: closed\n---\nGPA: 3.8 / 4.0\n")
        self.w("areas/career/drafts/acme.md", "Expected GPA: 3.8\n")
        st, found = H.h_packet_facts(self.ctx())
        news = sorted(f["fix"]["new_line"] for f in found)
        self.assertEqual(news, ["Form answer: GPA: 3.9 / 4.0", "GPA: 3.9",
                                "Hook: I produce industrials equity research for the Hall Street Fund.",
                                "Letter: I study Mathematical Finance at Seton Hall with a 3.9 GPA."])

    def test_packet_facts_skip_bands_and_ranges(self):
        # The first live scan (2026-11-21) flagged three form-band rows; none is a claim about Kenneth.
        self.w("areas/career/roles/bw.md", "---\nstatus: open\n---\n"
               "| GPA band | **3.7-4.0**. The page prints \"GPA: 3.9 / 4.0\". |\n"
               "| GPA | **3.7-3.9** | The form's bands are 4.0 and above / 3.7-3.9 / 3.0-3.6. |\n"
               "Select GPA range 3.8 to 4.0\n")
        self.assertEqual(H.h_packet_facts(self.ctx())[1], [])

    def test_suite_argv(self):
        self.w("bin/career/test_a.py", "FAILS = []\nimport sys\n")
        self.w("os/career/x/test_b.py", "import unittest\n")
        self.assertEqual(H.suite_argv(self.ctx(), "bin/career/test_a.py")[1:], ["bin/career/test_a.py"])
        self.assertIn("pytest", H.suite_argv(self.ctx(), "os/career/x/test_b.py"))

    def test_packet_fix_applies_and_verifies(self):
        self.w("areas/career/roles/acme.md", "---\nstatus: watch\n---\nForm answer: GPA: 3.8 / 4.0\n")
        self.ratify_all_auto()
        c = self.ctx()
        T = {}
        H.scan(c, T, only={"packet-facts"})
        (i,) = list(T)
        st, note = H.do_apply(c, T, i, "test")
        self.assertEqual(st, "applied", note)
        self.assertEqual(T[i]["status"], "resolved")
        self.assertIn("GPA: 3.9 / 4.0", (self.repo / "areas/career/roles/acme.md").read_text(encoding="utf-8"))

    def test_stale_dates_mwf(self):
        self.w("areas/network/outbox/2026-10-28-pack/drafts.json", json.dumps([
            {"id": "jo", "to": "jo@x.com", "body": "Could we talk Monday (11/2), Wednesday (11/4) or Friday (11/6)?"},
            {"id": "al", "to": "al@x.com", "body": "Free on 11/9 at noon?"},
            {"id": "ok", "to": "ok@x.com", "body": "Any Monday, Wednesday or Friday works."}]))
        self.w("areas/network/contacts/ok.md", "---\nstatus: cold\n---\n")
        st, found = H.h_stale_dates(self.ctx())
        by = {f["key"].split(":")[-1]: f for f in found}
        self.assertEqual(set(by), {"jo", "al"})
        self.assertEqual(by["jo"]["fix"]["new"], "Monday (11/23), Wednesday (11/25) or Friday (11/27)")
        self.assertEqual(by["al"]["kind"], "report")

    def test_stale_dates_skip_sent(self):
        self.w("areas/network/outbox/2026-10-28-pack/drafts.json", json.dumps([
            {"id": "jo", "to": "jo@x.com", "body": "Monday (11/2), Wednesday (11/4) or Friday (11/6)"}]))
        self.w("areas/network/contacts/jo.md", "---\nstatus: cold\nlast_touch: 2026-10-30\n---\n")
        self.assertEqual(H.h_stale_dates(self.ctx())[1], [])

    def test_sent_reconcile(self):
        self.w("areas/network/contacts/bryan-li.md", "---\nemail: lib@berkeley.edu\nfirst_touch: \"\"\n---\n")
        self.w("areas/network/contacts/nyl.md", "---\ninbox: \"ta@nyl.com\"\nfirst_touch: \"\"\n---\n")
        self.w("areas/network/contacts/old.md", "---\nemail: old@x.com\nfirst_touch: 2026-10-01\nlast_touch: 2026-10-01\n---\n")
        self.w("areas/network/outbox/2026-11-20-shu-inboxes/drafts.json", json.dumps([
            {"id": "bryan-li", "to": "lib@berkeley.edu", "body": "hi"}]))
        (self.ap / "shu-sent.json").write_text(json.dumps({"exported": "2026-11-21", "last_sent": {
            "lib@berkeley.edu": "2026-11-21", "ta@nyl.com": "2026-11-21", "old@x.com": "2026-11-20",
            "stranger@x.com": "2026-11-21", "ancient@x.com": "2026-01-01"}}), encoding="utf-8")
        st, found = H.h_sent_reconcile(self.ctx())
        by = {f["key"].split("|")[0]: f for f in found}
        self.assertEqual(set(by), {"bryan-li", "nyl", "old"})
        self.assertEqual(by["bryan-li"]["fix"]["argv"],
                         ["py", "-3", "bin/network/mark_sent.py", "bryan-li", "--date", "2026-11-21", "--mailbox", "outlook"])
        self.assertTrue(by["bryan-li"]["auto_ok"])            # we drafted it, he sent it
        self.assertFalse(by["nyl"]["auto_ok"])                # no draft on disk: he decides
        self.assertIn("--reengage", by["old"]["fix"]["argv"])
        self.assertFalse(by["old"]["auto_ok"])
        for f in found:
            self.assertTrue(H.cmd_allowed(f["fix"]["argv"]), f["fix"]["argv"])

    def test_sent_reconcile_needs_todays_dump(self):
        (self.ap / "shu-sent.json").write_text(json.dumps({"exported": "2026-11-19", "last_sent": {}}), encoding="utf-8")
        st, found = H.h_sent_reconcile(self.ctx())
        self.assertTrue(st.startswith("skipped"))

    def test_tracker_missed(self):
        self.w("os/career/common-ground/runs.log", "2026-11-20 12:42  tracker rebuild: wrote X\n")
        st, found = H.h_tracker_missed(self.ctx())
        self.assertEqual(len(found), 1)
        self.assertTrue(H.cmd_allowed(found[0]["fix"]["argv"]))
        self.assertEqual(H.h_tracker_missed(self.ctx(now=NOW.replace(hour=8)))[1], [])
        self.w("os/career/common-ground/runs.log", "2026-11-21 09:50  tracker rebuild START\n")
        self.assertEqual(H.h_tracker_missed(self.ctx())[1], [])          # still running
        self.w("os/career/common-ground/runs.log", "2026-11-21 07:31  tracker rebuild START\n")
        self.assertIn("never logged", H.h_tracker_missed(self.ctx())[1][0]["title"])  # killed

    def test_stale_temp(self):
        res = self.tmp / "res"
        res.mkdir()
        f = res / "_fit-0a1b2c3d4e5f.docx"
        f.write_bytes(b"x")
        old = (NOW - dt.timedelta(days=3)).timestamp()
        os.utime(f, (old, old))
        st, found = H.h_stale_temp(self.ctx(resume_dirs={"standing": res}))
        self.assertEqual(len(found), 1)
        self.assertEqual(H.h_stale_temp(self.ctx(resume_dirs={"standing": res}, procs={"WINWORD.EXE"}))[1], [])
        c = self.ctx(resume_dirs={"standing": res})
        self.assertEqual(H.apply_fix(c, dict(found[0], id="st-000000"))[0], "applied")
        self.assertFalse(f.exists())

    def test_sender_pin_restore(self):
        import subprocess
        subprocess.run(["git", "init", "-q", str(self.repo)], check=True)
        subprocess.run(["git", "-C", str(self.repo), "add", "bin/career/send_day.py"], check=True)
        subprocess.run(["git", "-C", str(self.repo), "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "pin"],
                       check=True)
        self.w("bin/career/send_day.py", "print('edited')\n")
        c = self.ctx()
        st, found = H.h_sender_pin(c)
        self.assertEqual(len(found), 1)
        self.assertEqual(found[0]["kind"], "restore")
        self.assertFalse(found[0]["auto_ok"])
        self.assertEqual(H.apply_fix(c, dict(found[0], id="sp-000000"))[0], "applied")
        self.assertEqual((self.repo / "bin/career/send_day.py").read_bytes(), b"print('pinned')\n")


class Lifecycle(Base):
    def test_resolve_reject_recur(self):
        self.w("os/career/MEMORY.md", "a\n", crlf=True)
        c = self.ctx()
        T = {}
        H.scan(c, T, only={"memory-lf"})
        (i,) = list(T)
        self.assertEqual(T[i]["status"], "open")
        self.w("os/career/MEMORY.md", "a\n")
        H.scan(c, T, only={"memory-lf"})
        self.assertEqual(T[i]["status"], "resolved")
        self.w("os/career/MEMORY.md", "a\n", crlf=True)
        H.scan(c, T, only={"memory-lf"})
        self.assertEqual(T[i]["status"], "open")
        self.assertIn("recurred", T[i]["note"])
        T[i]["status"] = "rejected"
        H.scan(c, T, only={"memory-lf"})
        self.assertEqual(T[i]["status"], "rejected")

    def test_auto_pass_only_when_ratified(self):
        self.w("os/career/MEMORY.md", "a\n", crlf=True)
        c = self.ctx()
        T = {}
        H.scan(c, T, only={"memory-lf"})
        self.assertEqual(H.auto_pass(c, T), [])               # shipped policy: not ratified
        self.ratify_all_auto()
        c = self.ctx()
        done = H.auto_pass(c, T)
        self.assertEqual([d[1] for d in done], ["applied"])
        self.assertNotIn(b"\r\n", (self.repo / "os/career/MEMORY.md").read_bytes())

    def test_dry_run_changes_nothing(self):
        self.w("os/career/MEMORY.md", "a\n", crlf=True)
        self.ratify_all_auto()
        c = self.ctx(dry=True)
        T = {}
        H.scan(c, T, only={"memory-lf"})
        done = H.auto_pass(c, T)
        self.assertEqual(done[0][1], "would-apply")
        self.assertIn(b"\r\n", (self.repo / "os/career/MEMORY.md").read_bytes())

    def test_edits_revert_on_red(self):
        self.w("bin/career/thing.py", "X = 1\n")
        self.w("os/career/heal/patches/te-abcdef.json", json.dumps(
            {"ticket": "te-abcdef", "edits": [{"path": "bin/career/thing.py", "old": "X = 1", "new": "X = 2"}]}))
        t = {"id": "lr-000000", "kind": "edits", "healer": "llm-repair",
             "fix": {"edits_file": "os/career/heal/patches/te-abcdef.json", "verify": "bin/career/test_thing.py"}}
        red = lambda a, to: types.SimpleNamespace(returncode=1, stdout="F", stderr="")
        self.assertEqual(H.apply_fix(self.ctx(), t, runner=red)[0], "failed")
        self.assertEqual((self.repo / "bin/career/thing.py").read_text(), "X = 1\n")
        green = lambda a, to: types.SimpleNamespace(returncode=0, stdout=".", stderr="")
        self.assertEqual(H.apply_fix(self.ctx(), t, runner=green)[0], "applied")
        self.assertEqual((self.repo / "bin/career/thing.py").read_text(), "X = 2\n")

    def test_edits_refuse_pinned_and_outreach(self):
        self.w("os/career/heal/patches/te-abcdef.json", json.dumps(
            {"edits": [{"path": "bin/career/send_day.py", "old": "print", "new": "x"}]}))
        t = {"id": "lr-000001", "kind": "edits", "fix": {"edits_file": "os/career/heal/patches/te-abcdef.json"}}
        self.assertEqual(H.apply_fix(self.ctx(), t)[0], "refused")


if __name__ == "__main__":
    unittest.main()
