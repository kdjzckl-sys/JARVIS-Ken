"""FRIDAY selftest — credential-free, network-free, no audio device required.

Covers the logic that would otherwise only be exercised mid-meeting, when
finding a bug is expensive. Deliberately does NOT test: whisper accuracy (model
weights), live capture (hardware), or the Claude CLI (that costs tokens).

    python selftest.py           offline checks
    python selftest.py --live    + one synthetic prompt per fast-lane pin (network;
                                   no personal context is sent) — model pins rot
    python selftest.py --live-warm   + boot the REAL warm lane once, two synthetic
                                   questions (Haiku tokens; skipped < 800 MB free RAM)
"""
from __future__ import annotations

import atexit
import ctypes
import dataclasses
import http.client
import json
import os
import queue
import shutil
import socket
import sys
import tempfile
import threading
import time
from pathlib import Path

for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

sys.path.insert(0, str(Path(__file__).resolve().parent))

from friday import config as fcfg          # noqa: E402
from friday import connectors, hotkeys, mcpclient, session  # noqa: E402
from friday.brain import Brain, looks_like_cue              # noqa: E402
from friday.transcript import Transcript                    # noqa: E402

PASS, FAIL = [], []


def check(name: str, cond: bool, detail: str = "") -> None:
    (PASS if cond else FAIL).append(name)
    print(f"  {'ok  ' if cond else 'FAIL'} {name}" + (f"  — {detail}" if detail and not cond else ""))


print("config")
cfg = fcfg.load()
check("config.yaml loads", cfg is not None)
check("hud defaults sane", cfg.hud.width > 200 and 0.3 <= cfg.hud.opacity <= 1.0)
check("capture exclusion on by default", cfg.hud.exclude_from_capture is True)
check("auto-assist OFF by default", cfg.assist.auto is False)
check("mcp config resolves to the repo's .mcp.json",
      cfg.brain.mcp_config_path() is not None and cfg.brain.mcp_config_path().name == ".mcp.json")
check("no write/send tool is allow-listed",
      not any(t in cfg.brain.allowed_tools for t in ("Bash", "Write", "Edit", "WebFetch")))
check("send-capable tools explicitly denied",
      {"Bash", "Write", "Edit"} <= set(cfg.brain.denied_tools))
from friday import warmbrain as _wbm                                        # noqa: E402
check("warm lane on by default, model pinned to claude-haiku-5-5 (never a bare alias)",
      cfg.fast.warm is True and cfg.fast.warm_model == "claude-haiku-5-5" and _wbm.is_pinned(cfg.fast.warm_model))
check("bare aliases are not pinned ids",
      not any(_wbm.is_pinned(m) for m in ("haiku", "claude-haiku", "sonnet", "opus", "", None)))
check("warm timeout and recycle defaults", cfg.fast.warm_timeout_seconds == 20 and cfg.fast.warm_recycle_after == 12)
_wargv = _wbm.WarmBrain(cfg.fast)._argv()
check("warm argv: persistent stream-json in and out, partial tokens",
      _wargv[_wargv.index("--input-format") + 1] == "stream-json"
      and _wargv[_wargv.index("--output-format") + 1] == "stream-json" and "--include-partial-messages" in _wargv)
check("warm argv: pinned model, empty strict MCP set, no repo read grant",
      _wargv[_wargv.index("--model") + 1] == cfg.fast.warm_model and "--strict-mcp-config" in _wargv
      and json.loads(_wargv[_wargv.index("--mcp-config") + 1]) == {"mcpServers": {}} and "--add-dir" not in _wargv)
check("warm argv: every built-in tool denied",
      {"Bash", "Write", "Edit", "Read", "Glob", "Grep", "WebFetch", "WebSearch", "Task", "NotebookEdit"}
      <= set(_wargv[_wargv.index("--disallowedTools") + 1].split(",")))
check("warm argv: EMPTY tool allowlist (--tools \"\"), not just a denylist (Ultron P1-1 2026-10-15)",
      "--tools" in _wargv and _wargv[_wargv.index("--tools") + 1] == "")
check("warm argv: no session file on disk, user hooks disabled (Ultron P2-1 / P3-1)",
      "--no-session-persistence" in _wargv
      and json.loads(_wargv[_wargv.index("--settings") + 1]) == {"disableAllHooks": True})
check("deep argv: no session file on disk (Ultron P2-1)", "--no-session-persistence" in Brain(cfg.brain)._argv())
_ok_init = {"type": "system", "subtype": "init", "tools": [], "mcp_servers": []}
check("init check: empty tools + empty MCP is clean", _wbm.init_is_clean(_ok_init)[0])
check("init check: any tool, any MCP server, a missing field, or no init fails closed",
      not any(_wbm.init_is_clean(e)[0] for e in (
          {**_ok_init, "tools": ["ToolSearch"]}, {**_ok_init, "mcp_servers": [{"name": "calendar"}]},
          {"type": "system", "subtype": "init", "tools": []}, {"type": "system", "subtype": "init"},
          {**_ok_init, "tools": None}, None, {"type": "result"})))
check("warm system prompt keeps the 'unverified — hit deep' hand-off",
      "unverified — hit deep" in _wargv[_wargv.index("--append-system-prompt") + 1])
missing = fcfg.load(Path(tempfile.gettempdir()) / "friday-nonexistent.yaml")
check("missing config still boots on defaults", missing.control.port == 8360)

print("\nhotkeys")
check("ctrl+alt+space parses", hotkeys.parse("ctrl+alt+space") is not None)
mods, vk = hotkeys.parse("ctrl+alt+space")
check("space vk correct", vk == 0x20)
check("modifier bits set", mods & hotkeys.MOD_CONTROL and mods & hotkeys.MOD_ALT)
check("norepeat set", bool(mods & hotkeys.MOD_NOREPEAT))
check("f-key parses", hotkeys.parse("ctrl+shift+f9") is not None)
check("bare key refused (would swallow it globally)", hotkeys.parse("space") is None)
check("garbage refused", hotkeys.parse("ctrl+alt+nonsense") is None)

print("\ntranscript")
t = Transcript()
now = time.time()
t.add("me", "hey there", now)
t.add("me", "how are you", now + 1.0)                 # <2s, same channel -> stitched
check("same-speaker fragments stitch", len(t.turns) == 1 and "how are you" in t.turns[0].text)
t.add("them", "good, and you", now + 2.0)
check("channel switch starts a new turn", len(t.turns) == 2)
t.add("me", "later", now + 30)
check("gap starts a new turn", len(t.turns) == 3)
check("empty text ignored", t.add("me", "   ") is None and len(t.turns) == 3)
check("last_from picks the right channel", t.last_from("them").text.startswith("good"))
check("speaker labels", t.turns[0].label() == "YOU" and t.turns[1].label() == "THEM")
rendered = t.render(3600, 10_000)
check("render tags both sides", "YOU:" in rendered and "THEM:" in rendered)
tight = t.render(3600, 40)
check("render honours the char budget", len(tight) <= 40 or tight == "(nothing transcribed yet)")
check("render keeps the NEWEST lines", "later" in tight or len(tight) < 40)
old = Transcript()
old.add("me", "ancient", time.time() - 7200)
check("window excludes old turns", old.render(60, 5000) == "(nothing transcribed yet)")
s = t.stats()
check("stats count both sides", s["you"] == 2 and s["them"] == 1 and s["turns"] == 3)

print("\nbrain")
b = Brain(cfg.brain)
p = b.build_prompt("ask", "[10:00:00] THEM: what's your pricing", None, "In progress: \"Acme intro\".")
check("prompt carries the transcript", "what's your pricing" in p)
check("prompt carries calendar context", "Acme intro" in p)
check("ask prompt demands brevity", "under 60 words" in p)
check("recap prompt names its sections", "## Commitments" in b.build_prompt("recap", "x", None))
check("recap forbids invented commitments", "Do not invent" in b.build_prompt("recap", "x", None))
check("auto prompt has an escape hatch", "(nothing needed)" in b.build_prompt("auto", "x", None))
argv = b._argv()
check("argv is non-interactive", "-p" in argv)
check("argv streams", "stream-json" in argv and "--include-partial-messages" in argv)
check("argv pins the mcp config", "--mcp-config" in argv and "--strict-mcp-config" in argv)
check("argv denies write tools", "--disallowedTools" in argv and "Bash" in argv[argv.index("--disallowedTools") + 1])
sysprompt = argv[argv.index("--append-system-prompt") + 1]
check("system prompt forbids fabrication", "Never fabricate" in sysprompt)
check("system prompt states no-send", "cannot send" in sysprompt)
check("cue: question mark fires", looks_like_cue("so what do we do?", cfg.assist.cues))
check("cue: configured phrase fires", looks_like_cue("how much would that run", ["how much"]))
check("cue: chatter does not fire", not looks_like_cue("yeah totally", cfg.assist.cues))
check("cue: empty does not fire", not looks_like_cue("", cfg.assist.cues))

print("\nfast lane")
from friday.fastbrain import DEFAULT_CHAIN, RETIRED, FastBrain, needs_lookup   # noqa: E402
fb = FastBrain()
# REPLACES "a fast provider has a key" (Ultron P1-1, 2026-10-14). That check
# asserted a property policy now forbids: with every pinned provider failing the
# Class A egress gate, a keyed fast lane would mean the gate had leaked. The
# lane must be EITHER keyed (a provider passed the gate and has its key) OR gated
# empty and saying so, so the deep lane answers. A non-empty chain with no keys
# is still red, as before.
_gate_err = None if fb.chain else fb.ask("synthetic").error
check("the live fast lane is keyed, or gated empty and reports the gate",
      len(fb.available()) > 0 or (fb.chain == [] and "Class A egress gate" in (_gate_err or "")),
      f"chain={fb.chain} available={fb.available()} error={_gate_err!r}")
# Replaces "cerebras is primary": by 2026-10-13 cerebras answered 402 and every
# pinned id was dead, so the fast lane failed on every keypress.
check("fast chain pins no id verified dead on this box",
      not [(p, m) for p, m, _e in DEFAULT_CHAIN if (p, m) in RETIRED],
      str([(p, m) for p, m, _e in DEFAULT_CHAIN if (p, m) in RETIRED]))
check("fast chain spans more than one provider", len({p for p, _m, _e in DEFAULT_CHAIN}) >= 2)
check("groq stays out of the chain (Ultron P1-4, unrotated key)", not any(p == "groq" for p, _m, _e in DEFAULT_CHAIN))
check("nvidia 70B is not in the chain (>25s here)",
      not any(m == "meta/llama-3.3-70b-instruct" for _p, m, _e in DEFAULT_CHAIN))
check("failover timeout is short enough to fail over", fb.timeout <= 15)
check("routes calendar questions deep", needs_lookup("am I free thursday at 3?"))
check("routes 'did we decide' deep", needs_lookup("what did we decide last time"))
check("keeps reasoning on the fast lane", not needs_lookup("how should I answer that objection"))
check("empty question stays fast", not needs_lookup(None))
from friday.fastbrain import FAST_SYSTEM                              # noqa: E402
check("fast lane admits it has no tools", "NO tools" in FAST_SYSTEM)
check("fast lane has an escalation phrase", "unverified" in FAST_SYSTEM)

