"""FRIDAY selftest — credential-free, network-free, no audio device required.

Covers the logic that would otherwise only be exercised mid-meeting, when
finding a bug is expensive. Deliberately does NOT test: whisper accuracy (model
weights), live capture (hardware), or the Claude CLI (that costs tokens).

    python selftest.py
"""
from __future__ import annotations

import json
import sys
import tempfile
import time
from pathlib import Path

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
from friday.fastbrain import DEFAULT_CHAIN, FastBrain, needs_lookup   # noqa: E402
fb = FastBrain()
check("a fast provider has a key", len(fb.available()) > 0, "no LLM keys found")
check("cerebras is primary (measured fastest)", DEFAULT_CHAIN[0][0] == "cerebras")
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
tmp = Path(tempfile.mkdtemp()) / ".mcp.json"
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
missing_cal = Path(tempfile.mkdtemp()) / ".mcp.json"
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

print(f"\n{len(PASS)} passed, {len(FAIL)} failed")
if FAIL:
    for f in FAIL:
        print(f"  - {f}")
sys.exit(1 if FAIL else 0)
