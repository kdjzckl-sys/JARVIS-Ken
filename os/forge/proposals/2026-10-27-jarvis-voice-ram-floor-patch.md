# jarvis-voice: the RAM floor on its `claude -p` dispatches. DRAFT, NOT APPLIED

Staged 2026-10-27 by ANVIL. It isn't applied because **`jarvis-voice/` (the code) has no owner.** `os/forge/os.json` claims `areas/jarvis-voice`, and its `code_roots` lists only `jarvis-ui` (assigned 10-16). No other manifest claims `jarvis-voice/`. ANVIL doesn't edit an unclaimed code root on its own say-so, which is the same call it made on `jarvis-ui` before 10-16.

**Kenneth's decision:** assign the `jarvis-voice` code root to forge (one `code_roots` entry in `os/forge/os.json`, the same shape as `jarvis-ui`). Once that's done, ANVIL applies the patch below, adds a test, and restarts nothing without asking, because the daemon holds the voice lane.

## STATUS 2026-10-27 ~16:05: Kenneth said yes ("yes do that"). JARVIS has to apply the manifest line

ANVIL's Edit on `os/forge/os.json` was **denied by the walls**: manifests are kernel-held, ANVIL's own included. ANVIL didn't go around it. **JARVIS:** append this object to `code_roots` in `os/forge/os.json`, after the `jarvis-ui` entry, then run `python os/registry.py check --strict`. It reported 1 pre-existing finding before the change (`bin/tmp` orphan), which has nothing to do with this.

```json
    {
      "path": "jarvis-voice",
      "what": "the voice daemon (wake word, STT/TTS, orchestrator, agent bus, subagent_client claude -p / hermes dispatch). Assigned to forge by Kenneth 2026-10-27, after ANVIL found dispatch_claude launches claude -p outside the RAM floor (os/forge/proposals/2026-10-27-jarvis-voice-ram-floor-patch.md). Runtime config and keys (jarvis-voice/.env, config.yaml) are unchanged by this assignment."
    }
```

The walls need no change: `walls.settings.json` is a deny list, and nothing in it names `jarvis-voice/`. ANVIL still holds the patch until the manifest line lands, because its standing rule makes everything outside its claimed paths read-only, and an unrecorded assignment isn't a claim. Once JARVIS adds the line, ANVIL applies the patch below with a test and does NOT restart the daemon without Kenneth.

## Why it matters

`SubagentClient.dispatch_claude` (`jarvis_voice/subagent_client.py:655`) starts `claude -p --agent <x>` directly. It's the agent bus's heavy path: ultron/vision build-loop and lambo dispatches, plus chief dispatches. This path is outside both guards built on 10-27:
- The PreToolUse hook only sees tool calls inside a Claude session.
- `_runner.ps1` only sees the scheduled runs.

Its only protection is `_CLAUDE_CONCURRENCY = Semaphore(1)`, which caps the count but doesn't look at memory. On 10-27 at 05:23 it ran a 993 s lambo dispatch during the window when the reaper was killing seats.

## The patch (after `_CLAUDE_CONCURRENCY.acquire()`, line ~740)

```python
        _CLAUDE_CONCURRENCY.acquire()
        try:
            # RAM floor (2026-10-27): same number as the Agent|Workflow hook, _runner.ps1,
            # route.py and the keeper -- bin/agents/ram-floor.json. Wait like the runner does
            # (15 min), then refuse this one dispatch rather than feed the low-memory reaper.
            floor, waited, fm = _ram_floor_mb(self.repo_root), 0, _free_mb()
            while fm < floor and waited < 900:
                if waited == 0:
                    log.warning("dispatch %s waiting: %d MB free < %d MB floor", codename, fm, floor)
                time.sleep(30)
                waited += 30
                fm = _free_mb()
            if fm < floor:
                msg = f"deferred: ram_floor ({fm} MB free < {floor} MB after {waited}s)"
                bus.set_agent_error(codename, msg)
                _emit_event({"type": "agent.error", "agent": codename, "correlationId": cid, "error": msg, "ts": _ms()})
                log.error("Subagent %s (claude) %s", codename, msg)
                raise RuntimeError(f"{codename} {msg}")
            proc = subprocess.Popen(
```

The two module helpers sit next to `_resolve_claude_exe`:

```python
def _free_mb() -> int:
    """GlobalMemoryStatusEx ullAvailPhys in MB (the reading ram-floor.py and the keeper use)."""
    class _MS(ctypes.Structure):
        _fields_ = [("dwLength", ctypes.c_ulong), ("dwMemoryLoad", ctypes.c_ulong)] + [
            (n, ctypes.c_ulonglong) for n in ("tp", "ap", "tf", "af", "tv", "av", "ae")]
    m = _MS(); m.dwLength = ctypes.sizeof(_MS)
    if not ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m)):
        return 1 << 30  # can't read: fail open, the semaphore still caps concurrency
    return int(m.ap // (1024 * 1024))


def _ram_floor_mb(repo_root: Path) -> int:
    try:
        v = json.loads((repo_root / "bin" / "agents" / "ram-floor.json").read_text(encoding="utf-8")).get("floor_mb")
        return v if isinstance(v, int) and v >= 0 else 1500
    except (OSError, ValueError):
        return 1500
```

The wait holds the semaphore on purpose. A second dispatch queued behind it would see the same number anyway, and this keeps the queue ordered.

## Separate finding, same daemon: possible memory growth

`jarvis_voice.main` (pid 864, started 10-26 23:18) holds **2,155 MB private** (31 MB working set, so it's paged out and sits in commit charge). Its config is a wake-word listener plus faster-whisper `base.en` int8, which normally needs a few hundred MB. Samples: 15:2x 2,155 MB, 15:25:31 2,155 MB, **15:29:19 2,376 MB (+221 MB)**. The only activity in that window was one wake at 15:25:30: a 3.4 s whisper transcription, a cloud classifier call, and two Piper TTS replies. So the growth follows a wake/STT/TTS cycle, not idle listening. One cycle can't tell a warm-up plateau from a per-wake leak. **The test:** sample `PrivatePageCount` before and after 3 more wakes. Flat means warm-up; +~200 MB per wake means a leak in the STT/TTS path (look for a per-utterance model or buffer that's never freed). A restart would return ~2 GB of commit charge, but it's Kenneth's call because it drops the voice lane for ~30 s.