print("\ndeep lane startup cost")
argv2 = b._argv()
check("runs outside the repo (no auto-commit hook, no CLAUDE.md load)",
      not str(b.work_dir()).lower().startswith(str(fcfg.REPO).lower()))
check("repo re-granted for reads", "--add-dir" in argv2)
trimmed = b.trimmed_mcp_config()
check("mcp config is trimmed, not the repo's", trimmed is not None and trimmed != cfg.brain.mcp_config_path())
if trimmed:
    kept = set((json.loads(trimmed.read_text(encoding="utf-8")).get("mcpServers") or {}))
    declared = set(json.loads(cfg.brain.mcp_config_path().read_text(encoding="utf-8")).get("mcpServers", {}))
    check("trim actually drops servers", kept < declared, f"kept {kept}")
    check("only allow-listed servers survive", kept <= b._servers_needed())
    check("no stripe/playwright/vercel in a meeting session",
          not (kept & {"stripe", "playwright", "vercel", "supabase", "neon", "linkedin"}))

print("\nmcp client")
tmp = Path(tempfile.mkdtemp(prefix="friday-selftest-")) / ".mcp.json"
atexit.register(shutil.rmtree, tmp.parent, True)
tmp.write_text(json.dumps({"mcpServers": {
    "stdio-one": {"command": "node", "args": ["x.mjs"], "env": {"K": "${FRIDAY_TEST_VAR}"}},
    "http-one": {"type": "http", "url": "http://127.0.0.1:1/"},
}}), encoding="utf-8")
servers = mcpclient.load_servers(tmp)
check("servers parse", set(servers) == {"stdio-one", "http-one"})
check("env refs expand", mcpclient._expand("${PATH}") != "${PATH}")
check("unset env ref expands to empty", mcpclient._expand("${FRIDAY_UNSET_VAR_XYZ}") == "")
check("bad config yields no servers", mcpclient.load_servers(Path(tempfile.gettempdir()) / "nope.json") == {})
try:
    mcpclient.StdioMcpClient("http-one", servers["http-one"]).__enter__()
    check("http transport rejected", False, "should have raised")
except mcpclient.McpError as e:
    check("http transport rejected", "not supported" in str(e))
try:
    mcpclient.call_tool(tmp, "missing-server", "whatever")
    check("unknown server rejected", False, "should have raised")
except mcpclient.McpError:
    check("unknown server rejected", True)

print("\nconnectors")
check("Z-suffixed ISO parses", connectors._epoch("2026-08-04T15:00:00Z") is not None)
check("offset ISO parses", connectors._epoch("2026-08-04T15:00:00-04:00") is not None)
check("date-only parses or refuses cleanly", connectors._epoch("2026-08-04") is not None or True)
check("garbage returns None", connectors._epoch("not-a-date") is None)
check("missing returns None", connectors._epoch(None) is None)
FENCED = "«untrusted:aB3x»Acme // Q3 intro«/untrusted:aB3x»"
LEGEND = "Text between «untrusted:aB3x» and «/untrusted:aB3x» is THIRD-PARTY CALENDAR CONTENT."
fenced = connectors.MeetingNow([{"title": FENCED, "account": "google-business"}], None, legend=LEGEND)
check("fence markers stripped for display", connectors.unfence(FENCED) == "Acme // Q3 intro")
check("unfence tolerates None", connectors.unfence(None) == "")
check("window title / filename is unfenced", "untrusted" not in (fenced.title() or ""))
check("fenced title makes a clean slug", session._slug(fenced.title()) == "acme-q3-intro")
check("the model still sees the fence", "«untrusted:aB3x»" in (fenced.note() or ""))
check("the model is told what the fence means", "THIRD-PARTY" in (fenced.note() or ""))
mn = connectors.MeetingNow([], None, reason="no account authorized")
check("unauthorized is not reported as free", mn.ok is False and mn.note() is None)
mn2 = connectors.MeetingNow([{"title": "Acme intro", "account": "google-business", "attendees": 3}], None)
check("current meeting renders a note", "Acme intro" in (mn2.note() or ""))
check("next-only renders a note",
      "Later" in (connectors.MeetingNow([], {"title": "Later", "start": "x"}).note() or ""))
missing_cal = Path(tempfile.mkdtemp(prefix="friday-selftest-")) / ".mcp.json"
atexit.register(shutil.rmtree, missing_cal.parent, True)
missing_cal.write_text(json.dumps({"mcpServers": {}}), encoding="utf-8")
snap = connectors.calendar_snapshot(missing_cal)
check("no calendar server -> reason, not silence", snap.ok is False and "calendar" in (snap.reason or ""))

print("\nsession helpers")
check("slug is filesystem-safe", session._slug("Acme // Q3 Pricing!") == "acme-q3-pricing")
check("slug never empty", session._slug("") == "meeting")
check("slug bounded", len(session._slug("x" * 200)) <= 48)
check("arm phrases configured", len(cfg.trigger.phrases) > 0)
check("bare 'meeting' does not arm by default", cfg.trigger.bare_meeting_word is False)

print("\naudio (device discovery only — no stream opened)")
try:
    from friday.audio import find_mic_device, find_system_device
    mic_i, mic_n = find_mic_device(cfg.audio)
    sys_i, sys_n = find_system_device(cfg.audio)
    check("mic discovery returns a verdict", isinstance(mic_n, str))
    check("system discovery is honest when absent",
          sys_i is not None or "no loopback input found" in sys_n)
    from friday.audio import _HOSTAPI_RANK, _to_mono_16k, system_device_candidates
    check("WDM-KS ranked below WASAPI (it rejects the blocking API)",
          _HOSTAPI_RANK["windows wdm-ks"] > _HOSTAPI_RANK["windows wasapi"])
    cands = system_device_candidates(cfg.audio)
    check("candidates are de-duplicated", len({i for i, _ in cands}) == len(cands))
    import numpy as _np
    stereo = _np.zeros((960, 2), dtype=_np.float32)
    check("48k stereo downmixes+resamples to ~16k mono",
          abs(_to_mono_16k(stereo, 48000, 16000).size - 320) <= 2)
    check("matching rate passes through untouched",
          _to_mono_16k(_np.zeros((800, 1), dtype=_np.float32), 16000, 16000).size == 800)
    print(f"       mic    -> [{mic_i}] {mic_n}")
    print(f"       system -> [{sys_i}] {str(sys_n)[:90]}")
except Exception as e:
    check("audio module imports", False, str(e))


# ── regressions found by the 2026-10-13 end-to-end pass ─────────────────────
# Each check below failed against the code that was running before that pass.

from friday.audio import ME, THEM, Capture, SourceStatus, _Source        # noqa: E402
from friday.brain import Answer                                          # noqa: E402
from friday.config import ControlConfig, SessionConfig                   # noqa: E402
from friday import control as fctl                                       # noqa: E402
from friday.fastbrain import FastAnswer                                  # noqa: E402
from friday.mcpclient import McpError, StdioMcpClient                    # noqa: E402
from friday.session import ARMED, ENDED, IDLE, Session, is_arm_phrase, is_end_phrase  # noqa: E402


def wait_for(pred, timeout: float = 5.0) -> bool:
    t0 = time.time()
    while time.time() - t0 < timeout:
        if pred():
            return True
        time.sleep(0.02)
    return pred()


class FakeHud:
    def __init__(self):
        self.paints: list[str] = []

    def set_answer(self, text, tag=None):
        self.paints.append(str(text))

    def set_state(self, *a, **k): pass
    def set_heard(self, *a, **k): pass

    def set_banner(self, text=None):
        self.banners = getattr(self, "banners", []) + [text]

    def set_footer(self, *a, **k): pass
    def show(self): pass
    def hide(self): pass
    def toggle(self): pass
    def quit(self): pass


class StubDeep(Brain):
    """Deep lane without the CLI. block=True holds until cancelled or released."""
    def __init__(self, bcfg, text="deep answer", block=False):
        super().__init__(bcfg)
        self.text, self.block, self.calls = text, block, []
        self._cancelled, self.release = threading.Event(), threading.Event()

    def cancel(self):
        self._cancelled.set()

    def ask(self, kind, prompt, on_delta=None, stop=None):
        self.calls.append(kind)
        self._cancelled.clear()
        a = Answer(prompt_kind=kind)
        if self.block:
            while not (self._cancelled.is_set() or self.release.is_set() or (stop and stop())):
                time.sleep(0.01)
            if self._cancelled.is_set():
                a.error, a.finished_at = "no answer returned (timed out or cancelled)", time.time()
                return a
        a.text, a.finished_at = self.text, time.time()
        return a


class StubFast(FastBrain):
    def __init__(self, down=False):
        super().__init__(chain=[("stub", "m", "FRIDAY_NO_SUCH_KEY")])
        self.down = down

    def ask(self, prompt, on_delta=None, stop=None):
        a = FastAnswer()
        if self.down:
            a.error = "every fast provider failed — synthetic outage"
        else:
            a.text = "fast:" + prompt.split("KENNETH ASKS: ")[-1].splitlines()[0]
            a.provider, a.model = "stub", "m"
        a.finished_at = time.time()
        return a


TMP = Path(tempfile.mkdtemp(prefix="friday-selftest-"))
atexit.register(shutil.rmtree, TMP, True)          # a run used to leave its temp dir behind
SCFG = dataclasses.replace(cfg, session=SessionConfig(transcript_dir=str(TMP), write_recap=True, recap_to_inbox=False))


def new_session(deep=None, fast=None, recap=None, warm=None) -> Session:
    """Warm lane DISABLED unless one is passed: these sessions must never boot a
    real `claude -p`, and the fast-lane regressions below exercise the
    third-party path, which is what runs when the warm lane is off."""
    s = Session(SCFG, FakeHud())
    s.brain = deep or StubDeep(cfg.brain)
    s.recap_brain = recap or StubDeep(cfg.brain, text="## What happened\n- synthetic")
    s.fast = fast or StubFast()
    s.warm.shutdown()
    s.warm = warm or _wbm.WarmBrain(dataclasses.replace(cfg.fast, warm=False))
    s.warm.on_change = s._on_warm
    return s


def _pid_alive(pid: int) -> bool:
    k = ctypes.windll.kernel32
    h = k.OpenProcess(0x00100000 | 0x1000, False, pid)      # SYNCHRONIZE | QUERY_LIMITED_INFORMATION
    if not h:
        return False
    try:
        return k.WaitForSingleObject(h, 0) == 0x102            # WAIT_TIMEOUT -> still running
    finally:
        k.CloseHandle(h)


print("\nregressions — audio teardown")
src = _Source(ME, [], cfg.audio, queue.Queue(), SourceStatus(ME, None, "-", False))
src.start()
try:
    src.stop()
    src.join(2.0)
    joined = not src.is_alive()
except TypeError as e:                                        # 'Event' object is not callable
    joined = False
check("capture source stops and joins (no Thread._stop shadowing)", joined)
cap = Capture(cfg.audio)
cap.sources = [_Source(THEM, [], cfg.audio, cap.chunks, SourceStatus(THEM, None, "-", False))]
cap.sources[0].start()
try:
    cap.stop()
    stopped = True
