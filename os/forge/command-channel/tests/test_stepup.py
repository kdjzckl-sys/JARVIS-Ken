"""stepup.py: the single-use TOTP counter shared with the Teams front door (ultron P1-1).

The compatibility tests import the REAL os/forge/teams-front-door/src/teams_channel.py
read-only (it is pinned SHIP; nothing here edits it) and drive its TotpGate against
the same state file stepup.py uses."""
from __future__ import annotations

import datetime as dt
import importlib
import json
import os
import sys
import threading
import types
import unittest
from pathlib import Path

from _util import HERE, KEY, OTHER_SEED, SEED, T0, StateTest, code_at
from command_channel import stepup

TFD_SRC = HERE.parent.parent / "teams-front-door" / "src"


def load_teams_channel():
    """Import teams_channel.py under a private package name so its relative
    import of botframework_auth works and nothing named `src` leaks."""
    if not (TFD_SRC / "teams_channel.py").is_file():
        return None, "teams_channel.py not found"
    name = "_cc_test_tfd"
    if name not in sys.modules:
        pkg = types.ModuleType(name)
        pkg.__path__ = [str(TFD_SRC)]
        sys.modules[name] = pkg
    try:
        return importlib.import_module(name + ".teams_channel"), ""
    except Exception as exc:                                  # pragma: no cover - environment
        return None, f"{type(exc).__name__}: {exc}"


TC, TC_WHY = load_teams_channel()