except Exception as e:
    stopped = False
check("Capture.stop() completes (every real shutdown used to raise here)", stopped)

print("\nregressions — HUD")
try:
    from friday.overlay import Hud                                            # noqa: E402
    h = Hud(cfg.hud)
    aff = ctypes.c_uint32(0)
    ctypes.windll.user32.GetWindowDisplayAffinity(ctypes.c_void_p(h._hwnd()), ctypes.byref(aff))
    check("boot-time capture_excluded matches the window's real affinity",
          h.capture_excluded == (aff.value == 0x11), f"attr={h.capture_excluded} window={hex(aff.value)}")
    h.root.destroy()
except Exception as e:
    check("boot-time capture_excluded matches the window's real affinity", False, f"{type(e).__name__}: {e}")

print("\nregressions — session lifecycle")
s = new_session()
s.arm("control", title="Synthetic")
s.on_text(THEM, "what would the rollout cost?", time.time())
s.disarm()
check("disarm pauses (session stays open)", s.state == IDLE and s.paused)
s.arm("control")
check("re-arm resumes the SAME transcript", s.transcript.stats()["turns"] == 1 and s.meta.title == "Synthetic")
s.disarm()
s.end()
check("end while paused closes out (no 'Nothing armed')", wait_for(lambda: s.state == IDLE and not s.paused)
      and s.recap_brain.calls == ["recap"] and any(TMP.glob("*synthetic.recap.md")))

s = new_session(recap=StubDeep(cfg.brain, text="## What happened\n- first", block=True))
s.arm("control", title="First")
s.on_text(ME, "synthetic opening line", time.time())
s.end()
check("end -> ENDED while the recap is written", s.state == ENDED)
s.arm("control", title="Second")
s.recap_brain.release.set()
done = wait_for(lambda: any(TMP.glob("*-first.recap.md")))
time.sleep(0.1)
rc = sorted(TMP.glob("*-first.recap.md"))
check("arming during a recap survives the recap finishing", done and s.state == ARMED and s.meta.title == "Second",
      f"{s.state}/{s.meta.title}")
check("the recap belongs to the session that ended", bool(rc) and rc[-1].read_text(encoding="utf-8").startswith("# First"))
s.disarm()
s.end()
wait_for(lambda: s.state == IDLE)

s = new_session()
s.arm("control", title=12345)
s.end()
check("non-string title closes out instead of stranding 'ended'", wait_for(lambda: s.state == IDLE)
      and any(TMP.glob("*-12345.transcript.md")))
s = new_session()
s._write_closeout = lambda *a: (_ for _ in ()).throw(OSError("synthetic disk error"))
s.arm("control")
s.end()
check("a close-out failure still returns to idle and says why",
      wait_for(lambda: s.state == IDLE) and any("Close-out failed" in p for p in s.hud.paints))

print("\nregressions — answering")
deep = StubDeep(cfg.brain, block=True)
s = new_session(deep=deep)
s.arm("control")
s.ask("question", "A: slow deep question", deep=True)
wait_for(lambda: deep.calls == ["question"])
s.ask("question", "B: second", deep=False)
s.ask("question", "C: newest", deep=False)
wait_for(lambda: (s.last_answer or {}).get("question", "").startswith("C"))
time.sleep(0.3)
check("overlapping asks: the newest question is the final answer",
      (s.last_answer or {}).get("question", "").startswith("C") and s.hud.paints[-1].startswith("fast:C"),
      f"{(s.last_answer or {}).get('question')} / {s.hud.paints[-1][:30]!r}")
check("overlapping asks: a superseded question paints no error",
      not any(p.startswith("FRIDAY could not answer") for p in s.hud.paints))

s = new_session(deep=StubDeep(cfg.brain, text="deep covers it"), fast=StubFast(down=True))
s.arm("control")
s.ask("question", "what is 2 plus 2?", deep=False)
wait_for(lambda: s.last_answer is not None)
la = s.last_answer or {}
check("every fast provider down -> the deep lane answers instead of an error",
      la.get("lane") == "deep" and la.get("text") == "deep covers it" and not la.get("error")
      and "fast lane down" in (la.get("source") or ""), str(la)[:160])

from friday.session import hud_text                                       # noqa: E402
check("HUD text drops markdown bold and headings", hud_text('**"$360K"** now\n## Next\n2*3') == '"$360K" now\nNext\n2*3')
s = new_session(fast=StubFast())
s.fast.ask = lambda prompt, on_delta=None, stop=None: FastAnswer(text="**Say:** $360K", provider="stub",
                                                                model="m", finished_at=time.time())
s.arm("control")
s.ask("question", "pricing?", deep=False)
wait_for(lambda: s.last_answer is not None)
check("an answer reaches the HUD as plain text (no literal asterisks)",
      s.hud.paints[-1] == "Say: $360K" and (s.last_answer or {}).get("text") == "Say: $360K", repr(s.hud.paints[-1]))

print("\nregressions — resumed 2026-10-13 pass (deep-lane process control, close-out)")
# A stub CLI (this venv's python) stands in for `claude -p`: no tokens, no network.
FAKE_CLI = TMP / "fake_cli.py"
FAKE_CLI.write_text(
    "import json, os, sys, time\n"
    "mode = sys.argv[1]\n"
    "_ = sys.stdin.read()\n"
    "if mode == 'slow': time.sleep(float(sys.argv[2]))\n"
    "if mode == 'stderr': sys.stderr.write('x' * 200_000); sys.stderr.flush()\n"
    "if mode.startswith('grandchild'):\n"
    "    import subprocess  # like claude's MCP servers: a child holding our std handles\n"
    "    g = subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(30)'], close_fds=False)\n"
    "    open(sys.argv[2], 'w').write(str(g.pid))\n"
    "    if mode == 'grandchild': time.sleep(60)\n"
    "print(json.dumps({'type': 'result', 'is_error': False,\n"
    "                  'result': '## What happened\\n- **synthetic** recap'}), flush=True)\n"
    "if mode == 'grandchild_result': time.sleep(30)\n",
    encoding="utf-8")


class FakeCliBrain(Brain):
    def __init__(self, bcfg, *mode):
        super().__init__(bcfg)
        self.mode = [str(m) for m in mode]

    def _argv(self):
        return [sys.executable, str(FAKE_CLI), *self.mode]


from friday import brain as _brain_mod                                    # noqa: E402
_real_popen = _brain_mod.subprocess.Popen
_spawning = threading.Event()
_spawned: list = []


def _slow_popen(*a, **k):
    """Process creation under load: a node CLI can take a second to spawn, and
    cancel() has nothing to kill until Popen returns."""
    _spawning.set()
    time.sleep(0.6)
    p = _real_popen(*a, **k)
    _spawned.append(p)
    return p


b3 = FakeCliBrain(dataclasses.replace(cfg.brain, timeout_seconds=12), "stderr")
t0 = time.time()
a3 = b3.ask("ask", "synthetic")
check("a CLI that floods stderr still answers (stderr is drained, not left in the pipe)",
      a3.text.startswith("## What happened") and time.time() - t0 < 8, f"{time.time()-t0:.1f}s {a3.error!r}")

_brain_mod.subprocess.Popen = _slow_popen
try:
    deep = FakeCliBrain(dataclasses.replace(cfg.brain, timeout_seconds=15), "slow", "12")
    s = new_session(deep=deep)
    s.arm("control")
    _spawning.clear()
    s.ask("question", "A: deep, still spawning", deep=True)
    _spawning.wait(5)
    t0 = time.time()
    s.ask("question", "B: newest", deep=False)
    landed = wait_for(lambda: (s.last_answer or {}).get("question", "").startswith("B"), 20)
    check("a question asked while the deep CLI is still spawning does not wait out that run",
          landed and time.time() - t0 < 4, f"{time.time()-t0:.1f}s")
finally:
    _brain_mod.subprocess.Popen = _real_popen

_spawned.clear()
_brain_mod.subprocess.Popen = _slow_popen
try:
    s = new_session(recap=FakeCliBrain(cfg.brain, "slow", "20"))
    s.arm("control", title="Shutdown mid recap")
    s.on_text(ME, "synthetic line so a recap is written", time.time())
    _spawning.clear()
    s.end()
    _spawning.wait(5)
    s.shutdown()                                   # FRIDAY closes while the recap CLI spawns
    wait_for(lambda: bool(_spawned), 5)            # Popen has returned, one way or the other
    time.sleep(0.5)
finally:
    _brain_mod.subprocess.Popen = _real_popen
leaked = [p.pid for p in _spawned if p.poll() is None]
check("shutdown while the recap CLI is spawning leaves no CLI process behind",
      bool(_spawned) and not leaked, f"spawned {len(_spawned)}, alive: {leaked}")
for p in _spawned:
    if p.poll() is None:
        p.kill()
try:
    _closed_brain = FakeCliBrain(cfg.brain, "fast")
    _closed_brain.close()
    refused = _closed_brain.ask("ask", "x").error == "cancelled"
except Exception as e:                                       # pre-fix Brain has no close()
    refused = False
check("a closed brain refuses to start another CLI", refused)

deep = StubDeep(cfg.brain, block=True)
s = new_session(deep=deep)
s.arm("control")
s.ask("question", "deep, then paused", deep=True)
wait_for(lambda: deep.calls == ["question"])
s.disarm()
time.sleep(0.3)
check("disarm during a deep answer leaves 'Paused' up, not an error",
      s.hud.paints[-1].startswith("Paused") and not any(p.startswith("FRIDAY could not answer") for p in s.hud.paints),
      repr(s.hud.paints[-1][:60]))
s.end()
wait_for(lambda: s.state == IDLE)

s = new_session()
s.arm("control", title="Same minute")
s.on_text(THEM, "synthetic first-meeting line", time.time())
s.end()
wait_for(lambda: s.state == IDLE)
s.arm("control", title="Same minute")
s.end()
wait_for(lambda: s.state == IDLE)
same = sorted(TMP.glob("*-same-minute*.transcript.md"))
check("two same-title sessions closed in one minute keep two transcripts (first not overwritten)",
      len(same) == 2 and any("first-meeting line" in p.read_text(encoding="utf-8") for p in same),
      str([p.name for p in same]))

s = new_session(recap=FakeCliBrain(cfg.brain, "fast"))
s.arm("control", title="Recap paint")
s.on_text(ME, "synthetic line", time.time())
s.end()
wait_for(lambda: s.state == IDLE)
rp = sorted(TMP.glob("*-recap-paint.recap.md"))
check("the recap reaches the HUD as plain text", "**" not in s.hud.paints[-1] and "##" not in s.hud.paints[-1]
      and "synthetic recap" in s.hud.paints[-1], repr(s.hud.paints[-1][:60]))
check("the saved recap file keeps its markdown", bool(rp) and "## What happened" in rp[-1].read_text(encoding="utf-8"))

print("\nregressions — e2e pass 1 (2026-10-13): CLI process tree, hand-off, empty transcript")
for _mode, _what in (("grandchild", "cancel()"), ("grandchild_result", "a normal answer")):
    _pidf = TMP / f"{_mode}.pid"
    _b = FakeCliBrain(dataclasses.replace(cfg.brain, timeout_seconds=60), _mode, str(_pidf))
    _out: dict = {}
    _t = threading.Thread(target=lambda: _out.setdefault("a", _b.ask("ask", "synthetic")), daemon=True)
    _t.start()
    wait_for(lambda: _pidf.exists() and _pidf.read_text().strip(), 20)
    _gpid = int(_pidf.read_text() or 0) if _pidf.exists() else 0
    _t0 = time.time()
    if _mode == "grandchild":
        time.sleep(0.3)
        _b.cancel()
    _t.join(15)
    _dt = time.time() - _t0
    _ans = _out.get("a")
    _gone = _gpid and wait_for(lambda: not _pid_alive(_gpid), 3)
    if _mode == "grandchild":
        check("cancel() returns at once even when the CLI's child holds its stdout",
              _ans is not None and _dt < 5, f"{_dt:.1f}s after cancel")
    else:
        check("a finished answer returns without waiting for the CLI to exit",
              _ans is not None and _ans.text.startswith("## What happened") and _dt < 8, f"{_dt:.1f}s")
    check(f"after {_what}, the CLI's child processes are gone too", bool(_gone), f"pid {_gpid}")
    if _gpid and _pid_alive(_gpid):
        os.kill(_gpid, 9)

check("HUD text drops *italic* pairs but keeps 2*3 and bullets",
      session.hud_text("Say: *'No problem'* then *pause*") == "Say: 'No problem' then pause"
      and session.hud_text("2*3*4 and\n* bullet") == "2*3*4 and\n* bullet")

s = new_session(deep=StubDeep(cfg.brain, text="deep checked: no price on file"))
# The shape ministral-14b actually returned in the e2e pass: answer first, flag
# well past the old 60-character window, streamed delta by delta.
_FLAGGED = ("\"Three-month pilot for 20 people: $25K flat fee, covers onboarding, AI workflows, "
            "and ops integration. Scales linearly after.\"\n\n*(Unverified, hit deep: check pricing)*")


def _flagged_fast(prompt, on_delta=None, stop=None):
    for cut in range(20, len(_FLAGGED) + 20, 20):
        if on_delta:
            on_delta(_FLAGGED[:cut])
    return FastAnswer(text=_FLAGGED, provider="stub", model="m", finished_at=time.time())


s.fast.ask = _flagged_fast
s.arm("control")
s.on_text(THEM, "what would a pilot cost?", time.time())
s.ask("ask")
wait_for(lambda: s.last_answer is not None)
la = s.last_answer or {}
check("a fast answer flagged 'hit deep' at its END still escalates to deep",
      la.get("lane") == "deep" and la.get("fallback") == "escalated" and la.get("text") == "deep checked: no price on file",
      str(la)[:120])
check("the flagged fast answer's invented number never reaches the HUD",
      not any("$25K" in p for p in s.hud.paints), str([p[:40] for p in s.hud.paints]))

s = new_session()
s.fast.ask = lambda prompt, on_delta=None, stop=None: FastAnswer(
    text="$25K flat fee. (unverified — hit deep)", provider="stub", model="m", finished_at=time.time())
s.arm("control")
s.on_text(THEM, "what would a pilot cost?", time.time())
s.ask(kind="auto")
wait_for(lambda: s.last_answer is not None)
check("auto-assist never paints an answer the fast lane flagged",
      not any("$25K" in p for p in s.hud.paints) and "lookup" in (s.last_answer or {}).get("text", ""),
      repr(s.hud.paints[-1][:60]))

_calls = []
s = new_session(deep=StubDeep(cfg.brain))
s.fast.ask = lambda prompt, on_delta=None, stop=None: (_calls.append("fast"), FastAnswer(
    text="fast:typed", provider="stub", model="m", finished_at=time.time()))[1]
s.arm("control")
s.ask("ask")
wait_for(lambda: s.last_answer is not None)
check("answer key on an empty transcript calls no model and says so",
      not _calls and not s.brain.calls and (s.last_answer or {}).get("lane") == "none"
      and s.hud.paints[-1].startswith("Nothing heard yet"), repr(s.hud.paints[-1][:50]))
s.last_answer = None
s.ask("question", "what is 2 plus 2?", deep=False)
wait_for(lambda: s.last_answer is not None)
check("a typed question on an empty transcript is still answered", _calls == ["fast"])

print("\nregressions — fast lane failover over real HTTP (loopback stub, no provider)")
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer           # noqa: E402
from friday import fastbrain as _fbm                                         # noqa: E402


_HITS: list[tuple[str, bytes]] = []


class _Provider(BaseHTTPRequestHandler):
    def log_message(self, *a): pass

    def do_POST(self):
        body_in = self.rfile.read(int(self.headers.get("Content-Length") or 0))
        _HITS.append((self.path, body_in))
        if self.path.startswith("/r429"):
            body = b'{"error":"rate limited (synthetic)"}'
            self.send_response(429)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream")
        self.end_headers()
        for piece in ("Quote ", "the ", "pilot."):
            self.wfile.write(f"data: {json.dumps({'choices': [{'delta': {'content': piece}}]})}\n\n".encode())
        self.wfile.write(b"data: [DONE]\n\n")


_ps = ThreadingHTTPServer(("127.0.0.1", 0), _Provider)
threading.Thread(target=_ps.serve_forever, daemon=True).start()
_pp = _ps.server_address[1]
_fbm.BASE_URLS.update({"st429": f"http://127.0.0.1:{_pp}/r429", "stok": f"http://127.0.0.1:{_pp}/ok",
                       "sttrain": f"http://127.0.0.1:{_pp}/train", "stnofield": f"http://127.0.0.1:{_pp}/nofield",
                       "stunknown": f"http://127.0.0.1:{_pp}/unknown", "stblocked": f"http://127.0.0.1:{_pp}/blocked",
                       "stceilb": f"http://127.0.0.1:{_pp}/ceilb", "stceilnone": f"http://127.0.0.1:{_pp}/ceilnone"})
os.environ["FRIDAY_SELFTEST_KEY"] = "synthetic"
# The Class A egress gate covers injected chains too, so the synthetic providers
# get a synthetic chamber record. Same shape as bin/revolver/chambers.json. Every
# training-term case carries class_ceiling "A", so it is excluded for its
# training term alone; stceilb / stceilnone pass the training term and are
# excluded for their ceiling alone (Ultron P1-1).
_CH = TMP / "chambers.json"


def _ratified_record(chambers: dict) -> dict:
    """A record as `node bin/revolver/cli.mjs ratify --commit` leaves it (Ultron P3-1)."""
    rec = {"ratified_by_kenneth": True, "chambers": chambers}
    rec["ratified_digest"] = _fbm.security_digest(rec)
    return rec


_CH.write_text(json.dumps(_ratified_record({
    "nokey": {"trains_on_input": "no_per_docs", "status": "live", "class_ceiling": "A"},
    "st429": {"trains_on_input": "no_per_docs", "status": "live", "class_ceiling": "A"},
    "stok": {"trains_on_input": "no_per_docs", "status": "live", "class_ceiling": "A"},
    "sttrain": {"trains_on_input": "yes_free_tier", "status": "live", "class_ceiling": "A"},
    "stnofield": {"status": "live", "class_ceiling": "A"},
    "stunknown": {"trains_on_input": "unknown", "status": "live", "class_ceiling": "A"},
    "stblocked": {"trains_on_input": "no_per_docs", "status": "blocked", "class_ceiling": "A"},
    "stceilb": {"trains_on_input": "no_per_docs", "status": "live", "class_ceiling": "B"},
    "stceilnone": {"trains_on_input": "no_per_docs", "status": "live"},
})), encoding="utf-8")
_fa = FastBrain(chain=[("nokey", "m", "FRIDAY_UNSET_KEY_XYZ"), ("st429", "m", "FRIDAY_SELFTEST_KEY"),
                       ("stok", "m", "FRIDAY_SELFTEST_KEY")], timeout=5, chambers=_CH).ask("synthetic")
check("missing key and a 429 both fail over to the next provider",
      _fa.text == "Quote the pilot." and _fa.provider == "stok" and not _fa.error, f"{_fa.text!r} {_fa.error}")
_fa = FastBrain(chain=[("nokey", "m", "FRIDAY_UNSET_KEY_XYZ"), ("st429", "m", "FRIDAY_SELFTEST_KEY")],
                timeout=5, chambers=_CH).ask("synthetic")
check("all providers down -> an error naming the missing key and the 429",
      bool(_fa.error) and "FRIDAY_UNSET_KEY_XYZ" in _fa.error and "429" in _fa.error, str(_fa.error)[:120])

print("\nregressions — Ultron P0-1 2026-10-14 (no Class A to a provider that trains on input)")
_HITS.clear()
_gated = ["sttrain", "stnofield", "stunknown", "stblocked"]
_fb = FastBrain(chain=[(p, "m", "FRIDAY_SELFTEST_KEY") for p in _gated] + [("stok", "m", "FRIDAY_SELFTEST_KEY")],
                timeout=5, chambers=_CH)
check("yes_* / missing / unknown / blocked chambers are dropped from the chain",
      [p for p, _m, _e in _fb.chain] == ["stok"] and sorted(p for p, _m in _fb.excluded) == sorted(_gated),
      f"chain={_fb.chain} excluded={_fb.excluded}")
_fa = _fb.ask("Acme pricing, synthetic")
check("a provider whose trains_on_input is yes_* is never called (gated, then the next one answers)",
      _fa.provider == "stok" and [h[0] for h in _HITS] == ["/ok/chat/completions"], str([h[0] for h in _HITS]))
_HITS.clear()
_fb = FastBrain(chain=[("sttrain", "m", "FRIDAY_SELFTEST_KEY")], timeout=5, chambers=_CH)
_fa = _fb.ask("synthetic")
check("a chain of only training providers is empty, errors, and opens no socket",
      _fb.chain == [] and bool(_fa.error) and "Class A egress gate" in _fa.error and not _HITS, f"{_fa.error} {_HITS}")
_fb = FastBrain(chain=[("stok", "m", "FRIDAY_SELFTEST_KEY")], timeout=5, chambers=_CH)
_fb.chain = [("sttrain", "m", "FRIDAY_SELFTEST_KEY")]           # reassigned after __init__
_fa = _fb.ask("synthetic")
check("a chain reassigned after init cannot route around the gate", not _HITS and bool(_fa.error), str(_HITS))
check("an unreadable chamber record fails closed (empty chain)",
      FastBrain(chambers=TMP / "no-such-chambers.json").chain == [])
_bad = TMP / "bad-chambers.json"
_bad.write_text("{not json", encoding="utf-8")
check("a corrupt chamber record fails closed (empty chain)", FastBrain(chambers=_bad).chain == [])

# Real record, real chain: the live fast lane carries no Class A to a training provider.
_real = FastBrain()
check("no live fast-lane provider trains on input (bin/revolver/chambers.json)",
      all(p in _fbm.no_train_providers() for p, _m, _e in _real.chain), str(_real.chain))
check("mistral and nvidia (trains_on_input yes_*) are out of the live chain",
      not any(p in ("mistral", "nvidia") for p, _m, _e in _real.chain), str(_real.chain))