class TestStepUpCore(StateTest):
    def path(self) -> Path:
        return Path(os.environ[stepup.STATE_ENV])

    def test_spend_once_then_replay(self):
        t = T0.timestamp()
        code = code_at(T0)
        step = stepup.verify_and_spend(code, now=t)
        self.assertEqual(step, int(t // 30))
        self.assertEqual(self.totp_state()["last_counter"], step)
        with self.assertRaises(stepup.StepUpRefused) as cm:
            stepup.verify_and_spend(code, now=t)
        self.assertEqual(cm.exception.outcome, "replay")

    def test_older_step_refused_after_newer_spent(self):
        later = T0 + dt.timedelta(seconds=60)
        stepup.verify_and_spend(code_at(later), now=later.timestamp())
        with self.assertRaises(stepup.StepUpRefused) as cm:
            stepup.verify_and_spend(code_at(T0), now=T0.timestamp() + 30)     # in skew, but older
        self.assertIn(cm.exception.outcome, ("replay", "bad_code"))

    def test_skew_is_one_step_each_way(self):
        t = T0.timestamp()
        stepup.verify_and_spend(code_at(T0 - dt.timedelta(seconds=30)), now=t)
        with self.assertRaises(stepup.StepUpRefused) as cm:
            stepup.verify_and_spend(code_at(T0 + dt.timedelta(seconds=90)), now=t)
        self.assertEqual(cm.exception.outcome, "bad_code")

    def test_no_seed_fails_closed_and_is_not_counted(self):
        os.environ.pop(stepup.SEED_ENV)
        stepup.forget_key()
        with self.assertRaises(stepup.StepUpRefused) as cm:
            stepup.verify_and_spend(code_at(T0), now=T0.timestamp())
        self.assertEqual(cm.exception.outcome, "no_seed")
        self.assertFalse(self.path().exists())

    def test_short_or_garbage_seed_is_no_seed(self):
        for bad in ("", "not base32 !!", "MFRGG==="):          # last: 3 bytes, under the 16-byte floor
            self.assertIsNone(stepup.decode_seed(bad))
        self.assertEqual(stepup.decode_seed(SEED.lower().replace("A", "a-")), KEY)

    def test_key_is_cached_so_a_later_env_pop_does_not_unseed(self):
        self.assertEqual(stepup.load_key(), KEY)
        os.environ.pop(stepup.SEED_ENV)
        self.assertEqual(stepup.load_key(), KEY)

    def test_corrupt_or_malformed_state_fails_closed(self):
        self.path().parent.mkdir(parents=True, exist_ok=True)
        for raw in (b"{not json", json.dumps({"last_counter": "5", "locked_day": "", "locked_count": 0}).encode(),
                    json.dumps({"last_counter": 5, "locked_day": "", "locked_count": -1}).encode()):
            self.path().write_bytes(raw)
            with self.assertRaises(stepup.StepUpRefused) as cm:
                stepup.verify_and_spend(code_at(T0), now=T0.timestamp())
            self.assertEqual(cm.exception.outcome, "state_error")

    def test_unknown_keys_preserved(self):
        self.path().parent.mkdir(parents=True, exist_ok=True)
        self.path().write_text(json.dumps({"last_counter": -1, "locked_day": "", "locked_count": 0,
                                           "teams_extra": 7}), "utf-8")
        stepup.verify_and_spend(code_at(T0), now=T0.timestamp())
        self.assertEqual(self.totp_state()["teams_extra"], 7)

    def test_concurrent_spends_of_one_code_exactly_one_wins(self):
        # Widen the read-modify-write window: without the file lock every thread
        # reads last_counter -1 and all of them "win".
        import time
        from unittest import mock
        real_load = stepup._load

        def slow_load(p):
            st = real_load(p)
            time.sleep(0.05)
            return st
        patcher = mock.patch.object(stepup, "_load", slow_load)
        patcher.start()
        self.addCleanup(patcher.stop)
        code, t = code_at(T0), T0.timestamp()
        wins, refusals = [], []

        def go():
            try:
                wins.append(stepup.verify_and_spend(code, now=t))
            except stepup.StepUpRefused as exc:
                refusals.append(exc.outcome)
        ts = [threading.Thread(target=go) for _ in range(8)]
        for th in ts:
            th.start()
        for th in ts:
            th.join()
        self.assertEqual(len(wins), 1)
        self.assertEqual(refusals, ["replay"] * 7)

    def test_evidence_binds_purpose_fields_and_key(self):
        f = {"id": "ap-1", "totp_step": 5}
        mac = stepup.evidence(KEY, "approval", f)
        self.assertTrue(stepup.evidence_ok(KEY, "approval", f, mac))
        self.assertFalse(stepup.evidence_ok(KEY, "kill-clear", f, mac))
        self.assertFalse(stepup.evidence_ok(KEY, "approval", {**f, "totp_step": 6}, mac))
        other = stepup.decode_seed(OTHER_SEED)
        self.assertFalse(stepup.evidence_ok(other, "approval", f, mac))
        self.assertFalse(stepup.evidence_ok(None, "approval", f, mac))
        self.assertFalse(stepup.evidence_ok(KEY, "approval", f, mac[:63]))


@unittest.skipIf(TC is None, f"teams_channel.py not importable: {TC_WHY}")
class TestSharedWithTeamsTotpGate(StateTest):
    """One seed, one counter file, both directions."""

    def gate(self, now: dt.datetime):
        return TC.TotpGate(TC.decode_totp_seed(SEED), Path(os.environ[stepup.STATE_ENV]), lambda: now.timestamp())

    def test_same_constants_seed_env_and_default_path(self):
        self.assertEqual(stepup.SEED_ENV, TC.TOTP_SEED_ENV)
        self.assertEqual((stepup.STEP_S, stepup.DIGITS, stepup.SKEW_STEPS, stepup.MIN_KEY_BYTES),
                         (TC.TOTP_STEP_S, TC.TOTP_DIGITS, TC.TOTP_SKEW_STEPS, TC.TOTP_MIN_KEY_BYTES))
        self.assertEqual((stepup.ALERT_AT, stepup.HARD_LOCK_AT), (TC.TOTP_ALERT_AT, TC.TOTP_HARD_LOCK_AT))
        self.assertEqual(stepup.STATE_FILENAME, TC.TOTP_STATE_FILENAME)
        os.environ.pop(stepup.STATE_ENV)
        self.assertEqual(stepup.state_path(), TC.default_totp_state_path())

    def test_same_seed_decode_codes_and_et_day(self):
        for s in (SEED, SEED.lower(), " ".join(SEED[i:i + 4] for i in range(0, len(SEED), 4)), "", "abc!", OTHER_SEED):
            self.assertEqual(stepup.decode_seed(s), TC.decode_totp_seed(s), s)
        for ctr in (0, 1, 59, 10 ** 6, int(T0.timestamp() // 30)):
            self.assertEqual(stepup.totp_code(KEY, ctr), TC.totp_code(KEY, ctr))
        for t in (dt.datetime(2026, 3, 8, 6, 59, tzinfo=dt.timezone.utc), dt.datetime(2026, 3, 8, 7, 0, tzinfo=dt.timezone.utc),
                  dt.datetime(2026, 11, 1, 5, 59, tzinfo=dt.timezone.utc), dt.datetime(2026, 11, 1, 6, 0, tzinfo=dt.timezone.utc),
                  dt.datetime(2026, 10, 22, 3, 30, tzinfo=dt.timezone.utc)):
            self.assertEqual(stepup.eastern_date(t.timestamp()), TC._us_eastern_date(t.timestamp()))

    def test_code_that_unlocked_teams_cannot_approve(self):
        code = code_at(T0)
        _, outcome = self.gate(T0).check(code)
        self.assertEqual(outcome, "unlocked")
        with self.assertRaises(stepup.StepUpRefused) as cm:
            stepup.verify_and_spend(code, now=T0.timestamp())
        self.assertEqual(cm.exception.outcome, "replay")

    def test_code_spent_on_an_approval_cannot_unlock_teams(self):
        t1 = T0 + dt.timedelta(seconds=30)
        code = code_at(t1)
        stepup.verify_and_spend(code, now=t1.timestamp())
        text, outcome = self.gate(t1).check(code)
        self.assertEqual((text, outcome), (None, "replay"))
        later = t1 + dt.timedelta(seconds=30)
        self.assertEqual(self.gate(later).check(code_at(later))[1], "unlocked")    # the next step still works

    def test_locked_tally_is_shared(self):
        for _ in range(stepup.HARD_LOCK_AT):
            with self.assertRaises(stepup.StepUpRefused):
                stepup.verify_and_spend("000000" if code_at(T0) != "000000" else "111111", now=T0.timestamp())
        self.assertEqual(self.totp_state()["locked_count"], stepup.HARD_LOCK_AT)
        later = T0 + dt.timedelta(seconds=60)
        self.assertEqual(self.gate(later).check(code_at(later))[1], "hard_locked")

    def test_each_side_reads_the_others_state_file(self):
        stepup.verify_and_spend(code_at(T0), now=T0.timestamp())
        t1 = T0 + dt.timedelta(seconds=30)
        self.assertEqual(self.gate(t1).check(code_at(t1))[1], "unlocked")
        t2 = T0 + dt.timedelta(seconds=60)
        self.assertEqual(stepup.verify_and_spend(code_at(t2), now=t2.timestamp()), int(t2.timestamp() // 30))
        st = self.totp_state()
        self.assertEqual(sorted(st), ["last_counter", "locked_count", "locked_day"])


if __name__ == "__main__":
    unittest.main()