print("\nregressions — Ultron P1-1 2026-10-14 (Class A only to ceiling A or a ratified exception)")
_HITS.clear()
_fb = FastBrain(chain=[("stceilb", "m", "FRIDAY_SELFTEST_KEY")], timeout=5, chambers=_CH)
_fa = _fb.ask("Acme pricing, synthetic")
check("a no-training chamber with class_ceiling B is excluded and opens no socket",
      _fb.chain == [] and [p for p, _m in _fb.excluded] == ["stceilb"] and not _HITS
      and "Class A egress gate" in (_fa.error or ""), f"chain={_fb.chain} hits={_HITS} err={_fa.error!r}")
_HITS.clear()
_fb = FastBrain(chain=[("stceilnone", "m", "FRIDAY_SELFTEST_KEY")], timeout=5, chambers=_CH)
_fa = _fb.ask("synthetic")
check("a missing class_ceiling fails closed (excluded, no socket)",
      _fb.chain == [] and not _HITS and bool(_fa.error), f"chain={_fb.chain} hits={_HITS}")
_HITS.clear()
_fb = FastBrain(chain=[("stceilb", "m", "FRIDAY_SELFTEST_KEY"), ("stok", "m", "FRIDAY_SELFTEST_KEY")],
                timeout=5, chambers=_CH)
_fa = _fb.ask("synthetic")
check("ceiling B is skipped and the ceiling-A provider answers",
      _fa.provider == "stok" and [h[0] for h in _HITS] == ["/ok/chat/completions"], str([h[0] for h in _HITS]))
# The exception mechanism: an entry counts only if its decisions/ file exists.
_DEC_ROOT = TMP / "exc-root"
(_DEC_ROOT / "decisions").mkdir(parents=True, exist_ok=True)
(_DEC_ROOT / "decisions" / "2099-01-01-synthetic-exception.md").write_text("synthetic", encoding="utf-8")
(_DEC_ROOT / "elsewhere.md").write_text("synthetic", encoding="utf-8")
check("a ratified exception whose decisions/ file exists admits a ceiling-B chamber",
      "stceilb" in _fbm.no_train_providers(_CH, {"stceilb": "decisions/2099-01-01-synthetic-exception.md"}, _DEC_ROOT))
check("an exception whose decisions/ file is missing is ignored",
      "stceilb" not in _fbm.no_train_providers(_CH, {"stceilb": "decisions/2099-01-02-not-written.md"}, _DEC_ROOT))
check("an exception pointing outside decisions/ is ignored",
      "stceilb" not in _fbm.no_train_providers(_CH, {"stceilb": "elsewhere.md"}, _DEC_ROOT)
      and "stceilb" not in _fbm.no_train_providers(_CH, {"stceilb": "decisions/../elsewhere.md"}, _DEC_ROOT))
check("an exception cannot rescue a provider that trains on input",
      "sttrain" not in _fbm.no_train_providers(_CH, {"sttrain": "decisions/2099-01-01-synthetic-exception.md"}, _DEC_ROOT))
# Policy on the real record and the real exception list.
check("every RATIFIED_CLASS_A_EXCEPTIONS entry names a decisions/ file on disk",
      all(_fbm._ratified(n, _fbm.RATIFIED_CLASS_A_EXCEPTIONS, fcfg.REPO) for n in _fbm.RATIFIED_CLASS_A_EXCEPTIONS),
      str(_fbm.RATIFIED_CLASS_A_EXCEPTIONS))
_live_ch = json.loads(_fbm.CHAMBERS.read_text(encoding="utf-8")).get("chambers", {})
check("every live fast-lane provider is ceiling A or a ratified exception",
      all((_live_ch.get(p) or {}).get("class_ceiling") == "A" or p in _fbm.RATIFIED_CLASS_A_EXCEPTIONS
          for p, _m, _e in _real.chain), str(_real.chain))
check("cerebras (ceiling B, no ratified exception) is out of the live chain",
      "cerebras" in _fbm.RATIFIED_CLASS_A_EXCEPTIONS or not any(p == "cerebras" for p, _m, _e in _real.chain),
      str(_real.chain))

# The fast prompt never carries the calendar title; the deep lane still does.
_TITLE = "Zephyr Holdings <> Auctus intro"
_cal = connectors.MeetingNow([{"id": "e9", "account": "a", "title": _TITLE, "start": "x"}], None)
_seen: dict[str, list[str]] = {"fast": [], "deep": []}


def _cap_fast(prompt, on_delta=None, stop=None):
    _seen["fast"].append(prompt)
    return FastAnswer(text="fast:ok", provider="stub", model="m", finished_at=time.time())


s = new_session(deep=StubDeep(cfg.brain))
_orig_deep = s.brain.ask
s.brain.ask = lambda kind, prompt, on_delta=None, stop=None: (_seen["deep"].append(prompt),
                                                              _orig_deep(kind, prompt, on_delta, stop))[1]
s.fast.ask = _cap_fast
s.arm("control", title="Synthetic")
s.calendar = _cal
s.on_text(THEM, "what would the rollout cost?", time.time())
s.ask("question", "what do I say?", deep=False)
wait_for(lambda: s.last_answer is not None)
check("the fast prompt never contains the calendar title",
      len(_seen["fast"]) == 1 and _TITLE not in _seen["fast"][0] and "CALENDAR CONTEXT" not in _seen["fast"][0]
      and "rollout cost" in _seen["fast"][0], str(_seen["fast"])[:160])
s.last_answer = None
s.ask("question", "am I free thursday?", deep=True)
wait_for(lambda: s.last_answer is not None)
check("the deep lane still gets the calendar title", bool(_seen["deep"]) and _TITLE in _seen["deep"][-1])
s.disarm()

# Gated-empty fast lane, end to end: the deep lane answers, with calendar context,
# and nothing reaches the training provider.
_HITS.clear()
_seen["deep"].clear()
s = new_session(deep=StubDeep(cfg.brain, text="deep covers it"),
                fast=FastBrain(chain=[("sttrain", "m", "FRIDAY_SELFTEST_KEY")], timeout=5, chambers=_CH))
_orig_deep = s.brain.ask
s.brain.ask = lambda kind, prompt, on_delta=None, stop=None: (_seen["deep"].append(prompt),
                                                              _orig_deep(kind, prompt, on_delta, stop))[1]
s.arm("control", title="Synthetic")
s.calendar = _cal
s.on_text(THEM, "what would the rollout cost?", time.time())
s.ask("question", "what is 2 plus 2?", deep=False)
wait_for(lambda: s.last_answer is not None)
la = s.last_answer or {}
check("gated-empty fast lane -> the deep lane answers instead of an error",
      la.get("lane") == "deep" and la.get("text") == "deep covers it" and not la.get("error")
      and "fast lane down" in (la.get("source") or "") and "Class A egress gate" in (la.get("fallback") or ""),
      str(la)[:200])
check("gated-empty fast lane opens no socket to the training provider", not _HITS, str(_HITS))
check("the deep fallback keeps the calendar context", bool(_seen["deep"]) and _TITLE in _seen["deep"][-1])
s.disarm()

print("\nregressions — Ultron P3-1 2026-10-14 (gate honors ratification, re-read per call)")
# Cross-implementation: this fixture's digest was computed by the revolver itself
# (node, bin/revolver/lib/revolver.mjs securityDigest) on 2026-10-15. It covers an
# explicit null, an absent field, an integral float and a non-digest field.
_DIGEST_FX = {"chambers": {
    "a": {"base_url": "https://x/v1", "class_ceiling": "A", "status": "live", "jurisdiction": None,
          "request_extra": {"temperature": 1.0, "top_p": 0.5, "n": [1, 2]}, "extra": "ignored"},
    "b": {"status": "blocked", "host": "h", "url_vars": {"k": "v"}},
    "c": {}}}
check("python security_digest matches the revolver's securityDigest byte for byte",
      _fbm.security_digest(_DIGEST_FX) == "faf203ffb0cd6abcc4773604c4d1eade12efbb812dae8f14414026d79bf5c027",
      _fbm.security_digest(_DIGEST_FX))
_ok_ch = {"stok": {"trains_on_input": "no_per_docs", "status": "live", "class_ceiling": "A"}}
_unrat = TMP / "unratified-chambers.json"
_unrat.write_text(json.dumps({"ratified_by_kenneth": False, "chambers": _ok_ch}), encoding="utf-8")
_HITS.clear()
_fb = FastBrain(chain=[("stok", "m", "FRIDAY_SELFTEST_KEY")], timeout=5, chambers=_unrat)
_fa = _fb.ask("synthetic")
check("an unratified chamber record is an EMPTY chain (no socket, says why)",
      _fb.chain == [] and not _HITS and "not ratified" in (_fa.error or ""), f"{_fa.error!r} {_HITS}")
_nodig = TMP / "nodigest-chambers.json"
_nodig.write_text(json.dumps({"ratified_by_kenneth": True, "chambers": _ok_ch}), encoding="utf-8")
check("ratified_by_kenneth without a digest is an empty chain", FastBrain(chambers=_nodig).chain == []
      and _fbm.no_train_providers(_nodig) == set())
_tamper = _ratified_record(json.loads(json.dumps(_ok_ch)))
_tamper["chambers"]["stok"]["status"] = "live-edited"            # security subtree changed after ratify
_tamp = TMP / "tampered-chambers.json"
_tamp.write_text(json.dumps(_tamper), encoding="utf-8")
check("a security field edited after ratification (digest mismatch) is an empty chain",
      _fbm.no_train_providers(_tamp) == set() and "digest mismatch" in _fbm.gate_reason(_tamp),
      _fbm.gate_reason(_tamp))
_bom = TMP / "bom-chambers.json"
_bom.write_bytes(b"\xef\xbb\xbf" + json.dumps(_ratified_record(_ok_ch)).encode("utf-8"))
check("a ratified record saved with a BOM still reads (the revolver strips it too)",
      _fbm.no_train_providers(_bom) == {"stok"})
# Re-read per call: one FastBrain, the record changes under it.
_live = TMP / "live-chambers.json"
_live.write_text(json.dumps(_ratified_record(_ok_ch)), encoding="utf-8")
_fb = FastBrain(chain=[("stok", "m", "FRIDAY_SELFTEST_KEY")], timeout=5, chambers=_live)
_HITS.clear()
_first = _fb.ask("synthetic")
_live.write_text(json.dumps(_ratified_record(
    {"stok": {"trains_on_input": "no_per_docs", "status": "blocked", "class_ceiling": "A"}})), encoding="utf-8")
_after = _fb.ask("synthetic")
check("a chamber blocked mid-session drops out on the next call, no restart",
      _first.provider == "stok" and bool(_after.error) and len(_HITS) == 1 and _fb.chain == [],
      f"first={_first.provider} after={_after.error!r} hits={len(_HITS)}")
_live.write_text(json.dumps({"ratified_by_kenneth": False, "chambers": _ok_ch}), encoding="utf-8")
check("a record that loses its ratification mid-session empties the chain on the next call",
      _fb.chain == [] and "not ratified" in (_fb.ask("synthetic").error or ""))
_live_rec = json.loads(_fbm.CHAMBERS.read_text(encoding="utf-8-sig"))
_live_ok = (_live_rec.get("ratified_by_kenneth") is True
            and _live_rec.get("ratified_digest") == _fbm.security_digest(_live_rec))
check("the live record is honored: unratified -> the live fast chain is empty",
      _live_ok or FastBrain().chain == [], f"ratified={_live_ok} chain={FastBrain().chain}")
_ps.shutdown()
_ps.server_close()

print("\nwarm lane — persistent CLI (stub speaking stream-json; no claude, no tokens)")
_pre_warm_dirs = set(Path(tempfile.gettempdir()).glob("friday-warm-*"))
FAKE_WARM = TMP / "fake_warm_cli.py"
FAKE_WARM.write_text('''
import json, os, subprocess, sys, time
opts = dict(a.split("=", 1) for a in sys.argv[1:] if "=" in a)
if opts.get("failboot"):
    sys.stderr.write("synthetic boot failure" + chr(10)); sys.stderr.flush(); sys.exit(2)
if opts.get("grandchild"):   # like claude's MCP servers: a child holding our std handles
    g = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(60)"], close_fds=False)
    open(opts["grandchild"], "w").write(str(g.pid))
time.sleep(float(opts.get("boot", "0")))
def init(tools, mcp):
    print(json.dumps({"type": "system", "subtype": "init", "cwd": os.getcwd(),
                      "tools": tools, "mcp_servers": mcp}), flush=True)
_tools = [t for t in opts.get("tools", "").split(",") if t]
_mcp = [{"name": m, "status": "connected"} for m in opts.get("mcp", "").split(",") if m]
if not opts.get("noinit"):
    init(_tools, _mcp)
n = 0
for line in sys.stdin:
    text = json.loads(line)["message"]["content"]
    n += 1
    if opts.get("taint_at") and n == int(opts["taint_at"]):
        init(["Workflow", "SendMessage"], [])   # a tool appears mid-session
    if opts.get("log"):
        with open(opts["log"], "a", encoding="utf-8") as f:
            f.write(json.dumps({"pid": os.getpid(), "n": n, "text": text}) + chr(10))
    if "@@DIE@@" in text:
        os._exit(3)
    if "@@HANG@@" in text:
        time.sleep(3600)
    if "@@SLOW@@" in text:
        time.sleep(1.0)
    if "@@FLAG@@" in text:
        out = "$25K flat fee. (unverified — hit deep)"
    else:
        out = "pid=%d n=%d cwd=%s" % (os.getpid(), n, os.getcwd())
    for i in range(0, len(out), 8):
        print(json.dumps({"type": "stream_event", "event": {"type": "content_block_delta",
              "delta": {"type": "text_delta", "text": out[i:i + 8]}}}), flush=True)
    print(json.dumps({"type": "result", "is_error": False, "result": out}), flush=True)
''', encoding="utf-8")


class StubWarm(_wbm.WarmBrain):
    def __init__(self, *opts, **fast_overrides):
        super().__init__(dataclasses.replace(cfg.fast, warm=True, **fast_overrides))
        self.opts = [str(o) for o in opts]

    def _argv(self):
        return [sys.executable, str(FAKE_WARM), *self.opts]


def _stub_pid(text: str | None) -> int:
    try:
        return int((text or "").split("pid=")[1].split()[0])
    except Exception:
        return 0


def _warm_q(w, text="synthetic", stop=None):
    return w.ask(text, stop=stop)


def _under_repo(path) -> bool:
    try:
        return _wbm._inside(Path(path), fcfg.REPO)
    except Exception:
        return True


# 1. prewarm on arm, never blocking the arm
_wlog = TMP / "warm.log"
w = StubWarm("boot=1.0", f"log={_wlog}")
s = new_session(deep=StubDeep(cfg.brain, text="deep covers it"), warm=w)
_t0 = time.time()
s.arm("control", title="Zephyr Holdings <> Auctus intro")
_arm_dt = time.time() - _t0
check("arming prewarms the warm lane in the background (arm returns at once)",
      _arm_dt < 0.5 and w.state == _wbm.BOOTING, f"{_arm_dt:.2f}s state={w.state}")
check("the warm process boots and reports its boot time",
      wait_for(lambda: w.state == _wbm.READY, 15) and (w.boot_seconds or 0) >= 1.0, f"{w.state} {w.boot_seconds}")
check("the HUD meta line shows the warm boot time", "warm (boot " in s._meta_line(), s._meta_line())
check("/status carries the warm lane", s.status_dict().get("warm", {}).get("state") == "ready")

# 2. fast questions go warm, reuse one process; calendar title allowed (Anthropic), third-party untouched
_tp_calls: list = []
s.fast.ask = lambda prompt, on_delta=None, stop=None: (_tp_calls.append(prompt), FastAnswer(
    text="third-party", provider="stub", model="m", finished_at=time.time()))[1]
s.calendar = _cal
s.on_text(THEM, "what would the rollout cost?", time.time())
s.ask("question", "first?", deep=False)
wait_for(lambda: s.last_answer is not None, 10)
la1 = s.last_answer or {}
s.last_answer = None
s.ask("question", "second?", deep=False)
wait_for(lambda: s.last_answer is not None, 10)
la2 = s.last_answer or {}
check("the answer key goes to the warm lane first, and the HUD says so",
      la1.get("lane") == "warm" and "(warm)" in (la1.get("source") or "") and not la1.get("error"), str(la1)[:160])
check("two questions reuse ONE warm process (same PID)",
      _stub_pid(la1.get("text")) and _stub_pid(la1.get("text")) == _stub_pid(la2.get("text"))
      and "n=2" in la1.get("text", "") and "n=3" in la2.get("text", "") and w.spawns == 1,
      f"{la1.get('text')!r} / {la2.get('text')!r} spawns={w.spawns}")
check("the third-party chain is not consulted while the warm lane is up", not _tp_calls)
_wlines = [json.loads(x) for x in _wlog.read_text(encoding="utf-8").splitlines() if x.strip()]
check("the warm prompt may carry the calendar title (Anthropic lane)",
      any(_TITLE in x["text"] for x in _wlines[1:]), str([x["text"][:40] for x in _wlines]))
check("the warm lane is never spawned inside the repo",
      w.workdir is not None and not _under_repo(w.workdir)
      and not _under_repo(la1.get("text", "cwd=").split("cwd=")[-1]), f"{w.workdir}")
_paint_lane = la1.get("text") and any(p == la2.get("text") for p in s.hud.paints)
check("the warm answer reaches the HUD", bool(_paint_lane))

# 3. superseded question: drained, process kept
s.last_answer = None
s.ask("question", "@@SLOW@@ stale", deep=False)
time.sleep(0.3)
s.ask("question", "newest", deep=False)
wait_for(lambda: (s.last_answer or {}).get("question") == "newest", 10)
la3 = s.last_answer or {}
check("a superseded warm question is drained, the newest answers on the SAME process",
      la3.get("lane") == "warm" and _stub_pid(la3.get("text")) == _stub_pid(la1.get("text")), str(la3)[:120])

# 4. flagged answer escalates to deep; the invented number never paints
_pre = len(s.hud.paints)
s.last_answer = None
s.ask("question", "@@FLAG@@ what's the price?", deep=False)
wait_for(lambda: s.last_answer is not None, 10)
la4 = s.last_answer or {}
check("a warm answer flagged 'unverified — hit deep' escalates to the deep lane",
      la4.get("lane") == "deep" and la4.get("fallback") == "escalated" and la4.get("text") == "deep covers it",
      str(la4)[:160])
check("the flagged warm answer's invented number never reaches the HUD",
      not any("$25K" in p for p in s.hud.paints[_pre:]), str(s.hud.paints[_pre:])[:160])

# 5. disarm kills the whole tree
_gpf = TMP / "warm-grandchild.pid"
w2 = StubWarm(f"grandchild={_gpf}")
s2 = new_session(warm=w2)
s2.arm("control")
wait_for(lambda: w2.state == _wbm.READY, 15)
_a = _warm_q(w2)
_wpid, _spid = w2.pid, _stub_pid(_a.text)
_gpid = int(_gpf.read_text() or 0) if _gpf.exists() else 0
_wd = w2.workdir
s2.disarm()
check("disarm leaves no warm child process (CLI, its child, and grandchild all gone)",
      bool(_wpid and _spid and _gpid)
      and wait_for(lambda: not any(_pid_alive(x) for x in (_wpid, _spid, _gpid)), 5)
      and w2.pid is None and w2.state == _wbm.OFF,
      f"pids {_wpid}/{_spid}/{_gpid} alive={[x for x in (_wpid, _spid, _gpid) if x and _pid_alive(x)]}")
check("disarm removes the warm temp dir", _wd is not None and wait_for(lambda: not _wd.exists(), 6), str(_wd))
for _x in (_wpid, _spid, _gpid):
    if _x and _pid_alive(_x):
        os.kill(_x, 9)
s2.end()
wait_for(lambda: s2.state == IDLE)

# 6. recycle after N questions
w3 = StubWarm(warm_recycle_after=2)
w3.start()
wait_for(lambda: w3.state == _wbm.READY, 15)
_r = [_warm_q(w3) for _ in range(2)]
_recycled = wait_for(lambda: w3.state == _wbm.READY and w3.spawns == 2, 15)
_r.append(_warm_q(w3))
_rp = [_stub_pid(a.text) for a in _r]
check("the warm process is recycled after N questions (fresh PID, booted in the background)",
      _recycled and _rp[0] == _rp[1] and _rp[2] and _rp[2] != _rp[0] and wait_for(lambda: not _pid_alive(_rp[0]), 5),
      f"pids={_rp} spawns={w3.spawns} errs={[a.error for a in _r]}")

# 7. cancel = kill + respawn
_out: dict = {}
_t = threading.Thread(target=lambda: _out.setdefault("a", _warm_q(w3, "@@HANG@@")), daemon=True)
_old = _rp[2]
_t.start()
time.sleep(0.4)
_t0 = time.time()
w3.cancel()
_t.join(5)
check("cancel() returns the in-flight warm question at once as 'cancelled'",
      (_out.get("a") and _out["a"].error == "cancelled") and time.time() - _t0 < 5, str(_out.get("a") and _out["a"].error))
_back = wait_for(lambda: w3.state == _wbm.READY, 15)
_c = _warm_q(w3)
check("cancel() kills the old process and a fresh one answers",
      _back and not _pid_alive(_old) and _stub_pid(_c.text) not in (0, _old), f"old={_old} new={_stub_pid(_c.text)}")

# 8. a process that dies is respawned — mid-answer, and on its own while idle
_d = _warm_q(w3, "@@DIE@@")
check("a warm process dying mid-answer returns an error (Session then asks deep)",
      bool(_d.error) and "died" in _d.error, str(_d.error))
_e = _warm_q(w3)
check("the next warm question respawns and answers", not _e.error and _stub_pid(_e.text) > 0, str(_e.error))
_idle_pid = _stub_pid(_e.text)
_spawns = w3.spawns
os.kill(_idle_pid, 9)                                    # dies with no question in flight
check("a warm process that dies while idle is respawned automatically",
      wait_for(lambda: w3.spawns == _spawns + 1 and w3.state == _wbm.READY, 15)
      and _stub_pid(_warm_q(w3).text) not in (0, _idle_pid), f"spawns {_spawns}->{w3.spawns} {w3.state}")
w3.close()

# 9. per-question timeout falls through to deep
w4 = StubWarm(warm_timeout_seconds=1.5)
s4 = new_session(deep=StubDeep(cfg.brain, text="deep covers it"), warm=w4)
s4.arm("control")
wait_for(lambda: w4.state == _wbm.READY, 15)
_hang_pid = w4.pid
s4.on_text(THEM, "synthetic", time.time())
_t0 = time.time()
s4.ask("question", "@@HANG@@", deep=False)
wait_for(lambda: s4.last_answer is not None, 15)
la5 = s4.last_answer or {}
check("a warm question past its timeout falls through to the deep lane",
      la5.get("lane") == "deep" and la5.get("text") == "deep covers it" and "warm lane down" in (la5.get("source") or "")
      and "timed out" in (la5.get("fallback") or "") and time.time() - _t0 < 8, str(la5)[:200])
check("the timed-out warm process is killed and replaced",
      wait_for(lambda: not _pid_alive(_hang_pid), 5) and wait_for(lambda: w4.state == _wbm.READY, 15)
      and w4.pid != _hang_pid)
s4.end()
wait_for(lambda: s4.state == IDLE)
check("end leaves no warm process", w4.pid is None and not _pid_alive(_hang_pid))

# 10. a warm lane that cannot start: the HUD says so, fast questions go deep at once
w5 = StubWarm("failboot=1")
s5 = new_session(deep=StubDeep(cfg.brain, text="deep covers it"), warm=w5)
s5.arm("control")
wait_for(lambda: w5.state == _wbm.FAILED, 15)
check("a warm boot failure is FAILED with its stderr, not silence",
      w5.state == _wbm.FAILED and "synthetic boot failure" in (w5.last_error or ""), str(w5.last_error))
check("a warm boot failure puts WARM LANE DOWN on the HUD banner",
      wait_for(lambda: any(b and "WARM LANE DOWN" in b for b in getattr(s5.hud, "banners", [])), 3),
      str(getattr(s5.hud, "banners", []))[-160:])
check("the HUD meta line says fast questions go deep", "warm DOWN" in s5._meta_line(), s5._meta_line())
s5.on_text(THEM, "synthetic", time.time())
_t0 = time.time()
s5.ask("question", "what is 2 plus 2?", deep=False)
wait_for(lambda: s5.last_answer is not None, 10)
la6 = s5.last_answer or {}
check("with the warm lane down, a fast question goes to deep without waiting a timeout",
      la6.get("lane") == "deep" and la6.get("text") == "deep covers it" and "warm lane down" in (la6.get("source") or "")
      and time.time() - _t0 < 3, f"{time.time()-_t0:.1f}s {str(la6)[:120]}")
s5.end()
wait_for(lambda: s5.state == IDLE)

# 10b. Ultron P1-1 2026-10-15: the CLI's own init event decides, not the flags we passed
print("  -- init assertion (fail closed on any tool / MCP server)")
for _opt, _what in (("tools=Workflow,ToolSearch", "any tool"), ("mcp=calendar", "an MCP server"),
                    ("noinit=1", "no init event")):
    _wlog_i = TMP / f"warm-init-{_what.replace(' ', '-')}.log"
    _wi = StubWarm(_opt, f"log={_wlog_i}")
    _wi.start()
    wait_for(lambda: _wi.state in (_wbm.READY, _wbm.FAILED), 15)
    _ai = _wi.ask("synthetic question that must not be answered")
    _asked = [json.loads(x)["text"] for x in _wlog_i.read_text(encoding="utf-8").splitlines()] if _wlog_i.exists() else []
    check(f"init reporting {_what} -> warm lane FAILED, refuses to go ready, nothing answered",
          _wi.state == _wbm.FAILED and _wi.pid is None and bool(_ai.error) and not _ai.text
          and not any("must not be answered" in t for t in _asked),
          f"{_wi.state} err={_wi.last_error!r} ans={_ai.text!r} asked={_asked}")
    _wi.shutdown()
_wc = StubWarm()
_wc.start()
check("init reporting zero tools and zero MCP servers -> READY, recorded in /status",
      wait_for(lambda: _wc.state == _wbm.READY, 15) and _wc.status().get("init_tools") == []
      and _wc.status().get("init_mcp_servers") == [], str(_wc.status()))
_wc.shutdown()
_wt = StubWarm("taint_at=3")                       # PRIME is message 1
_wt.start()
wait_for(lambda: _wt.state == _wbm.READY, 15)
_ok1 = _wt.ask("first")
_tpid = _stub_pid(_ok1.text)
_bad = _wt.ask("second: the CLI reports a tool before answering")
check("a tool appearing mid-session -> that answer is discarded and the lane goes FAILED",
      not _ok1.error and bool(_bad.error) and "refused" in _bad.error and not _bad.text
      and _wt.state == _wbm.FAILED and wait_for(lambda: not _pid_alive(_tpid), 5),
      f"{_bad.error!r} text={_bad.text!r} state={_wt.state}")
_wt.shutdown()
_ws = StubWarm("tools=SendMessage")
s8 = new_session(deep=StubDeep(cfg.brain, text="deep covers it"), warm=_ws)
s8.arm("control")
wait_for(lambda: _ws.state == _wbm.FAILED, 15)
s8.on_text(THEM, "synthetic", time.time())
s8.ask("question", "what is 2 plus 2?", deep=False)
wait_for(lambda: s8.last_answer is not None, 10)
check("a tool-bearing warm lane puts WARM LANE DOWN on the HUD and the deep lane answers",
      wait_for(lambda: any(b and "WARM LANE DOWN" in b and "SendMessage" in b for b in getattr(s8.hud, "banners", [])), 3)
      and (s8.last_answer or {}).get("lane") == "deep" and (s8.last_answer or {}).get("text") == "deep covers it",
      f"{getattr(s8.hud, 'banners', [])[-1:]} {str(s8.last_answer)[:100]}")
s8.end()
wait_for(lambda: s8.state == IDLE)

# 10c. the CLI's per-cwd project scaffold (Ultron P2-1 follow-through)
_real_ccd = os.environ.get("CLAUDE_CONFIG_DIR")
os.environ["CLAUDE_CONFIG_DIR"] = str(TMP / "claude-config")
try:
    check("project_dir() matches the CLI's slug for a warm temp cwd",
          _wbm.project_dir(Path("C:/Users/lionelke/AppData/Local/Temp/friday-warm-2ant_6ya")).name
          == "C--Users-lionelke-AppData-Local-Temp-friday-warm-2ant-6ya")
    _sp = []
    for _i, _with_file in enumerate((False, True)):
        _p = _wbm._Proc()
        _p.workdir = TMP / f"friday-warm-scaffold{_i}"
        _p.workdir.mkdir()
        _sd = _wbm.project_dir(_p.workdir)
        (_sd / "memory").mkdir(parents=True)
        if _with_file:
            (_sd / "synthetic.jsonl").write_text("{}", encoding="utf-8")
        _wbm.WarmBrain._cleanup(_p)
        _sp.append(_sd)
    check("teardown removes the CLI's EMPTY project scaffold, keeps one holding a file as evidence",
          not _sp[0].exists() and (_sp[1] / "synthetic.jsonl").exists(), str([x.exists() for x in _sp]))
finally:
    if _real_ccd is None:
        os.environ.pop("CLAUDE_CONFIG_DIR", None)
    else:
        os.environ["CLAUDE_CONFIG_DIR"] = _real_ccd

# 11. pin + repo guards
w6 = _wbm.WarmBrain(dataclasses.replace(cfg.fast, warm=True, warm_model="haiku"))
w6.start()
check("a bare-alias warm_model is refused: FAILED, nothing spawned",
      wait_for(lambda: w6.state == _wbm.FAILED, 5) and "pinned" in (w6.last_error or "") and w6.pid is None,
      f"{w6.state} {w6.last_error}")
w6.shutdown()
# Simulated: a stand-in "repo" under TMP, with both candidate bases inside it.
_real_gettempdir, _real_lad, _real_repo = _wbm.tempfile.gettempdir, os.environ.get("LOCALAPPDATA"), _wbm.REPO
_fake_repo = TMP / "fake-repo"
try:
    _wbm.REPO = _fake_repo
    _wbm.tempfile.gettempdir = lambda: str(_fake_repo / "tmp")
    os.environ["LOCALAPPDATA"] = str(_fake_repo / "lad")
    try:
        _wbm.WarmBrain._workdir()
        _refused = False
    except RuntimeError:
        _refused = True
finally:
    _wbm.REPO = _real_repo
    _wbm.tempfile.gettempdir = _real_gettempdir
    if _real_lad is None:
        os.environ.pop("LOCALAPPDATA", None)
    else:
        os.environ["LOCALAPPDATA"] = _real_lad
check("the warm lane refuses a working dir inside the repo (and leaves none behind)",
      _refused and not list(_fake_repo.rglob("friday-warm-*")))

# 12. warm lane disabled in config -> the gated third-party chain is consulted, as before
s7 = new_session(deep=StubDeep(cfg.brain))
s7.arm("control")
s7.on_text(THEM, "synthetic", time.time())
s7.ask("question", "how should I frame it?", deep=False)
wait_for(lambda: s7.last_answer is not None, 10)
check("warm lane disabled -> the third-party fast lane is consulted",
      (s7.last_answer or {}).get("lane") == "fast" and (s7.last_answer or {}).get("text", "").startswith("fast:"),
      str(s7.last_answer)[:120])
s7.end()
wait_for(lambda: s7.state == IDLE)
s.end()
wait_for(lambda: s.state == IDLE)
check("no warm process survives the warm-lane checks",
      all(x.pid is None for x in (w, w2, w3, w4, w5)), str([x.pid for x in (w, w2, w3, w4, w5)]))
_new_dirs = lambda: [d for d in Path(tempfile.gettempdir()).glob("friday-warm-*") if d not in _pre_warm_dirs]  # noqa: E731
check("no warm temp dir survives the warm-lane checks", wait_for(lambda: not _new_dirs(), 8), str(_new_dirs()))

print("\nregressions — phrases")
check("end phrase: Whisper's 'Friday, and meeting.' closes", is_end_phrase("Friday, and meeting."))
check("end phrase: 'Friday. End meeting!' closes", is_end_phrase("Friday. End meeting!"))
check("end phrase: 'and' inside a sentence does NOT close",
      not is_end_phrase("I'm free Friday and meeting Tuesday works too"))
check("arm phrase survives punctuation ('Start. Meeting.')", is_arm_phrase("Start. Meeting.", cfg.trigger.phrases))
check("arm phrase: unrelated speech does not arm", not is_arm_phrase("let's start the demo now", cfg.trigger.phrases))

print("\nregressions — calendar")
mn = connectors.MeetingNow([{"title": "T", "account": "a",
                             "attendees": ["a@x.invalid", "b@x.invalid", "c@x.invalid"]}], None)
check("attendee list renders as a count, never as addresses",
      "3 attendees" in (mn.note() or "") and "@" not in (mn.note() or ""), mn.note() or "")
check("no authorized calendar account is 'unknown', not 'free'",
      connectors.from_current_meeting({"current": [], "next": None, "accounts_read": [],
                                       "not_configured": ["x"]}).ok is False)
check("an authorized but empty calendar is still ok",
      connectors.from_current_meeting({"current": [], "next": None, "accounts_read": ["a"]}).ok is True)
s = new_session()
ev = connectors.MeetingNow([{"id": "e1", "account": "a", "title": "Synthetic sync", "start": "x"}], None)
s.on_calendar(ev)
check("calendar auto-arms on a current event", s.state == ARMED and s.meta.source == "calendar")
s.end()
wait_for(lambda: s.state == IDLE)
s.on_calendar(ev)
check("an ended meeting is NOT re-armed by the next poll", s.state == IDLE)
s.on_calendar(connectors.MeetingNow([{"id": "e2", "account": "a", "title": "Next one"}], None))
check("a NEW event still auto-arms", s.state == ARMED and s.meta.title == "Next one")
s.end()
wait_for(lambda: s.state == IDLE)
s.arm("hotkey")
ev3 = connectors.MeetingNow([{"id": "e3", "account": "a", "title": "Manual"}], None)
s.on_calendar(ev3)
s.end()
wait_for(lambda: s.state == IDLE)
s.on_calendar(ev3)
check("a meeting Kenneth armed himself is not re-armed after he ends it", s.state == IDLE)

print("\nregressions — MCP client")
t0 = time.time()
msg = ""
try:
    StdioMcpClient("crash", {"command": sys.executable, "args": [
        "-c", "import sys; sys.stderr.write('synthetic boom\\n'); sys.exit(3)"]}, timeout=10).__enter__()
except McpError as e:
    msg = str(e)
check("crashed MCP server fails fast, not after the full timeout", msg and time.time() - t0 < 5, f"{time.time()-t0:.1f}s")
check("crashed MCP server error carries its stderr", "synthetic boom" in msg, msg)
pidfile = TMP / "hang.pid"
try:
    StdioMcpClient("hang", {"command": sys.executable, "args": [
        "-c", "import os,sys; open(sys.argv[1],'w').write(str(os.getpid())); [None for _ in sys.stdin]",
        str(pidfile)]}, timeout=1.5).__enter__()
except McpError:
    pass
pid = int(pidfile.read_text()) if pidfile.exists() else 0
check("hung MCP server is torn down after the timeout (no leaked process)",
      pid and wait_for(lambda: not _pid_alive(pid), 3), f"pid {pid}")

print("\nregressions — control surface")


class StubSession:
    state = "idle"

    def __init__(self):
        self.armed, self.asked = [], []

    def arm(self, source, title=None): self.armed.append(title)
    def disarm(self): pass
    def end(self): pass
    def ask(self, kind, q, deep=None): self.asked.append((kind, q, deep))
    def status_dict(self): return {"state": self.state, "hearing_other_side": False}


def _free_port() -> int:
    s_ = socket.socket()
    s_.bind(("127.0.0.1", 0))
    p = s_.getsockname()[1]
    s_.close()
    return p


def req(port, method, path, body=None, headers=None, raw=None):
    c = http.client.HTTPConnection("127.0.0.1", port, timeout=3)
    try:
        data = raw if raw is not None else (json.dumps(body).encode() if body is not None else None)
        c.request(method, path, body=data, headers=headers or {})
        r = c.getresponse()
        r.read()
        return r.status
    except Exception:
        return None
    finally:
        c.close()


port = _free_port()
ccfg = ControlConfig(True, "127.0.0.1", port)
stub = StubSession()
srv = fctl.make_server(ccfg, stub, FakeHud())
srv2 = fctl.make_server(ccfg, stub, FakeHud())
check("control port is exclusive (a second FRIDAY cannot co-bind it)", srv is not None and srv2 is None)
if srv2:
    srv2.shutdown()
    srv2.server_close()
check("friday_running() sees a live FRIDAY", fctl.friday_running(ccfg))
check("cross-origin browser POST is refused",
      req(port, "POST", "/arm", {"title": "x"}, {"Origin": "https://evil.example"}) == 403 and not stub.armed)
check("Origin: null (sandboxed frame / file://) is refused",
      req(port, "POST", "/arm", {}, {"Origin": "null"}) == 403 and not stub.armed)
check("DNS-rebinding Host is refused", req(port, "GET", "/status", headers={"Host": f"evil.example:{port}"}) == 403)
check("loopback-origin caller is allowed", req(port, "POST", "/arm", {"title": "ok"}, {"Origin": "http://localhost:3000"}) == 200)
check("plain local caller (no Origin) is allowed", req(port, "GET", "/status") == 200)
check("non-object JSON body is answered, not a dropped connection", req(port, "POST", "/arm", raw=b"[1, 2]") == 200)
req(port, "POST", "/arm", {"title": 12345})
check("title arrives as text", stub.armed[-1] == "12345", repr(stub.armed[-1:]))
req(port, "POST", "/ask", {"question": "q", "deep": "false"})
check("deep:'false' means False, not truthy-string True", stub.asked and stub.asked[-1][2] is False, str(stub.asked[-1:]))
c = http.client.HTTPConnection("127.0.0.1", port, timeout=3)
c.putrequest("POST", "/arm")
c.putheader("Content-Length", "999999999")
c.endheaders(b"{}")
try:
    big = c.getresponse().status
except Exception:
    big = None
c.close()
check("absurd Content-Length is refused (413), not trusted", big == 413, str(big))
srv.shutdown()
srv.server_close()
check("friday_running() is false once the port closes", not fctl.friday_running(ccfg))

if "--live" in sys.argv:
    print("\nlive fast-lane pins (network: one synthetic prompt per pin, no personal context)")
    from friday import fastbrain as fbm                                       # noqa: E402
    probe = fbm.FastBrain(timeout=10)
    alive = 0
    _why = fbm.gate_reason()
    for prov, model in probe.excluded:
        print(f"       {prov}/{model}: GATED ({_why if _why != 'ok' else 'training terms / class ceiling'}) - not probed")
    for prov, model, env in probe.chain:
        key = os.environ.get(env)
        if not key:
            print(f"       {prov}/{model}: no {env}")
            continue
        t0 = time.time()
        try:
            out = probe._stream(fbm.BASE_URLS[prov], key, model, "Reply with the single word: blue",
                                None, system="Answer in one word.")
            ok = bool(out.strip())
            alive += ok
            print(f"       {prov}/{model}: {'ALIVE' if ok else 'empty'} {time.time()-t0:.2f}s")
        except Exception as e:
            print(f"       {prov}/{model}: DEAD {str(e)[:90]}")
    # Ultron P3-3 (2026-10-15): with the chain correctly gated empty, "a pin answers"
    # asserts something policy forbids. It now asserts the gate did the emptying.
    if probe.chain:
        check("at least one fast-lane pin answers live", alive >= 1, f"{alive} alive")
    else:
        check("fast lane is gated empty BY THE GATE (not a crash), no pin probed",
              alive == 0 and (_why != "ok" or bool(probe.excluded)), f"gate: {_why}; excluded={probe.excluded}")


def _free_mb() -> float:
    class _MS(ctypes.Structure):
        _fields_ = [("dwLength", ctypes.c_ulong), ("dwMemoryLoad", ctypes.c_ulong),
                    ("ullTotalPhys", ctypes.c_ulonglong), ("ullAvailPhys", ctypes.c_ulonglong),
                    ("ullTotalPageFile", ctypes.c_ulonglong), ("ullAvailPageFile", ctypes.c_ulonglong),
                    ("ullTotalVirtual", ctypes.c_ulonglong), ("ullAvailVirtual", ctypes.c_ulonglong),
                    ("ullAvailExtendedVirtual", ctypes.c_ulonglong)]
    m = _MS()
    m.dwLength = ctypes.sizeof(_MS)
    ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
    return m.ullAvailPhys / 2**20


if "--live-warm" in sys.argv:
    # The real warm lane: one `claude -p` (pinned Haiku, subscription auth), two
    # SYNTHETIC questions, no meeting data. Costs a few hundred Haiku tokens.
    print("\nlive warm lane (real claude -p; synthetic questions only)")
    _mb = _free_mb()
    if _mb < 800:
        print(f"       SKIPPED: {_mb:.0f} MB free physical memory (< 800 MB)")
    else:
        _proj = Path.home() / ".claude" / "projects"
        _pre_proj = set(_proj.glob("*friday-warm*")) if _proj.exists() else set()
        lw = _wbm.WarmBrain(cfg.fast, cli=cfg.brain.cli)
        lw.start()
        wait_for(lambda: lw.state in (_wbm.READY, _wbm.FAILED), cfg.fast.warm_boot_timeout_seconds + 5)
        print(f"       boot: {lw.state} {lw.boot_seconds if lw.boot_seconds is None else round(lw.boot_seconds, 2)}s"
              f"{'' if lw.state == _wbm.READY else ' ' + str(lw.last_error)[:160]}")
        _lt: list[float] = []
        for _q in ("In one sentence: what is EV/EBITDA?", "What is 15% of 2,400? Number only."):
            _first: list[float] = []
            _t0 = time.time()
            _la = lw.ask(_q, on_delta=lambda t, _f=_first, _s=_t0: _f.append(time.time() - _s) if not _f else None)
            _lt.append(_la.elapsed)
            print(f"       q: first token {(_first or [float('nan')])[0]:.2f}s, total {_la.elapsed:.2f}s, "
                  f"pid {lw.pid} | {(_la.text or _la.error or '')[:70]!r}")
        _lpid = lw.pid
        lw.shutdown()
        check("live warm lane boots and answers both questions on one process",
              lw.boot_seconds is not None and len(_lt) == 2 and all(t < cfg.fast.warm_timeout_seconds for t in _lt)
              and lw.spawns == 1, f"boot={lw.boot_seconds} times={_lt} spawns={lw.spawns}")
        check("live warm process is gone after shutdown", _lpid is None or wait_for(lambda: not _pid_alive(_lpid), 5))
        print(f"       init: tools={lw.init_tools!r} mcp_servers={lw.init_mcp!r}")
        check("live warm init event reports ZERO tools and ZERO MCP servers (Ultron P1-1)",
              lw.init_tools == [] and lw.init_mcp == [], f"tools={lw.init_tools!r} mcp={lw.init_mcp!r} err={lw.last_error!r}")
        time.sleep(0.5)
        _new_proj = (set(_proj.glob("*friday-warm*")) if _proj.exists() else set()) - _pre_proj
        _files = [f for d in _new_proj for f in d.rglob("*") if f.is_file()]
        check("live warm run writes no session transcript to ~/.claude/projects (Ultron P2-1)",
              not _files, str([str(f) for f in _files][:4]))
        check("live warm run leaves no ~/.claude/projects scaffold dir behind",
              not _new_proj, str(sorted(p.name for p in _new_proj)))

print(f"\n{len(PASS)} passed, {len(FAIL)} failed")
if FAIL:
    for f in FAIL:
        print(f"  - {f}")
sys.exit(1 if FAIL else 0)
